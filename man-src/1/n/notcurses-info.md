---
title: "notcurses-info(1)"
name: "notcurses-info"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notcurses-info/"
description: "notcurses-info – Display information about the terminal environment"
---

<p>notcurses-info – Display information about the terminal environment</p> <h2>SYNOPSIS</h2>
<pre><code>notcurses-info [-v]</code></pre><h2>DESCRIPTION</h2>
<p><b>notcurses-info</b> prints all the information it knows about the current terminal environment, including material loaded from <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b> (based on the <b>TERM</b> environment variable), replies from the terminal in response to our queries, and built-in heuristics.</p>
<p>The Unicode half block, quadrant, sextant, octant, and Braille glyphs are all included in the output. If their appearance is irregular, it might behoove you to choose another font.</p>
<p>The first five lines (the Notcurses initialization banner; see <b>notcurses_init(3)</b>) provide:</p>
<dl> 
<dt>•</dt> 
<dd>The Notcurses version and the derived terminal name, possibly including the terminal version. If Notcurses was able to unambiguously query the connected terminal, the internal name for the terminal will be shown. Otherwise, the terminal described by the <b>TERM</b> environment variable will be displayed. The terminal version is only acquired via query.</dd> 
<dt>•</dt> 
<dd>The current cell geometry, cell-pixel geometry, and the derived window pixel geometry, the size of the <b>crender</b> structure, the number of colors in the palette, and whether RGB TrueColor is supported.</dd> 
<dt>•</dt> 
<dd>The compiler name and version used to build Notcurses, the size of the <b>nccell</b> structure, and the endianness with which Notcurses was compiled. This buildtime endianness must match the runtime endianness.</dd> 
<dt>•</dt> 
<dd>The version of libterminfo against which Notcurses was compiled.</dd> 
<dt>•</dt> 
<dd>The version and name of the multimedia backend.</dd>
</dl>
<p>The next five lines describe properties of the terminal environment:</p>
<dl> 
<dt>•</dt> 
<dd>The first line indicates that a given capability is present with a plus sign ('+'), or not present/detected with a minus sign ('-'):</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>af: Foreground color can be set</dd> 
<dt>•</dt> 
<dd>ab: Background color can be set</dd> 
<dt>•</dt> 
<dd>sum: Synchronized Update Mode is supported</dd> 
<dt>•</dt> 
<dd>vpa: Cursor can be moved to an absolute vertical coordinate</dd> 
<dt>•</dt> 
<dd>hpa: Cursor can be moved to an absolute horizontal coordinate</dd> 
<dt>•</dt> 
<dd>sgr0: Styling can be reset via a single escape</dd> 
<dt>•</dt> 
<dd>op: Colors can be reset via a single escape</dd> 
<dt>•</dt> 
<dd>fgop: Foreground can be reset via a single escape</dd> 
<dt>•</dt> 
<dd>bgop: Background can be reset via a single escape</dd> 
<dt>•</dt> 
<dd>bce: The back-color-erase property is in play</dd> 
<dt>•</dt> 
<dd>rect: Rectangular editing is available</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The second line is more of the same:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>bold: Boldface is available</dd> 
<dt>•</dt> 
<dd>ital: Italics are available</dd> 
<dt>•</dt> 
<dd>struck: Strikethrough is available</dd> 
<dt>•</dt> 
<dd>ucurl: Curled underlines are available</dd> 
<dt>•</dt> 
<dd>uline: Straight underlines are available</dd> 
<dt>•</dt> 
<dd>u7: Cursor position reporting</dd> 
<dt>•</dt> 
<dd>ccc: Palette can be reprogrammed</dd> 
<dt>•</dt> 
<dd>rgb: Colors can be specified as RGB wit eight bits/channel</dd> 
<dt>•</dt> 
<dd>el: Clearing can be performed through the end of the line</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The third line also covers UTF8 and decoding capabilities:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>utf8: This is a UTF8 environment</dd> 
<dt>•</dt> 
<dd>2x1: Upper- and lower-half blocks are available</dd> 
<dt>•</dt> 
<dd>2x2: Quadrant blocks are available</dd> 
<dt>•</dt> 
<dd>3x2: Sextant blocks are available</dd> 
<dt>•</dt> 
<dd>4x2: Octant blocks are available</dd> 
<dt>•</dt> 
<dd>4x2: Braille characters are available</dd> 
<dt>•</dt> 
<dd>img: Images can be decoded</dd> 
<dt>•</dt> 
<dd>vid: Video can be decoded</dd> 
<dt>•</dt> 
<dd>indn: Multiple-line scrolling is available</dd> 
<dt>•</dt> 
<dd>gpm: Connection is established to the GPM server</dd> 
<dt>•</dt> 
<dd>kbd: The Kitty keyboard protocol is in use</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The fourth line indicates the default background color, and whether that color is treated as transparent by the terminal (only <b>kitty</b> is known to do this), and the default foreground color. <b>pmouse</b> indicates whether pixel-precise mouse events are supported.</dd> 
<dt>•</dt> 
<dd>The fifth line describes the available bitmap graphics. If Sixels are available, the maximum number of color registers and maximum Sixel geometry are reported. If Linux framebuffer graphics are available, that is reported. If the Kitty graphics protocol is detected, that will be reported with &quot;rgba graphics are available&quot;; if Kitty's animation support is also present, that will be reported with &quot;rgba pixel animation support&quot;.</dd>
</dl>
<p>To the right of this material is the Notcurses homepage's URI, and the Notcurses logo (the latter only if bitmap graphics are available).</p>
<p>The final eleven lines, only printed when in a UTF8 locale, show various Unicode glyphs. The first four lines include the quadrant, sextant, octant, and box-drawing characters. The next four lines include the entire Braille set. The following two lines include many of the Symbols for Legacy Computing introduced in Unicode 13. The final line includes many emoji.</p> <h2>OPTIONS</h2>
<p><b>-v</b>: Be verbose.</p> <h2>NOTES</h2>
<p>The behavior of <b>notcurses-info</b> (and indeed all of Notcurses) depends on the <b>TERM</b> and <b>LANG</b> environment variables, the installed POSIX locales, and the installed <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b> databases.</p> <h2>SEE ALSO</h2>
<p><b>tack(1)</b>, <b>notcurses(3)</b>, <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
