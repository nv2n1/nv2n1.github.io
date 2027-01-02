---
title: "cut-range(1)"
name: "cut-range"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cut-range/"
description: "cut-range – Select lines from multiple input files based on lines containing key = value."
---

<p><b>cut-range</b> - Select lines from multiple input files based on lines containing key = value.</p> <h2>SYNOPSIS</h2>
<pre><code>cut-range filename1.fastas [filename2.fastas ...] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Select lines from multiple input files based on lines containing key = value.</p> <h2>ALL OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>produce help message</dd> 
<dt><b>–key</b> <i>arg</i> (=iterations)</dt> 
<dd>cut based on values of <i>key</i>=value</dd> 
<dt><b>–skip</b> <i>arg</i></dt> 
<dd>the number of samples to skip</dd> 
<dt><b>–until</b> <i>arg</i></dt> 
<dd>last sample to use</dd> 
<dt><b>–size</b> <i>arg</i></dt> 
<dd>maximum number of samples to use</dd> 
<dt><b>–verbose</b></dt> 
<dd>Output more log messages on stderr.</dd>
</dl> <h2>EXAMPLES:</h2>
<p>Select alignments after the first 100 iterations from two different runs:</p>
<dl> 
 
<dd> <pre>% cut-range --skip=100 run-1/C1.P1.fastas run-2/C1.P1.fastas &gt; P1.fastas
    </pre> </dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
