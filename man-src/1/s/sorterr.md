---
title: "sorterr(1)"
name: "sorterr"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sorterr/"
description: "sorterr – re-sort .err file by various criteria"
---

<p>sorterr – re-sort .err file by various criteria</p> <h2>SYNOPSIS</h2>
<pre><code>sorterr [OPTIONS] ERR_FILE [HOW_MANY]</code></pre><h2>DESCRIPTION</h2>
<p><b>sorterr</b> re-sorts a .err file by the specified criterion (or by the error ratio by default). Output is sent to stdout, or if <b>--replace</b> (short option <b>-r</b>) is specified the input file is replaced with the sorted version. By default all entries in the file are included - if a second parameter is given then only the top <b>HOW_MANY</b> entries after sorting are returned.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-h</b>, <b>--horizontal</b></b></dt> 
<dd>sort by horizontal error factor</dd> 
<dt><b><b>-v</b>, <b>--vertical</b></b></dt> 
<dd>sort by vertical error factor</dd> 
<dt><b><b>-p</b>, <b>--percentage</b></b></dt> 
<dd>sort by percentage error</dd> 
<dt><b><b>-l</b>, <b>--per-leg</b></b></dt> 
<dd>sort by error per leg</dd> 
<dt><b><b>-r</b>, <b>--replace</b></b></dt> 
<dd>replace .err file with re-sorted version</dd> 
<dt><b><b>--help</b></b></dt> 
<dd>display short help and exit</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>output version information and exit</dd>
</dl><h2>SEE ALSO</h2>
<p><b>aven</b>(1), <b>cavern</b>(1), <b>diffpos</b>(1), <b>dump3d</b>(1), <b>extend</b>(1), <b>survexport</b>(1)</p> <h2>Copyright</h2>
<p>1998-2025</p>
