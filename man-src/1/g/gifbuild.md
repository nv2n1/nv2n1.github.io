---
title: "gifbuild(1)"
name: "gifbuild"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gifbuild/"
description: "gifbuild – dump GIF data in a textual format, or undump it to a GIF"
---

<p>gifbuild – dump GIF data in a textual format, or undump it to a GIF</p> <h2>SYNOPSIS</h2>
<pre><code>gifbuild [-v] [-a] [-d] [-t translation-table] [-h] [gif-file]</code></pre><h2>OPTIONS</h2>
<p>A program to convert a series of editable text GIF icon specifications and named GIF files into a multi-image GIF, usable as a graphic resource file. It can also dump existing GIFs in this format. Both directions are lossless and mutually inverse.</p>
<p>When dumping a GIF, certain sanity checks are performed which may result in a warning emitted to standard error.</p>
<p>If no GIF file is given, gifbuild will try to read a text input from stdin.</p> <h2>SPECIFICATION SYNTAX</h2>
<p>Here is a syntax summary in informal BNF. The token `NL' represents a required newline.</p>
 <pre>&lt;gif-spec&gt; ::= &lt;header-block&gt; &lt;image-block&gt;...
&lt;header-block&gt; ::= &lt;header-declaration&gt;...
&lt;header-declaration ::=
		| screen width &lt;digits&gt; NL
		| screen height &lt;digits&gt; NL
		| screen colors &lt;digits&gt; NL
		| screen background &lt;digits&gt; NL
		| pixel aspect byte &lt;digits&gt; NL
		| screen map &lt;color-table&gt; NL
&lt;color-table&gt; ::= &lt;color-declaration&gt;... end NL
&lt;color-declaration&gt; ::= rgb &lt;digits&gt; &lt;digits&gt; &lt;digits&gt; [ is &lt;key&gt;] NL
                | sort flag {on|off} NL
&lt;image-block&gt; ::= include &lt;file-name&gt; NL
		| image NL
			&lt;image-declaration&gt;...
			&lt;raster-picture&gt;
			[ &lt;extension&gt; ]
&lt;image-declarations&gt; ::= image top &lt;digits&gt; NL
			| image left &lt;digits&gt; NL
			| image interlaced NL
			| image map &lt;color-table&gt; NL
			| image bits &lt;digits&gt; by &lt;digits&gt; [hex|ascii] NL &lt;raster-block&gt;
&lt;extension&gt; := &lt;comment&gt; NL &lt;extension-block&gt; NL end NL
		| &lt;plaintext&gt; NL &lt;extension-block&gt; NL end NL
                | graphics control NL &lt;GCB-part&gt; NL end NL
                | netscape loop  &lt;digits&gt; NL
		| extension &lt;hex-digits&gt; NL &lt;extension-block&gt; NL end NL
&lt;GCB-part&gt; ::= disposal mode &lt;digits&gt; NL
                | user input flag {on|off} NL
                | delay &lt;digits&gt; NL
                | transparent index &lt;digits&gt; NL
</pre> <p>If the data types of the “screen height”, “screen width”, “screen background”, “image top”, and “image left” declarations aren't obvious to you, what are you doing with this software?</p>
<p>The “pixel aspect byte” declaration sets an integer denominator for a fraction expressing the pixel aspect ratio. See the GIF standard for details; this field is actually long obsolete.</p>
<p>A color table declares color indices (in ascending order from 0) and may associate them with key characters (these associations are absent when the map is more than 94 colors lang and raster blocks using it must use hex pairs). These characters can later be used in raster blocks. As these must be printable and non-whitespace, you can only specify 94 colors per icon. Life is like that sometimes.</p>
<p>A color table declaration can also set the table's sort flag with &quot;sort flag on&quot; or &quot;sort flag off&quot; on any line before the end.</p>
<p>An “ascii” raster block is just a block of key characters (used for a color map of 94 or fewer colors). A “hex” raster block uses hex digit pairs instead (used for a color map with more than 94 colors). The default is ASCII. It should be sized correctly for the “image bits” declaration that leads it. Raster blocks from interlaced GIFs are dumped with the lines in non-interlaced order.</p>
<p>The “comment”, “plaintext” or “graphics control” keywords lead defined GIF89 extension record data. The final GIF89 type, graphics control and application block, are not yet supported, but the code does recognize a Netscape loop block. You can also say “extension” followed by a hexadecimal record type. All of these extension declarations must be followed by an extension block, which is terminated by the keyword “end” on its own line.</p>
<p>An extension block is a series of text lines, each interpreted as a string of bytes to fill an extension block (the terminating newline is stripped). Text may include standard C-style octal and hex escapes preceded by a backslash.</p>
<p>A graphics control block declaration creates a graphics control extension block; for the field semantics see the GIF89 standard, part 23.</p>
<p>A netscape loop declaration creates an application extension block containing a NETSCAPE 2.0 animation loop control with a specified repeat count (repeat count 0 means loop forever). This must be immediately after the header declaration. These loop blocks are interpreted by the Netscape/Mozilla/Firefox line of browsers.</p>
<p>All &lt;digits&gt; tokens are interpreted as decimal numerals; &lt;hex-digits&gt; tokens are interpreted as two hex digits (a byte). All coordinates are zero-origin with the top left corner (0,0). Range checking is weak and signedness checking nonexistent; caveat hacker!</p>
<p>In general, the amount of whitespace and order of declarations within a header or image block is not significant, except that a raster picture must immediately follow its “image bits” bits declaration.</p>
<p>The “include” declaration includes a named GIF as the next image. The global color maps of included GIFs are merged with the base table defined by any “screen color” declaration. All images of an included multi-image GIF will be included in order.</p>
<p>Comments (preceded with “#”) will be ignored.</p> <h2>OPTIONS</h2>
<p>-v</p>
<p>Verbose mode (show progress). Enables printout of running scan lines.</p>
<p>-d</p>
<p>Dump the input GIF file(s) into the text form described above.</p>
<p>-t</p>
<p>Specify name characters to use when dumping raster blocks. Only valid with -d option.</p>
<p>-h</p>
<p>Print one line of command line help, similar to Usage above.</p> <h2>BUGS</h2>
<p>Error checking is rudimentary.</p> <h2>EXAMPLE:</h2>
<p>A sample icon file called sample.ico is included in the pic directory of the GIFLIB source distribution.</p> <h2>AUTHOR</h2>
<p>Eric S. Raymond &lt;esr@thyrsus.com&gt;</p>
