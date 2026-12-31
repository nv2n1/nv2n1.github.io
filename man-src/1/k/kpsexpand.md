---

title: "kpsexpand(1)"
name: "kpsexpand"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kpsexpand/"
description: "kpsetool – script to make teTeX-style kpsetool, kpsexpand, and kpsepath available"
---

<p>kpsetool – script to make teTeX-style <b>kpsetool</b>, <b>kpsexpand</b>, and <b>kpsepath</b> available</p> <h2>SYNOPSIS</h2>
<p>kpsetool [ OPTIONS... ] COMMAND</p><p>kpsexpand [ OPTIONS... ] STRING</p><p>kpsepath [ OPTIONS... ] PATHTYPE</p><h2>DESCRIPTION</h2>
<p><b>kpsetool</b> is a Bourne shell script that makes a teTeX-style <b>kpsetool</b>, <b>kpsexpand</b>, and <b>kpsepath</b> available. <b>kpsetool</b> uses <b>web2c</b>´s (new) <b>kpsexpand</b> binary, so the syntax for <b>kpsexpand</b> is incompatible with teTeX´s as of version 0.4.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b> <i>mode</i></dt> 
<dd>set Metafont mode</dd> 
<dt><b>-n</b> <i>progname</i></dt> 
<dd>pretend to be <i>progname</i> to kpathsea</dd> 
<dt><b>-p</b></dt> 
<dd>act like <b><a href="/docs/linux/man/1-kpsepath/">kpsepath</a></b>(1)</dd> 
<dt><b>-v</b></dt> 
<dd>act like <b><a href="/docs/linux/man/1-kpsexpand/">kpsexpand</a></b>(1)</dd> 
<dt><b>-w</b></dt> 
<dd>act like <b><a href="/docs/linux/man/1-kpsewhich/">kpsewhich</a></b>(1)</dd>
</dl> <h2>USAGE</h2>
<p><i>PATHTYPE</i> can be</p>
<dl> 
<dt><b>base</b></dt> 
<dd>Metafont memory dump</dd> 
<dt><b>bib</b></dt> 
<dd>BibTeX bibliography source</dd> 
<dt><b>bst</b></dt> 
<dd>BibTeX style files</dd> 
<dt><b>cnf</b></dt> 
<dd>Kpathsea runtime configuration files</dd> 
<dt><b>dvips_config</b></dt> 
<dd>dvips config files</dd> 
<dt><b>dvips_header</b></dt> 
<dd>dvips header files</dd> 
<dt><b>fmt</b></dt> 
<dd>TeX memory dump</dd> 
<dt><b>gf</b></dt> 
<dd>generic font bitmap</dd> 
<dt><b>mem</b></dt> 
<dd>MetaPost memory dump</dd> 
<dt><b>mf</b></dt> 
<dd>Metafont source</dd> 
<dt><b>mfpool</b></dt> 
<dd>Metafont program strings</dd> 
<dt><b>mp</b></dt> 
<dd>MetaPost source</dd> 
<dt><b>mppool</b></dt> 
<dd>MetaPost program strings</dd> 
<dt><b>mpsupport</b></dt> 
<dd>MetaPost support files</dd> 
<dt><b>pict</b></dt> 
<dd>Other kinds of figures</dd> 
<dt><b>pk</b></dt> 
<dd>packed bitmap font</dd> 
<dt><b>tex</b></dt> 
<dd>TeX source</dd> 
<dt><b>texpool</b></dt> 
<dd>TeX program strings</dd> 
<dt><b>tfm</b></dt> 
<dd>TeX font metrics</dd> 
<dt><b>troff_font</b></dt> 
<dd>troff fonts</dd> 
<dt><b>vf</b></dt> 
<dd>virtual font</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kpsewhich/">kpsewhich</a></b>(1)</p>
<p><i>Kpathsea: A library for path searching</i> (info or DVI file)</p>
<p>Web page: &lt;http://tug.org/teTeX/&gt;</p> <h2>BUGS</h2>
<p>Email bug reports to &lt;https://lists.tug.org/tex-k&gt; (public mailing list).</p> <h2>AUTHOR</h2>
<p><b>kpsetool</b> was written by Thomas Esser in March, 1997. <b>kpsetool</b> is in the public domain.</p>
<p>This manual page was written by C.M. Connelly for the Debian GNU/Linux system. It is now maintained as part of TeX Live.</p>
