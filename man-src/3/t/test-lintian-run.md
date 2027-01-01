---
title: "Test::Lintian::Run(3)"
name: "test-lintian-run"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-lintian-run/"
description: "Test::Lintian::Run – generic runner for all suites"
---

<p>Test::Lintian::Run -- generic runner for all suites</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::Lintian::Run qw(runner);
  my $runpath = "test working directory";
  runner($runpath);</code></pre><h2>DESCRIPTION</h2>
<p>Generic test runner for all Lintian test suites</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>logged_runner(RUN_PATH)</dt> 
<dd>Starts the generic test runner for the test located in RUN_PATH and logs the output.</dd> 
<dt>runner(RUN_PATH)</dt> 
<dd>This routine provides the basic structure for all runners and runs the test located in RUN_PATH.</dd> 
<dt>check_literal</dt> 
 
<dt>check_hints</dt> 
 
<dt>check_result(DESC, EXPECTED, ACTUAL)</dt> 
<dd>This routine checks if the EXPECTED hints match the calibrated ACTUAL for the test described by DESC. For some additional checks, also need the ORIGINAL hints before calibration. Returns a list of errors, if there are any.</dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
