---
title: "tpm_selftest(8)"
name: "tpm_selftest"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_selftest/"
description: "tpm_selftest – request TPM perform selftest and report"
---

<p><br/>
TPM Management - tpm_selftest
</p><h2>NAME</h2>
<p>tpm_selftest - request TPM perform selftest and report</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_selftest [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_selftest</b> requests that the system's TPM perform a self test (via the TPM_SelfTestFull API) and report the results. The <b>--results</b> option reports the outcome of the last self test operation without requesting that another test be executed. If the TPM fails the self test, it enters failure mode where no commands are accepted. The results are reported in a manufacturer specific format. The TPM's self test is always executed automatically at every boot.</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l</b>, <b>--log</b> [none|error|info|debug]</dt> 
<dd>Set logging level.</dd> 
<dt><b>-r</b>, <b>--results</b></dt> 
<dd>Report results only.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpm_version/">tpm_version</a></b>(1), <b><a href="/docs/linux/man/8-tpm_takeownership/">tpm_takeownership</a></b>(8), <b><a href="/docs/linux/man/8-tpm_setownable/">tpm_setownable</a></b>(8), <b><a href="/docs/linux/man/8-tcsd/">tcsd</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
