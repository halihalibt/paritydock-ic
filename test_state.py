from pathlib import Path
# Execute the contract entry point with two independent, scripted model outputs.
# Only the storage and consensus boundaries are substituted.
from types import SimpleNamespace as NS
from unittest.mock import Mock


class Return:
    def __init__(self, value):
        self.calldata = value


def simulate(leader, validator):
    proposal = Return(leader())
    if not validator(proposal):
        raise RuntimeError("disagreement")
    return proposal.calldata


gl = NS(Contract=object, vm=NS(Return=Return, run_nondet_unsafe=simulate),
        public=NS(write=lambda f:f, view=lambda f:f),
        message=NS(sender_address='0xABC'), nondet=NS(exec_prompt=Mock()))
TreeMap = dict
exec(Path('contract.py').read_text().replace('from genlayer import *', ''))


def exercise(write, read, args, first, different, expected):
    gl.nondet.exec_prompt.side_effect = [first, different]
    try:
        write(*args)
    except RuntimeError as error:
        assert str(error) == "disagreement"
    else:
        raise AssertionError("different interpretations accepted")
    assert read('0xabc', args[0]) == ''
    gl.nondet.exec_prompt.side_effect = [first, first]
    assert write(*args) == expected
    assert json.loads(read('0xabc', args[0]))['state'] == expected
    assert read('0xdef', args[0]) == ''
    try:
        write(*args)
    except ValueError:
        pass
    else:
        raise AssertionError("overwrite allowed")

c = ParityDock()
c.certificates = {}
exercise(c.certify, c.inspect_layout, ['r', 2, ['A', 'B', 'unspecified'], 1],
         {'rows':['10','01','?']}, {'rows':['01','10','?']}, 'REVIEW')
exercise(c.certify, c.inspect_layout, ['s', 2, ['A','B','A XOR B','unknown'], 1],
         {'rows':['10','01','11','?']}, {'rows':['10','01','11','00']}, 'RESILIENT')
