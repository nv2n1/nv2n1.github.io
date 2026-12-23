---

title: "ovf2ovp(1)"
name: "ovf2ovp"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ovf2ovp/"
description: "ovf2ovp – convert Omega and TeX virtual font (ovf) files to property list (ovp) files"
---

<p>ovf2ovp – convert Omega and TeX virtual font (ovf) files to property list (ovp) files</p> <h2>SYNOPSIS</h2>
<pre><code>ovf2ovp [options] ovfname[.ovf]
    [ofmname[.ofm]
  [ovpfile[.ovp]]]</code></pre><h2>DESCRIPTION</h2>
<p><b>ovf2ovp</b> translates a virtual font (<i>.ovf</i>) file, <i>ovfname</i>, and its companion font metric (<i>.ofm</i>) file, <i>ofmname</i>, into a human-readable property-list format (<i>.vpl</i>). The program writes to standard output (by default) or to a file specified as <i>ovpname</i>.</p>
<p>The program also works with TeX virtual font files (<i>.vf</i> and <i>.tfm</i>), producing TeX virtual property list (<i>.vpl</i>) files.</p> <h2>OPTIONS</h2>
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
<p>These are the same options as in <b><a href="/docs/linux/man/1-ofm2opl/">ofm2opl</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-omega/">omega</a></b>(1), <b><a href="/docs/linux/man/1-aleph/">aleph</a></b>(1), <b><a href="/docs/linux/man/1-ovp2ovf/">ovp2ovf</a></b>(1), <b><a href="/docs/linux/man/1-ofm2opl/">ofm2opl</a></b>(1), <b><a href="/docs/linux/man/1-opl2ofm/">opl2ofm</a></b>(1), <b><a href="/docs/linux/man/1-pltotf/">pltotf</a></b>(1), <b><a href="/docs/linux/man/1-tftopl/">tftopl</a></b>(1), <b><a href="/docs/linux/man/1-vftovp/">vftovp</a></b>(1), <b><a href="/docs/linux/man/1-vptovf/">vptovf</a></b>(1)</p> <h2>AUTHOR</h2>
<p>The original <b>tftopl</b> program was written by D.E. Knuth. The updates for Omega were written by John Plaice and Yannis Haralambous. See also <b><a href="/docs/linux/man/1-ofm2opl/">ofm2opl</a></b>(1).</p>
<p>This manual page was written by C.M. Connelly for the Debian GNU/Linux system. Both the program and the man page are now maintained as part of TeX Live.</p>
<p>Bug reports and general discussion: https://lists.tug.org/omega</p>
