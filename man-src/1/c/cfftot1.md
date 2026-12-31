---

title: "cfftot1(1)"
name: "cfftot1"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cfftot1/"
description: "cfftot1 – convert PostScript font from CFF to Type 1"
---

<p>cfftot1 – convert PostScript font from CFF to Type 1</p> <h2>SYNOPSIS</h2>
<pre><code>cfftot1 [-a] [input [output]]</code></pre><h2>DESCRIPTION</h2>
<p><b>Cfftot1</b> converts PostScript font programs in the Compact Font Format (CFF) into Type 1 font programs in PFB or PFA format, preserving all hints that can be represented in Type 1. The input file should be a raw CFF file or a PostScript-flavored OpenType font. If the file <i>output</i> is not specified output goes to the standard output. If the file <i>input</i> is not specified input comes from the standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b><i>, </i><b>--pfa</b></dt> 
<dd>Output font in ASCII PFA format.  </dd> 
<dt><b>-b</b><i>, </i><b>--pfb</b></dt> 
<dd>Output font in binary PFB format. This is the default.  </dd> 
<dt><b>-n</b><i> name, </i><b>--name</b><i> name</i></dt> 
<dd>Output the CFF's component font named <i>name</i>. CFF files can contain more than one font, although few do. Use this option to select a particular font from a multi-font collection. By default cfftot1 chooses the collection's first font.  </dd> 
<dt><b>-o</b><i> file, </i><b>--output</b><i> file</i></dt> 
<dd>Write output font to <i>file</i> instead of the standard output.  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not generate any error messages.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version number and some short non-warranty information and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-t1binary/">t1binary</a></b>(1), <b><a href="/docs/linux/man/1-t1ascii/">t1ascii</a></b>(1)</p>
<p><i>Adobe Type 1 Font Format</i></p>
<p>Adobe Technical Notes #5176, <i>The Compact Font Format Specification</i>, and #5177, <i>The Type 2 Charstring Format</i></p>
<p><i>OpenType Specification</i>, Version 1.4</p> <h2>AUTHOR</h2>
<p>Eddie Kohler (ekohler@gmail.com)</p>
