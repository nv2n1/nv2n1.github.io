---

title: "t1ascii(1)"
name: "t1ascii"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t1ascii/"
description: "t1ascii – convert PostScript Type 1 font from binary to ASCII"
---

<p>t1ascii – convert PostScript Type 1 font from binary to ASCII</p> <h2>SYNOPSIS</h2>
<pre><code>t1ascii [-l length] [input
    [output]]</code></pre><h2>DESCRIPTION</h2>
<p><b>t1ascii</b> converts Adobe Type 1 font programs in PFB (binary) format to PFA (hexadecimal) format. If the file <i>output</i> is not specified output goes to the standard output. If the file <i>input</i> is not specified input comes from the standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--line-length=</b><i>num, </i><b>-l</b><i> num</i></dt> 
<dd>Set the maximum length of encrypted lines in the output to <i>num.</i> (These are the lines consisting wholly of hexadecimal digits.) The default is 64.</dd> 
<dt><b>--warnings</b>, <b>-w</b></dt> 
<dd>Warn when the input font contains lines longer than 255 characters. Long lines don't strictly conform to Adobe's Document Structuring Conventions, and may cause problems with older software.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-t1binary/">t1binary</a></b>(1), <b><a href="/docs/linux/man/1-t1unmac/">t1unmac</a></b>(1), <b><a href="/docs/linux/man/1-t1mac/">t1mac</a></b>(1), <b><a href="/docs/linux/man/1-t1asm/">t1asm</a></b>(1), <b><a href="/docs/linux/man/1-t1disasm/">t1disasm</a></b>(1)</p>
<p><i>Adobe Type 1 Font Format</i></p> <h2>AUTHORS</h2>
<p>Lee Hetherington (ilh@lcs.mit.edu) <br/> Eddie Kohler (ekohler@gmail.com)</p>
<p>Ported to Microsoft C/C++ Compiler and MS-DOS operating system by Kai-Uwe Herbing (herbing@netmbx.netmbx.de).</p>
