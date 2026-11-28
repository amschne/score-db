from collections import namedtuple
from datetime import datetime

from score_db import hv_translator_registry
from score_db.harvest_translator import gsi_obs_summary_translator

# score-hv gsi_obs_summary harvester output
HarvestedData = namedtuple('HarvestedData', [
    'datetime', 'ensemble_member', 'obs_type', 'iteration', 'statistic',
    'value', 'units', 'longname'])

CYCLE = datetime(2020, 1, 1, 6)


def test_gsi_obs_summary_translator():
    result = gsi_obs_summary_translator(HarvestedData(
        CYCLE, 'control', 'gps_bnd', 3, 'nassim', 5.0e5, None,
        'number of obs assimilated'))

    assert result.name == 'nassim_obs_summary_gps_bnd_GSIstage_3'
    assert result.region_name == 'global'
    assert result.value == 5.0e5
    assert result.cycletime == CYCLE
    assert result.ensemble_member is None
    assert result.level is None and result.usage is None


def test_gsi_obs_summary_translator_ensemble_member():
    result = gsi_obs_summary_translator(HarvestedData(
        CYCLE, '007', 'tcp', 1, 'nread', 4.0, None, 'number of obs read'))

    assert result.name == 'nread_obs_summary_tcp_GSIstage_1'
    assert result.ensemble_member == 7


def test_gsi_obs_summary_translator_is_registered():
    assert (hv_translator_registry.translator_registry['gsi_obs_summary']
            .translate is gsi_obs_summary_translator)
