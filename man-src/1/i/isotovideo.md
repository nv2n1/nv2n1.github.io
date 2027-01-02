---
title: "isotovideo(1)"
name: "isotovideo"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isotovideo/"
description: "isotovideo – test the given assets/ISOs"
---

<p>isotovideo – test the given assets/ISOs</p> <h2>SYNOPSIS</h2>
<p>isotovideo [OPTIONS] [TEST PARAMETERS]</p><p>Parses command line parameters, vars.json and tests the given assets/ISOs.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-d, --debug</b></dt> 
<dd>Enable direct output to STDERR instead of autoinst-log.txt</dd> 
<dt><b>--workdir=</b></dt> 
<dd>isotovideo will chdir to that directory on startup</dd> 
<dt><b>--color=[yes|no]</b></dt> 
<dd>Enable or disable color output explicitly. Defaults to &quot;yes&quot;. Alternatively ANSI_COLORS_DISABLED or NO_COLOR can be set to any value to disable colors.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show the current program version and test API version</dd> 
<dt><b>-e, -?, --exit-status-from-test-results</b></dt> 
<dd>isotovideo will exit with status 1 when a test module fails.</dd> 
<dt><b>-h, -?, --help</b></dt> 
<dd>Show this help.</dd>
</dl> <h2>TEST PARAMETERS</h2>
<p>All additional command line arguments specified in the &quot;key=value&quot; format are parsed as test parameters which take precedence over the settings in the vars.json file. Lower case key names are transformed into upper case automatically for convenience.</p> <h2>EXIT CODES</h2>
<dl> 
<dt><b>0 - SUCCESS</b></dt> 
<dd>isotovideo successfully executed a complete run. In the case of &quot;--exit-status-from-test-results&quot; flag additionally all test modules passed or softfailed.</dd> 
<dt><b>1 - ERROR</b></dt> 
<dd>An error ocurred during the test execution related to a test backend failure.</dd> 
<dt><b>100 - NO TEST MODULES SCHEDULED</b></dt> 
<dd>No test module was scheduled. <p>This exit code can only be reported when invoked with the &quot;--exit-status-from-test-results&quot; flag.</p> </dd> 
<dt><b>101 - TEST MODULES FAILED</b></dt> 
<dd>At least one test module did not end with result &quot;ok&quot; or &quot;softfail&quot;. <p>This exit code can only be reported when invoked with the &quot;--exit-status-from-test-results&quot; flag.</p> </dd>
</dl>
