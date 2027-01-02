---
title: "aoflagger(1)"
name: "aoflagger"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aoflagger/"
description: "AOFlagger – execute an RFI strategy on one or several observations"
---

<p>AOFlagger – execute an RFI strategy on one or several observations</p> <h2>SYNOPSIS</h2>
<pre><code>aoflagger [options] &lt;obs1&gt; [&lt;obs2&gt; [..]]</code></pre><h2>DESCRIPTION</h2>
<p>This program will execute an RFI strategy as can be created with the RFI gui and executes it on one or several observations. This tool supports at least the Casa measurement set, the SDFITS and Filterbank formats. See the documentation for support of other file types.</p>
<p>The old name of this program is rficonsole.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>produce verbose output</dd> 
<dt><b>-j</b></dt> 
<dd>overrides the number of threads specified in the strategy (default: one thread for each CPU core)</dd> 
<dt><b>-strategy</b></dt> 
<dd>specifies a possible customized strategy</dd> 
<dt><b>-direct-read</b></dt> 
<dd>perform the slowest IO but will always work.</dd> 
<dt><b>-indirect-read</b></dt> 
<dd>reorder the measurement set before starting, which is normally faster but requires free disk space to reorder the data to.</dd> 
<dt><b>-memory-read</b></dt> 
<dd>read the entire measurement set in memory. This is the fastest, but requires much memory.</dd> 
<dt><b>-auto-read-mode</b></dt> 
<dd>select either memory or direct mode based on available memory (default).</dd> 
<dt><b>-skip-flagged</b></dt> 
<dd>skip an ms if it has already been processed by AOFlagger according to its HISTORY table.</dd> 
<dt><b>-uvw</b></dt> 
<dd>reads uvw values (some exotic strategies require these)</dd> 
<dt><b>-column</b> &lt;name&gt;</dt> 
<dd>specify column to flag</dd> 
<dt><b>-bands</b> &lt;list&gt;</dt> 
<dd>comma separated list of (zero-indexed) band ids to process</dd> 
<dt><b>-fields</b> &lt;list&gt;</dt> 
<dd>comma separated list of (zero-indexed) field ids to process</dd>
</dl> <h2>AUTHOR</h2>
<p>André Offringa &lt;offringa@gmail.com&gt;</p>
