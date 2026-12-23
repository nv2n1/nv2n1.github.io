---

title: "t1binary(1)"
name: "t1binary"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t1binary/"
description: "t1binary – convert PostScript Type 1 font from ASCII to binary"
---

<p>t1binary – convert PostScript Type 1 font from ASCII to binary</p> <h2>SYNOPSIS</h2>
<pre><code>t1binary [-l length] [input
    [output]]</code></pre><h2>DESCRIPTION</h2>
<p><b>t1binary</b> converts Adobe Type 1 font programs in PFA (hexadecimal) format to PFB (binary) format. If the file <i>output</i> is not specified output goes to the standard output. If the file <i>input</i> is not specified input comes from the standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--block-length=</b><i>length, </i><b>-l</b><i> length</i></dt> 
<dd>Set the maximum length of sections in PFB output to <i>length.</i> The default length is as large as memory allows.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-t1ascii/">t1ascii</a></b>(1), <b><a href="/docs/linux/man/1-t1unmac/">t1unmac</a></b>(1), <b><a href="/docs/linux/man/1-t1mac/">t1mac</a></b>(1), <b><a href="/docs/linux/man/1-t1disasm/">t1disasm</a></b>(1), <b><a href="/docs/linux/man/1-t1asm/">t1asm</a></b>(1)</p>
<p><i>Adobe Type 1 Font Format</i></p> <h2>AUTHORS</h2>
<p>Lee Hetherington (ilh@lcs.mit.edu) <br/> Eddie Kohler (ekohler@gmail.com)</p>
<p>Ported to Microsoft C/C++ Compiler and MS-DOS operating system by Kai-Uwe Herbing (herbing@netmbx.netmbx.de).</p>
