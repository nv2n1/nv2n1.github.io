---
title: "Test::Lintian::Hooks(3)"
name: "test-lintian-hooks"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-lintian-hooks/"
description: "Test::Lintian::Hooks – hook routines for the test runners"
---

<p>Test::Lintian::Hooks -- hook routines for the test runners</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::Lintian::Hooks qw(sed_hook);
  sed_hook('script.sed', 'input.file');</code></pre><h2>DESCRIPTION</h2>
<p>Various hook routines for the test runners.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>sed_hook(SCRIPT, SUBJECT, OUTPUT)</dt> 
<dd>Runs the parser sed on file SUBJECT using the instructions in SCRIPT and places the result in the file OUTPUT.</dd> 
<dt>sort_lines(UNSORTED, SORTED)</dt> 
<dd>Sorts the file UNSORTED line by line and places the result into the file SORTED.</dd> 
<dt>calibrate(SCRIPT, ACTUAL, EXPECTED, CALIBRATED)</dt> 
<dd>Executes calibration script SCRIPT with the three arguments EXPECTED, ACTUAL and CALIBRATED, all of which are file paths. Please note that the order of arguments in this function corresponds to the bookkeeping logic of ACTUAL vs EXPECTED. The order for the script is different.</dd> 
<dt>find_missing_prerequisites(TEST_CASE)</dt> 
<dd>Returns a string with missing dependencies, if applicable, that would be necessary to run the test described by hash DESC.</dd>
</dl>
