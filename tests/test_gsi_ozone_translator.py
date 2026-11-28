from collections import namedtuple
from datetime import datetime

import pytest

from score_db import hv_translator_registry
from score_db.harvest_translator import gsi_ozone_translator

# score-hv gsi_ozone harvester output
HarvestedData = namedtuple('HarvestedData', [
    'datetime', 'ensemble_member', 'iteration', 'record', 'sensor', 'level',
    'usage', 'statistic', 'value', 'longname'])

CYCLE = datetime(2020, 1, 1, 6)


def test_level_record():
    result = gsi_ozone_translator(HarvestedData(
        CYCLE, 'control', 1, 'level', 'ompslp_npp', 12, 'mon', 'bias', -0.01,
        'mean obs departure (o-g)'))

    assert result.name == 'bias_ozone_ompslp_npp_GSIstage_1'
    assert result.level == '12'
    assert result.usage == 'mon'
    assert result.value == -0.01
    assert result.cycletime == CYCLE
    assert result.ensemble_member is None


def test_summary_and_total_records():
    summary = gsi_ozone_translator(HarvestedData(
        CYCLE, '3', 3, 'summary', 'omi_aura', None, None, 'nassim', 5000.,
        'number of obs assimilated'))
    total = gsi_ozone_translator(HarvestedData(
        CYCLE, 'control', 3, 'total', None, None, None, 'penalty', 100.,
        'ozone total penalty'))

    assert summary.name == 'nassim_ozone_summary_omi_aura_GSIstage_3'
    assert summary.level is None and summary.ensemble_member == 3
    assert total.name == 'penalty_ozone_total_GSIstage_3'


def test_unknown_record():
    with pytest.raises(ValueError):
        gsi_ozone_translator(HarvestedData(
            CYCLE, 'control', 1, 'radiance', None, None, None, 'bias', 0., ''))


def test_gsi_ozone_translator_is_registered():
    assert (hv_translator_registry.translator_registry['gsi_ozone']
            .translate is gsi_ozone_translator)
