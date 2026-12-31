---

title: "albatross(1)"
name: "albatross"
section: "1"
letter: "a"
url: "/docs/linux/man/1-albatross/"
description: "albatross – a tool for finding fonts that contain a given (Unicode) glyph."
---

<p>albatross – a tool for finding fonts that contain a given (Unicode) glyph.</p> <h2>SYNOPSIS</h2>
<pre><code>albatross [options] glyphs...</code></pre><h2>DESCRIPTION</h2>
<p><b>albatross</b> is a command line tool for finding fonts that contain a given (Unicode) glyph. It relies on Fontconfig, a library for configuring and customizing font access.</p>
<p>Albatross takes a list of glyphs as input. Three formats are supported:</p>
<dl> 
<dt>#1</dt> 
<dd>The glyph itself, e.g., <b>ß</b> (Eszett). Internally, the tool converts it to the corresponding Unicode code point.</dd> 
<dt>#2</dt> 
<dd>The glyph as a Unicode code point in the hexadecimal notation, e.g., <b>0xDF</b>. The <b>0x</b> prefix is mandatory. Note that the tool takes the value as case insensitive, e.g., <b>0xDF</b> is equal to <b>0xdf</b> (or any case combination thereof).</dd> 
<dt>#3</dt> 
<dd>The glyph as a Unicode code point using the multiset union notation, e.g, <b>U+DF</b>. The <b>U+</b> prefix is mandatory. Be mindful that this notation expects an uppercase <b>U</b>.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--show-styles</b></dt> 
<dd>Show available font styles</dd> 
<dt><b>--detailed</b></dt> 
<dd>Show a detailed font list</dd> 
<dt><b>--ansi-level</b> [n|a16|a256|tc]</dt> 
<dd>Set the default ANSI level</dd> 
<dt><b>--border-style</b> [0|1|2|3|4|5|6]</dt> 
<dd>Set the border style</dd> 
<dt><b>--or</b></dt> 
<dd>Look for each glyph separately</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit</dd> 
<dt><b>--help</b></dt> 
<dd>Show a help message and exit</dd>
</dl> <h2>BUGS</h2>
<p>Issue tracker at <a href="https://gitlab.com/islandoftex/albatross/-/issues">https://gitlab.com/islandoftex/albatross/-/issues</a>.</p>
