---

title: "ovp2ovf(1)"
name: "ovp2ovf"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ovp2ovf/"
description: "ovp2ovf – convert Omega and TeX virtual property list (ovp) files to virtual font metric (ovf) files"
---

<p>ovp2ovf – convert Omega and TeX virtual property list (ovp) files to virtual font metric (ovf) files</p> <h2>SYNOPSIS</h2>
<pre><code>ovp2ovf [options] ovpfile[.ovp]
    [ovffile[.ovf]
  [ofmfile[.ofm]]]</code></pre><h2>DESCRIPTION</h2>
<p><b>ovp2ovf</b> translates a human-readable virtual property list (<i>.ovp</i>) file, <i>ovpfile</i>, into a virtual font (<i>.ovf</i>) file, <i>ovffile</i> and its companion font metric (<i>.ofm</i>) file, <i>ofmfile</i>.</p>
<p>The program also works with TeX virtual property list (<i>.vpl</i>) files, producing TeX virtual fonts (<i>.vf</i> and <i>.tfm</i>).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>output help message and exit</dd> 
<dt><b>-verbose</b></dt> 
<dd>output progress reports</dd> 
<dt><b>-version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>OFMFILE</i></dt> 
<dd>Omega Font Metric file</dd> 
<dt><i>OVFFILE</i></dt> 
<dd>Omega Virtual Font file</dd> 
<dt><i>OVPFILE</i></dt> 
<dd>Omega Virtual Property List file</dd>
</dl> <h2>BUGS</h2>
<p>Email bug reports via https://lists.tug.org/tex-k (mailing list); good to check if the same bug is present in <b><a href="/docs/linux/man/1-vptovf/">vptovf</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-omega/">omega</a></b>(1), <b><a href="/docs/linux/man/1-ofm2opl/">ofm2opl</a></b>(1), <b><a href="/docs/linux/man/1-ovf2ovp/">ovf2ovp</a></b>(1), <b><a href="/docs/linux/man/1-pltotf/">pltotf</a></b>(1), <b><a href="/docs/linux/man/1-tftopl/">tftopl</a></b>(1), <b><a href="/docs/linux/man/1-vftovp/">vftovp</a></b>(1), <b><a href="/docs/linux/man/1-vptovf/">vptovf</a></b>(1)</p> <h2>AUTHOR</h2>
<p>According to the WEB documentation:</p>
<p><b>VPtoVF</b> is an extended version of the program <b>PLtoTF</b>, which is part of the standard TeXware library. <b>OVP2OVF</b> is an extended version of <b>VPtoVF</b> that allows much larger fonts. The idea of a virtual font was inspired by the work of David R. Fuchs who designed a similar set of conventions in 1984 while developing a device driver for ArborText, Inc. He wrote a somewhat similar program called <b>PLFONT</b>.</p>
<p>The primary authors of Omega were John Plaice and Yannis Haralambous. Omega (and Aleph) are now maintained as part of TeX Live.</p>
<p>This manual page was written by C.M. Connelly for the Debian GNU/Linux system. Both the program and the man page are now maintained as part of TeX Live.</p>
<p>Bug reports and general discussion: https://lists.tug.org/omega</p>
