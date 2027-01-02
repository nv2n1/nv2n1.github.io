---
title: "PDF::Builder::Resource::CIDFont(3)"
name: "pdf-builder-resource-cidfont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-cidfont/"
description: "PDF::Builder::Resource::CIDFont – Base class for CID fonts"
---

<p>PDF::Builder::Resource::CIDFont – Base class for CID fonts</p>
<p>Inherits from PDF::Builder::Resource::BaseFont</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $font = PDF::Builder::Resource::CIDFont-&gt;new($pdf, $name)
</pre>

<p>Returns a cid-font object, base class for all CID-based fonts.</p> <h3>glyphByCId</h3>
<pre>    $n = $font-&gt;glyphByCId($gid)
</pre>

<p>Returns a character's glyph name (string), given its glyph ID.</p> <h3>uniByCId</h3>
<pre>    $u = $font-&gt;uniByCId($gid)
</pre>

<p>Returns a character's Unicode point, given its glyph ID. If no match, return U+0000.</p> <h3>cidByUni</h3>
<pre>    $c = $font-&gt;cidByUni($uid)
</pre>

<p>Returns a glyph ID, given its Unicode point.</p> <h3>cidByEnc</h3>
<pre>    $c = $font-&gt;cidByEnc($char)
</pre>

<p>Returns a character's glyph ID, given its encoding (single byte value 0 to 255).</p> <h3>wxByCId</h3>
<pre>    $w = $font-&gt;wxByCId($gid)
</pre>

<p>Returns a character's width, given its glyph ID. Typically this is based on a 1000 unit wide grid.</p> <h3>wxByUni</h3>
<pre>    $w = $font-&gt;wxByUni($uid)
</pre>

<p>Returns a character's width, given its Unicode point. Typically this is based on a 1000 unit wide grid.</p> <h3>wxByEnc</h3>
<pre>    $w = $font-&gt;wxByEnc($enc)
</pre>

<p>Returns a character's width, given its encoding (a single byte character in the range 0 to 255). Typically this is based on a 1000 unit wide grid.</p> <h3>width</h3>
<pre>    $w = $font-&gt;width($string)
</pre>

<p>Returns a string's width. This is typically based on a 1000 wide grid for each glyph.</p> <h3>width_cid</h3>
<pre>    $w = $font-&gt;width_cid($gid)
</pre>

<p>Returns a character's width, given its glyph ID. This is typically based on a 1000 wide grid for a glyph.</p> <h3>cidsByStr</h3>
<pre>    $cidstring = $font-&gt;cidsByStr($string)
</pre>

<p>Returns the cid-string (as a single text string, not an array) from string, based on the font's encoding map.</p> <h3>cidsByUtf</h3>
<pre>    $cidstring = $font-&gt;cidsByUtf($utf8string)
</pre>

<p>Returns the CID-encoded string (a text string, not an array) from utf8-string.</p> <h3>textByStr</h3>
<pre>    $cid_string = $font-&gt;textByStr($text)
</pre>

<p>Returns a cid text string, given a text string.</p> <h3>textByStrKern</h3>
<pre>    $cid_string = $font-&gt;textByStrKern($text, $size, $indent)
</pre>

<p>Returns a cid string, given character text, size, and indentation.</p> <h3>text</h3>
<pre>    $stream_str = $font-&gt;text($text, $size, $indent)
</pre>

<p>Returns a PDF text stream-ready code block to output the given text.</p> <h3>text_cid</h3>
<pre>    $stream_str = $font-&gt;text_cid($text, $size)
</pre>

<p>Returns a PDF text stream-ready output using glyph IDs, given input text and size.</p> <h3>text_cid_kern</h3>
<pre>    $font-&gt;text_cid_kern($text, $size, $indent)
</pre>

<p>Returns a PDF output-ready stream command using glyph IDs, given text, size, and indentation.</p> <h3>encodeByName</h3>
<pre>    $font = $font-&gt;encodeByName($enc)
</pre>

<p>Returns updated $font object, given an input encoding.</p> <h3>glyphNum</h3>
<pre>    $g_or_w = $font-&gt;glyphNum()
</pre>

<p>If 'glyphs' table is defined for a font, return its size; otherwise, return the 'wx' widths table size.</p>
