---
title: "gensprep(8)"
name: "gensprep"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gensprep/"
description: "gensprep – compile StringPrep data from files filtered by filterRFC3454.pl"
---

<p><b>gensprep</b> - compile StringPrep data from files filtered by filterRFC3454.pl</p> <h2>SYNOPSIS</h2>
<pre><code>gensprep [ -h, -?, --help ] [ -v, --verbose ] [ -c, --copyright ] [ -s, --sourcedir source ] [ -d, --destdir destination ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gensprep</b> reads filtered RFC 3454 files and compiles their information into a binary form. The resulting file, <b>&lt;name&gt;.icu</b>, can then be read directly by ICU, or used by <b>pkgdata</b>(8) for incorporation into a larger archive or library.</p>
<p>The files read by <b>gensprep</b> are described in the <b>FILES</b> section.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h<b>, </b><b>-?</b><b>, </b><b>--help</b></b></dt> 
<dd>Print help about usage and exit.</dd> 
<dt><b>-v<b>, </b><b>--verbose</b></b></dt> 
<dd>Display extra informative messages during execution.</dd> 
<dt><b>-c<b>, </b><b>--copyright</b></b></dt> 
<dd>Include a copyright notice into the binary data.</dd> 
<dt><b>-s<b>, </b><b>--sourcedir</b></b><i><b> source</b></i></dt> 
<dd>Set the source directory to <i>source</i>. The default source directory is specified by the environment variable <b>ICU_DATA</b>.</dd> 
<dt><b>-d<b>, </b><b>--destdir</b></b><i><b> destination</b></i></dt> 
<dd>Set the destination directory to <i>destination</i>. The default destination directory is specified by the environment variable <b>ICU_DATA</b>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>ICU_DATA</b></dt> 
<dd>Specifies the directory containing ICU data. Defaults to <b>${prefix}/share/icu/78.3/</b>. Some tools in ICU depend on the presence of the trailing slash. It is thus important to make sure that it is present if <b>ICU_DATA</b> is set.</dd>
</dl> <h2>FILES</h2>
<p>The following files are read by <b>gensprep</b> and are looked for in the <i>source</i> /misc for rfc3454_*.txt files and in <i>source</i> /unidata for NormalizationCorrections.txt.</p>
<dl> 
<dt><b>rfc3453_A_1.txt</b></dt> 
<dd>Contains the list of unassigned codepoints in Unicode version 3.2.0....</dd> 
<dt><b>rfc3454_B_1.txt</b></dt> 
<dd>Contains the list of code points that are commonly mapped to nothing....</dd> 
<dt><b>rfc3454_B_2.txt</b></dt> 
<dd>Contains the list of mappings for casefolding of code points when Normalization form NFKC is specified....</dd> 
<dt><b>rfc3454_C_X.txt</b></dt> 
<dd>Contains the list of code points that are prohibited for IDNA.</dd> 
<dt><b>NormalizationCorrections.txt</b></dt> 
<dd>Contains the list of code points whose normalization has changed since Unicode Version 3.2.0.</dd>
</dl> <h2>VERSION</h2>
<p>78.3</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2002 IBM, Inc. and others.</p> <h2>SEE ALSO</h2>
<p><b>pkgdata</b>(8)</p>
