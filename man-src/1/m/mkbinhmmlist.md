---
title: "mkbinhmmlist(1)"
name: "mkbinhmmlist"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkbinhmmlist/"
description: "mkbinhmmlist – convert HMMList file into binary format"
---

<p><br/> mkbinhmmlist</p> <h2>NAME</h2><p> mkbinhmmlist <br/> - convert HMMList file into binary format</p> <h2>SYNOPSIS</h2>
<pre><code>mkbinhmmlist {hmmdefs_file} {HMMList_file} {output_binhmmlist_file}</code></pre><h2>DESCRIPTION</h2>
<p><b>mkbinhmmlist</b> converts a HMMList file to binary format. Since the index trees for lookup are also stored in the binary format, it will speed up the startup of Julius, namely when using big HMMList file.</p>
<p>For conversion, HMM definition file <i>hmmdefs_file</i> that will be used together at Julius needs to be specified. The format of the HMM definition file can be either ascii or Julius binary format.</p>
<p>The output binary file can be used in Julius as the same by &quot;<b>-hlist</b>&quot;. The format wil be auto-detected by Julius.</p>
<p><b>mkbinhmmlist</b> can read gzipped file.</p> <h2>OPTIONS</h2>
<p><i>hmmdefs_file</i></p>
<p>Acoustic HMM definition file, in HMM ascii format or Julius binary format.</p>
<p><i>HMMList_file</i></p>
<p>Source HMMList file</p>
<p><i>output_binhmmlist_file</i></p>
<p>Output file, will be overwritten if already exist.</p> <h2>EXAMPLES</h2>
<p>Convert a HMMList file <i>logicalTri</i> into binary format and store to <i>logicalTri.bin</i>:</p>
 <h2>SEE ALSO</h2>
<p><b> julius </b>( 1 ) , <b> mkbinhmm </b>( 1 )</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 Information-technology Promotion Agency, Japan</p>
<p>Copyright (c) 1991-2008 Kawahara Lab., Kyoto University</p>
<p>Copyright (c) 2000-2005 Shikano Lab., Nara Institute of Science and Technology</p>
<p>Copyright (c) 2005-2008 Julius project team, Nagoya Institute of Technology</p> <h2>LICENSE</h2>
<p>The same as Julius.</p>
