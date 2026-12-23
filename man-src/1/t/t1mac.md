---

title: "t1mac(1)"
name: "t1mac"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t1mac/"
description: "t1mac – translate a PFA or PFB PostScript Type 1 font into Macintosh format"
---

<p>t1mac – translate a PFA or PFB PostScript Type 1 font into Macintosh format</p> <h2>SYNOPSIS</h2>
<pre><code>t1mac [--macbinary | --applesingle |
    --appledouble | --binhex | --raw] [--filename
    name] [input [output]]</code></pre><h2>DESCRIPTION</h2>
<p><b>t1mac</b> reads a PFA (hexadecimal) or PFB (binary) PostScript Type 1 font file and generates an equivalent Macintosh Type 1 font file. The output file can be in MacBinary II, AppleSingle, AppleDouble, or BinHex format, or it can be a raw resource fork. The default is MacBinary II; use an option to choose a different format. If the <i>output</i> file is not specified output goes to the standard output.</p>
<p>WARNING: The output of <b>t1mac</b> is not sufficient to use the font, since Macintoshes can't read raw Type 1 fonts. You will need to create a font suitcase containing bitmap fonts if you do not have such a suitcase for the font already. <b>t1mac</b> cannot help you do this.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--raw</b>, <b>-r</b></dt> 
<dd>Indicates that output should be a raw resource fork.</dd> 
<dt><b>--macbinary</b></dt> 
<dd>Indicates that output should be in MacBinary I or II format. This is the default.</dd> 
<dt><b>--applesingle</b></dt> 
<dd>Indicates that output should be in AppleSingle format.</dd> 
<dt><b>--appledouble</b></dt> 
<dd>Indicates that output should be in AppleDouble format.</dd> 
<dt><b>--binhex</b></dt> 
<dd>Indicates that output should be in BinHex 4.0 format.</dd> 
<dt><b>--filename</b>=<i>name</i>, <b>-n</b> <i>name</i></dt> 
<dd>Sets the Macintosh filename of the output font to <i>name</i>. The default is to construct the filename from the font's name using established Macintosh conventions. This option is not useful when output is a raw resource fork.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-t1unmac/">t1unmac</a></b>(1), <b><a href="/docs/linux/man/1-t1ascii/">t1ascii</a></b>(1), <b><a href="/docs/linux/man/1-t1binary/">t1binary</a></b>(1), <b><a href="/docs/linux/man/1-t1asm/">t1asm</a></b>(1), <b><a href="/docs/linux/man/1-t1disasm/">t1disasm</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Eddie Kohler (ekohler@gmail.com)</p>
