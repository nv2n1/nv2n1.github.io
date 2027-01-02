---
title: "logilab-pytest(1)"
name: "logilab-pytest"
section: "1"
letter: "l"
url: "/docs/linux/man/1-logilab-pytest/"
description: "logilab-pytest – run python unit tests"
---

<p><b>logilab-pytest</b> - run python unit tests</p>
 <h2>SYNOPSIS</h2>
<p>usage: logilab-pytest [OPTIONS] [testfile [testpattern]]</p><p>examples:</p><p>logilab-pytest path/to/mytests.py logilab-pytest path/to/mytests.py TheseTests logilab-pytest path/to/mytests.py TheseTests.test_thisone</p><pre><code>logilab-pytest one (will run both test_thisone and test_thatone) logilab-pytest path/to/mytests.py -s not (will skip test_notthisone)</code></pre><p>logilab-pytest --coverage test_foo.py</p><dl> 
 
<dd>(only if logilab.devtools is available)</dd>
</dl><h3>options:</h3><dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-t</b> TESTDIR</dt> 
<dd>directory where the tests will be found</dd> 
<dt><b>-d</b></dt> 
<dd>enable design-by-contract</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output</dd> 
<dt><b>-i</b>, <b>--pdb</b></dt> 
<dd>Enable test failure inspection (conflicts with <b>--coverage</b>)</dd> 
<dt><b>-x</b>, <b>--exitfirst</b></dt> 
<dd>Exit on first failure (only make sense when logilab-pytest run one test file)</dd> 
<dt><b>-s</b> SKIPPED, <b>--skip</b>=<i>SKIPPED</i></dt> 
<dd>test names matching this name will be skipped to skip several patterns, use commas</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Minimal output</dd> 
<dt><b>-P</b> PROFILE, <b>--profile</b>=<i>PROFILE</i></dt> 
<dd>Profile execution and store data in the given file</dd> 
<dt><b>--coverage</b></dt> 
<dd>run tests with pycoverage (conflicts with <b>--pdb</b>)</dd>
</dl>
