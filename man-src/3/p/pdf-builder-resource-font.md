---
title: "PDF::Builder::Resource::Font(3)"
name: "pdf-builder-resource-font"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-font/"
description: "PDF::Builder::Resource::Font – Some common support routines for font files"
---

<p>PDF::Builder::Resource::Font – Some common support routines for font files</p>
<p>Inherits from PDF::Builder::Resource::BaseFont</p> <h2>METHODS</h2> <h3>encodeByData</h3>
<pre>     $font-&gt;encodeByData($enc)
</pre>

<p>(No Information)</p> <h3>automap</h3>
<pre>    $font-&gt;automap()
</pre>

<p>This applies to core fonts (&quot;$pdf-&gt;corefont()&quot;) and PostScript fonts (&quot;$pdf-&gt;psfont()&quot;). These cannot use UTF-8 (or other multibyte character) encoded text; only single byte characters. This limits a font to a maximum of 256 glyphs (the &quot;standard&quot; single-byte encoding being used). Any other glyphs supplied with the font are inaccessible.</p><p>&quot;automap&quot; splits a font containing more than 256 glyphs into &quot;planes&quot; of single byte fonts of up to 256 glyphs, so that all glyphs may be accessed in separate &quot;fonts&quot;. An array of new fonts will be returned, with [0] being the standard code page (of the selected encoding). If there are any glyphs beyond xFF on the standard encoding page, they will be returned in one or more additional fonts of 223 glyphs each. <i>Why 223?</i> The first 32 are reserved as control characters (although they have no glyphs), and number x20 is a space. This, plus 223, gives 256 in total (the last plane may have fewer than 223 glyphs). These &quot;fonts&quot; are temporary (dynamic), though as usable as any other font.</p>
<p>Note that a plane may be <b>empty</b> (only <i>space</i> at x20 and possibly an unusable character at x21) if the previous plane was full. You might want to check if any character in the plane has a Unicode value (if not, it's empty).</p>
<p>The <i>ordering</i> of these 223 glyphs in each following plane does <i>not</i> appear to follow any particular official scheme, so be sure to reference something like &quot;examples/020_corefonts&quot; to see what is available, and what code point a glyph is at (e.g., an 'A' in the text stream will print something different if you're not on plane 0). For a given font <b>file</b>, they should be <i>consistent</i>. For instance, in Times-Roman core font, an \x21 or ! in plane[1] should always give an A+macron. Further note that new editions of font files released in the future may have changes to the glyph list and the ordering (affecting which plane a glyph appears on), so use <b>automap()</b> with caution. It appears that glyphs are sorted by Unicode number, but if a new glyph is inserted, it would bump other glyphs to new positions, and even to the next plane.</p>
<p>An example:</p>

<pre>    $fnt = $pdf-&gt;corefont('Times-Roman', 'encode' =&gt; 'latin1');
    @planes = ($fnt, $fnt-&gt;automap());  # two planes
    $text-&gt;font($planes[0], 15);  # or just $fnt will work
    $text-&gt;text('!');  # prints !
    $text-&gt;font($planes[1], 15);
    $text-&gt;text('!');  # prints A+macron
</pre>
<p>If you had used 'latin2' encoding, an \x21 on plane 1 will give an inverted ! (&amp;iexcl; HTML entity).</p>
<p>Note that &quot;$planes[$n]-&gt;fontname()&quot; should always be the desired base font (e.g., <i>Times-Roman</i>), while &quot;$planes[$n]-&gt;name()&quot; will be the font ID (e.g., <i>TiRoCBC</i>) for plane 0, while for other planes there will be a unique suffix added (e.g., <i>TiRoCBCam0</i>).</p>
<p>If you have just an occasional non-plane 0 character (or run of characters), it may be tolerable to switch back and forth between planes like this, just as typing an HTML entity once in a while when you need a Greek letter on a web page is acceptable to most people. However, if you're typing a lot of Greek text, a dedicated keyboard may be better for you. Like that, switching to a TTF font in order to be able to use UTF-8 may be easier.</p> <h3>remap</h3>
<pre>    $font-&gt;remap($enc)
</pre>

<p>(No Information)</p>
