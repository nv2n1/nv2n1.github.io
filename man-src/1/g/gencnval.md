---

title: "gencnval(1)"
name: "gencnval"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gencnval/"
description: "gencnval – compile the converters aliases file"
---

<p><b>gencnval</b> - compile the converters aliases file</p> <h2>SYNOPSIS</h2>
<pre><code>gencnval [ -h, -?, --help ] [ -v, --verbose ] [ -c, --copyright ] [ -s, --sourcedir source ] [ -d, --destdir destination ] [ converterfile ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gencnval</b> converts the ICU aliases file <i>converterfile</i> into the binary file <b>cnvalias.icu</b>. This binary file can then be read directly by ICU, or used by <b><a href="/docs/linux/man/1-pkgdata/">pkgdata</a></b>(1) for incorporation into a larger archive or library.</p>
<p>If <i>converterfile</i> is not provided, the default ICU <b>convrtrs.txt</b> file is used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h<b>, </b><b>-?</b><b>, </b><b>--help</b></b></dt> 
<dd>Print help about usage and exit.</dd> 
<dt><b>-v<b>, </b><b>--verbose</b></b></dt> 
<dd>Display verbose output. This information can include information about conflicting aliases and the converters the aliases resolve to.</dd> 
<dt><b>-c<b>, </b><b>--copyright</b></b></dt> 
<dd>Include a copyright notice in the binary data.</dd> 
<dt><b>-s<b>, </b><b>--sourcedir</b></b><i><b> source</b></i></dt> 
<dd>Set the source directory to <i>source</i>. The default source directory is specified by the environment variable <b>ICU_DATA</b>.</dd> 
<dt><b>-d<b>, </b><b>--destdir</b></b><i><b> destination</b></i></dt> 
<dd>Set the destination directory to <i>destination</i>. The default destination directory is specified by the environment variable <b>ICU_DATA</b>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>ICU_DATA</b></dt> 
<dd>Specifies the directory containing ICU data. Defaults to <b>${prefix}/share/icu/78.3/</b>. Some tools in ICU depend on the presence of the trailing slash. It is thus important to make sure that it is present if <b>ICU_DATA</b> is set.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>icu/source/data/mappings/convrtrs.txt</b></dt> 
<dd>Description of ICU's converters and their aliases. This data file is not normally installed, and it is available as a part of ICU source code.</dd>
</dl> <h2>VERSION</h2>
<p>78.3</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2004 IBM, Inc. and others.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pkgdata/">pkgdata</a></b>(1)</p>
