---
title: "sancov(1)"
name: "sancov"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sancov/"
description: "sancov – manual page for sancov 22"
---

<p>sancov – manual page for sancov 22</p> <h2>DESCRIPTION</h2>
<p>OVERVIEW: Sanitizer Coverage Processing Tool (sancov)</p>
<dl> 
 
<dd>This tool can extract various coverage-related information from: coverage-instrumented binary files, raw .sancov files and their symbolized .symcov version. Depending on chosen action the tool expects different input files:</dd>
</dl>
<p><b>-print-coverage-pcs</b> - coverage-instrumented binary files</p>
<p><b>-print-coverage</b> - .sancov files</p>
<p><b>-diff</b> - two .sancov files &amp; <b>--output</b> option</p>
<p><b>-union</b> - one or more .sancov files &amp; <b>--output</b> option</p>
<dl> 
<dt>&lt;other actions&gt;</dt> 
<dd>- .sancov files &amp; corresponding binary files, .symcov files</dd>
</dl>
<p>USAGE: sancov [options] &lt;action&gt; &lt;binary files...&gt; &lt;.sancov files...&gt; &lt;.symcov files...&gt;</p> <h3>Action (required):</h3>
<dl> 
<dt><b>-covered-functions</b></dt> 
<dd>Print all covered funcions.</dd> 
<dt><b>-diff</b></dt> 
<dd>Compute difference between two sancov files (A - B) and write to the new output sancov file</dd> 
<dt><b>-html-report</b></dt> 
<dd>REMOVED. Use <b>-symbolize</b> &amp; coverage-report-server.py.</dd> 
<dt><b>-merge</b></dt> 
<dd>Merges reports.</dd>
</dl>
<p><b>-not-covered-functions</b> Print all not covered funcions.</p>
<dl> 
<dt><b>-print-coverage-pcs</b></dt> 
<dd>Print coverage instrumentation points addresses.</dd> 
<dt><b>-print-coverage-stats</b></dt> 
<dd>Print coverage statistics.</dd> 
<dt><b>-print</b></dt> 
<dd>Print coverage addresses</dd> 
<dt><b>-symbolize</b></dt> 
<dd>Produces a symbolized JSON report from binary report.</dd> 
<dt><b>-union</b></dt> 
<dd>Compute union of multiple sancov files and write to the new output sancov file</dd>
</dl> <h3>Generic Options:</h3>
<dl> 
<dt><b>-help</b></dt> 
<dd>Display this help</dd> 
<dt><b>-h</b></dt> 
<dd>Alias for <b>--help</b></dd>
</dl>
<p><b>-version</b> Display the version</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Alias for <b>--version</b></dd>
</dl> <h3>OPTIONS:</h3>
<dl> 
<dt><b>-demangle</b>=<i>0</i></dt> 
<dd>Alias for <b>--no-demangle</b></dd> 
<dt><b>-demangle</b></dt> 
<dd>Demangle function names</dd>
</dl>
<p><b>-ignorelist=</b>&lt;string&gt; Ignorelist file (sanitizer ignorelist format)</p>
<dl> 
<dt><b>-no-demangle</b></dt> 
<dd>Do not demangle function names</dd> 
<dt><b>-no-skip-dead-files</b></dt> 
<dd>List dead source files in reports</dd> 
<dt><b>-output=</b>&lt;string&gt;</dt> 
<dd>Output file for diff and union actions</dd> 
<dt><b>-skip-dead-files</b>=<i>0</i></dt> 
<dd>Alias for <b>--no-skip-dead-files</b></dd> 
<dt><b>-skip-dead-files</b></dt> 
<dd>Do not list dead source files in reports</dd> 
<dt><b>-strip_path_prefix=</b>&lt;string&gt;</dt> 
<dd>Strip this prefix from files paths in reports</dd> 
<dt><b>-use_default_ignorelist</b>=<i>0</i></dt> 
<dd>Alias for <b>--no-use_default_ignore_list</b></dd>
</dl>
