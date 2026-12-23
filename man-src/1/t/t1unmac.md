---

title: "t1unmac(1)"
name: "t1unmac"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t1unmac/"
description: "t1unmac – translate a Mac PostScript Type 1 font into PFA or PFB format"
---

<p>t1unmac – translate a Mac PostScript Type 1 font into PFA or PFB format</p> <h2>SYNOPSIS</h2>
<pre><code>t1unmac [-a|-b] [-r] [input
    [output]]</code></pre><h2>DESCRIPTION</h2>
<p><b>t1unmac</b> extracts POST resources from a Macintosh PostScript font file and creates a PFA (hexadecimal) or PFB (binary) font file. The file <i>input</i> should be in MacBinary I or II, AppleSingle, AppleDouble, or BinHex format, or it can be a raw resource fork. If the file is a raw resource fork, you need to give the `--raw' option; otherwise <b>t1unmac</b> should automatically figure out what kind of file you have. If the file <i>output</i> is not specified output goes to the standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--pfa</b>, <b>-a</b></dt> 
<dd>Output in PFA (ASCII) format.</dd> 
<dt><b>--pfb</b>, <b>-b</b></dt> 
<dd>Output in PFB (binary) format. This is the default.</dd> 
<dt><b>--raw</b>, <b>-r</b></dt> 
<dd>Indicates that the input is a raw resource fork.</dd> 
<dt><b>--macbinary</b></dt> 
<dd>Indicates that the input is in MacBinary I or II format.</dd> 
<dt><b>--applesingle</b></dt> 
<dd>Indicates that the input is in AppleSingle format.</dd> 
<dt><b>--appledouble</b></dt> 
<dd>Indicates that the input is in AppleDouble format.</dd> 
<dt><b>--binhex</b></dt> 
<dd>Indicates that the input is in BinHex 4.0 format.</dd> 
<dt><b>--block-length=</b><i>num, </i><b>-l</b><i> num</i></dt> 
<dd>PFB only: Set the maximum output block length to <i>num.</i> The default length is as large as memory allows.</dd> 
<dt><b>--line-length=</b><i>num, </i><b>-l</b><i> num</i></dt> 
<dd>PFA only: Set the maximum length of encrypted lines in the output to <i>num.</i> (These are the lines consisting wholly of hexadecimal digits.) The default is 64.</dd>
</dl> <h2>EXAMPLES</h2>
<p>On Mac OS X, you can use <b>t1unmac</b> to translate a font into PFA or PFB format as follows:</p>
<pre>% <b>t1unmac</b> --raw FONTFILENAME/..namedfork/rsrc &gt; OUTPUT</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-t1mac/">t1mac</a></b>(1), <b><a href="/docs/linux/man/1-t1ascii/">t1ascii</a></b>(1), <b><a href="/docs/linux/man/1-t1binary/">t1binary</a></b>(1), <b><a href="/docs/linux/man/1-t1asm/">t1asm</a></b>(1), <b><a href="/docs/linux/man/1-t1disasm/">t1disasm</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Lee Hetherington (ilh@lcs.mit.edu) <br/> Eddie Kohler (ekohler@gmail.com)</p>
<p>Ported to Microsoft C/C++ Compiler and MS-DOS operating system by Kai-Uwe Herbing (herbing@netmbx.netmbx.de).</p>
