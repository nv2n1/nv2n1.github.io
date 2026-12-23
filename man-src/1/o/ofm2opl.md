---

title: "ofm2opl(1)"
name: "ofm2opl"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ofm2opl/"
description: "ofm2opl – convert Omega and TeX font metric (ofm) files to property list (opl) files"
---

<p>ofm2opl – convert Omega and TeX font metric (ofm) files to property list (opl) files</p> <h2>SYNOPSIS</h2>
<pre><code>ofm2opl [options] ofmname[.ofm]
    [oplfile[.opl]]</code></pre><h2>DESCRIPTION</h2>
<p><b>ofm2opl</b> translates a binary Omega font metrics (<i>.ofm</i>) file, <i>ofmname</i>, into a human-readable property-list format (<i>.opl</i>). The program writes to standard output (by default) or to a file specified as <i>oplfile</i>.</p>
<p>The program also works with TeX font metric (<i>.tfm</i>) files, producing TeX property list (<i>.pl</i>) files.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<dl> 
<dt><b>-charcode-format=</b><i>type</i></dt> 
<dd>output character codes according to <i>type</i>, either `hex', `octal' or `ascii'. Default is `hex'; `ascii' says to use ASCII for letters and digits, hex for all else.</dd> 
<dt><b>-char-format=</b><i>stype</i></dt> 
<dd>output character codes according to <i>stype</i>, either `num' or `ascii'. Default is `num'; `ascii' as in -charcode-format. (These two redundant options both exist only for historical compatibility.)</dd> 
<dt><b>-num-format=</b><i>ntype</i></dt> 
<dd>output numbers according to <i>ntype</i>, either `hex' or `octal'; default is hex.</dd> 
<dt><b>-text-format=</b><i>ttype</i></dt> 
<dd>output coding scheme and family according to <i>ttype</i>, either `mixed' or `upper' case; default is mixed.</dd> 
<dt><b>-help</b></dt> 
<dd>output help message and exit</dd> 
<dt><b>-verbose</b></dt> 
<dd>output progress reports</dd> 
<dt><b>-version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>These are the same options as in <b><a href="/docs/linux/man/1-ovf2ovp/">ovf2ovp</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-omega/">omega</a></b>(1), <b><a href="/docs/linux/man/1-aleph/">aleph</a></b>(1), <b><a href="/docs/linux/man/1-opl2ofm/">opl2ofm</a></b>(1), <b><a href="/docs/linux/man/1-ovf2ovp/">ovf2ovp</a></b>(1), <b><a href="/docs/linux/man/1-ovp2ovf/">ovp2ovf</a></b>(1), <b><a href="/docs/linux/man/1-pltotf/">pltotf</a></b>(1), <b><a href="/docs/linux/man/1-tftopl/">tftopl</a></b>(1).</p> <h2>AUTHOR</h2>
<p>The first <b>TFtoPL</b> program was designed by Leo Guibas in the summer of 1978. Contributions by Frank Liang, Doug Wyatt, and Lyle Ramshaw also had a significant effect on the evolution of the present code. Extensions for an enhanced ligature mechanism were added by D.E. Knuth in 1989.</p>
<p>Extensions to handle Omega's extended font metric files (<i>.ofm</i>) were added by John Plaice in December 1995 and January 1996, resulting in the present program.</p>
<p><b>ofm2opl</b> was based on the WEB source code for <b><a href="/docs/linux/man/1-tftopl/">tftopl</a></b>(1), although nowadays it is a link to <b>omfonts</b>, implemented entirely in C.</p>
<p>The primary authors of Omega were John Plaice and Yannis Haralambous. Omega (and Aleph) are now maintained as part of TeX Live.</p>
<p>This manual page was written by C.M. Connelly for the Debian GNU/Linux system. Both the program and the man page are now maintained as part of TeX Live.</p>
<p>Bug reports and general discussion: https://lists.tug.org/omega</p>
