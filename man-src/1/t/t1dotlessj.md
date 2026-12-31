---

title: "t1dotlessj(1)"
name: "t1dotlessj"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t1dotlessj/"
description: "t1dotlessj – create a dotless-j PostScript Type 1 font"
---

<p>t1dotlessj – create a dotless-j PostScript Type 1 font</p> <h2>SYNOPSIS</h2>
<pre><code>t1dotlessj [OPTIONS...] font [outputfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>T1dotlessj</b> creates a PostScript Type 1 font whose only character is a dotless 'j' matching the input font's design. It works simply by removing the dot from the input font's 'j'. The output font has three characters: '.notdef', 'space', and 'uni0237', where 'uni0237' is the dotless 'j'. The command fails if the input font already has a dotless 'j' character, or if there seems to be no dot to remove. T1dotlessj writes the created PFA or PFB font to the standard output (but see the <b>--output</b> option); if no input file is supplied, it reads a PFA or PFB font from the standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--output</b>=<i>file</i>, <b>-o</b> <i>file</i></dt> 
<dd>Send output to <i>file</i> instead of standard output.  </dd> 
<dt><b>--pfb</b>, <b>-b</b></dt> 
<dd>Output a PFB font. This is the default.  </dd> 
<dt><b>--pfa</b>, <b>-a</b></dt> 
<dd>Output a PFA font.  </dd> 
<dt><b>--name</b>=<i>name</i>, <b>-n</b> <i>name</i></dt> 
<dd>Set the output font's PostScript name to <i>name</i>. The default is <i>InputFontName</i>LCDFJ.  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not generate any error messages.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version number and some short non-warranty information and exit.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>T1dotlessj</b> exits with one of the following values:</p>
<dl> 
<dt>0</dt> 
<dd>A dotless-j font was successfully generated.</dd> 
<dt>1</dt> 
<dd>The font already contained a dotless-j character.</dd> 
<dt>2</dt> 
<dd>The font's &quot;j&quot; character had no dot to remove.</dd> 
<dt>3</dt> 
<dd>The font had no &quot;j&quot; character.</dd> 
<dt>&gt;3</dt> 
<dd>An error occurred.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>Adobe Type 1 Font Format</i></p> <h2>AUTHOR</h2>
<p>Eddie Kohler (ekohler@gmail.com)</p>
