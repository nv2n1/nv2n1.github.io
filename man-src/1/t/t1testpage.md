---

title: "t1testpage(1)"
name: "t1testpage"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t1testpage/"
description: "t1testpage – create a PostScript proof for a Type 1 font"
---

<p>t1testpage – create a PostScript proof for a Type 1 font</p> <h2>SYNOPSIS</h2>
<pre><code>t1testpage [font...]</code></pre><h2>DESCRIPTION</h2>
<p><b>T1testpage</b> creates a PostScript proof document for the specified Type 1 font file and writes it to the standard output. The proof shows every glyph in the font, including its glyph name and encoding. The <i>font</i> argument should be the name of a PFA or PFB font file. If more than one <i>font</i> is given, the output proof contains all the fonts in order. If <i>font</i> is omitted, t1testpage will read a font file from the standard input.</p>
<p>T1testpage is preliminary software.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-g</b> <i>glyphs</i>, <b>--glyph=</b><i>glyphs</i></dt> 
<dd>Print only glyphs matching <i>glyphs</i>. The argument is a glyph pattern, using shell-like matching rules; thus, <b>-g </b>'A*' will match the glyphs 'A', 'Atilde', and 'Ampersand', among others. You can give this option multiple times, or supply multiple space-separated patterns in a single option.  </dd> 
<dt><b>-s</b>, <b>--smoke</b></dt> 
<dd>Print smoke proofs, one glyph per page. This option is preliminary.  </dd> 
<dt><b>-o</b> <i>file</i>, <b>--output=</b><i>file</i></dt> 
<dd>Write the output proof to <i>file</i> instead of the standard output.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version number and some short non-warranty information and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Eddie Kohler (ekohler@gmail.com)</p>
