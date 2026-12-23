---

title: "opl2ofm(1)"
name: "opl2ofm"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opl2ofm/"
description: "opl2ofm – convert Omega and TeX property list (opl) files to font metric (ofm) files"
---

<p>opl2ofm – convert Omega and TeX property list (opl) files to font metric (ofm) files</p> <h2>SYNOPSIS</h2>
<pre><code>opl2ofm [options] oplfile[.opl]
    [ofmfile[.ofm]]</code></pre><h2>DESCRIPTION</h2>
<p><b>opl2ofm</b> translates a human-readable property-list format file (<i>.opl</i>), <i>oplfile</i>, into the binary Omega font metrics format (<i>.ofm</i>). The program writes to standard output (by default) or to a file specified as <i>ofmfile</i>.</p>
<p>The program also works with TeX property list files, producing TeX font metric (<i>.tfm) files.</i></p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<dl> 
<dt><b>-help</b></dt> 
<dd>output help message and exit</dd> 
<dt><b>-verbose</b></dt> 
<dd>output progress reports</dd> 
<dt><b>-version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-omega/">omega</a></b>(1), <b><a href="/docs/linux/man/1-aleph/">aleph</a></b>(1), <b><a href="/docs/linux/man/1-ofm2opl/">ofm2opl</a></b>(1), <b><a href="/docs/linux/man/1-ovf2ovp/">ovf2ovp</a></b>(1), <b><a href="/docs/linux/man/1-ovp2ovf/">ovp2ovf</a></b>(1), <b><a href="/docs/linux/man/1-pltotf/">pltotf</a></b>(1), <b><a href="/docs/linux/man/1-tftopl/">tftopl</a></b>(1).</p> <h2>AUTHOR</h2>
<p>The original <b>pltotf</b> program was written by D.E. Knuth. The updates for Omega were written by John Plaice and Yannis Haralambous. See also <b><a href="/docs/linux/man/1-ofm2opl/">ofm2opl</a></b>(1).</p>
<p>This manual page was written by C.M. Connelly for the Debian GNU/Linux system. Both the program and the man page are now maintained as part of TeX Live.</p>
<p>Bug reports and general discussion: https://lists.tug.org/omega</p>
