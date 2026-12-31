---

title: "showfont(1)"
name: "showfont"
section: "1"
letter: "s"
url: "/docs/linux/man/1-showfont/"
description: "showfont – font dumper for X font server"
---

<p>showfont – font dumper for X font server</p> <h2>SYNOPSIS</h2>
<pre><code>showfont [ -options ... ] -fn pattern</code></pre><h2>DESCRIPTION</h2>
<p><i>Showfont</i> displays data about a font that matches the given <i>pattern</i>. The information shown includes font information, font properties, character metrics, and character bitmaps.</p>
<p>The wildcard character &quot;*&quot; can be used to match any sequence of characters (including none) in the font name, and &quot;?&quot; can be used to match any single character. The &quot;*&quot; and &quot;?&quot; characters must be quoted to prevent them from being expanded by the shell. If no pattern is given, &quot;*&quot; is assumed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server <i>servername</i></b></dt> 
<dd>The X font server to contact. <i>servername</i> must be specified in one of the formats defined in the <i>Font Server Names</i> section of <a href="/docs/linux/man/7-x/">X</a>(7). If not specified, the server name in the <b>FONTSERVER</b> environment variable is used.</dd> 
<dt><b>-fn</b><i> name</i></dt> 
<dd>The font to display.</dd> 
<dt><b>-lsb</b></dt> 
<dd>The bit order of the font should be requested as LSBFirst (least significant bit first).</dd> 
<dt><b>-msb</b></dt> 
<dd>The bit order of the font should be requested as MSBFirst (most significant bit first).</dd> 
<dt><b>-LSB</b></dt> 
<dd>The byte order of the font should be requested as LSBFirst (least significant byte first).</dd> 
<dt><b>-MSB</b></dt> 
<dd>The byte order of the font should be requested as MSBFirst (most significant byte first).</dd> 
<dt><b>-ext[ents_only]</b></dt> 
<dd>Only the character extents should be displayed, but not the bitmaps.</dd> 
<dt><b>-start</b><i> char</i></dt> 
<dd>The start of the range of the characters to display (<i>char</i> is a number).</dd> 
<dt><b>-end</b><i> char</i></dt> 
<dd>The end of the range of the characters to display (<i>char</i> is a number).</dd> 
<dt><b>-unit</b><i> n</i></dt> 
<dd>The scanline unit of the font (8, 16, 32, or 64).</dd> 
<dt><b>-pad</b><i> n</i></dt> 
<dd>The scanpad unit of the font (8, 16, 32, or 64).</dd> 
<dt><b>-b[itmap_pad]</b><i> n</i></dt> 
<dd>The bitmap padding unit of the font (0, 1, or 2, where 0 is ImageRectMin, 1 is ImageRectMaxWidth and 2 is ImageRectMax).</dd> 
<dt><b>-noprops</b></dt> 
<dd>Do not show the font properties.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program version and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p>xfs(1), <a href="/docs/linux/man/1-fslsfonts/">fslsfonts</a>(1), <a href="/docs/linux/man/1-fstobdf/">fstobdf</a>(1), <a href="/docs/linux/man/1-xlsfonts/">xlsfonts</a>(1), <a href="/docs/linux/man/7-x/">X</a>(7).</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>FONTSERVER</b></dt> 
<dd>the default X font server to contact. The server name must be specified in one of the formats defined in the <i>Font Server Names</i> section of <a href="/docs/linux/man/7-x/">X</a>(7).</dd>
</dl> <h2>AUTHOR</h2>
<p>Dave Lemke, Network Computing Devices, Inc.</p>
