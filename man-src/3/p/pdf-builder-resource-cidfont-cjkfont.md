---
title: "PDF::Builder::Resource::CIDFont::CJKFont(3)"
name: "pdf-builder-resource-cidfont-cjkfont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-cidfont-cjkfont/"
description: "PDF::Builder::Resource::CIDFont::CJKFont – Base class for CJK fonts"
---

<p>PDF::Builder::Resource::CIDFont::CJKFont – Base class for CJK fonts</p>
<p>Inherits from PDF::Builder::Resource::CIDFont</p>
<p>Note: CJK font support is somewhat obsolete. Try directly using an up-to-date TTF or OTF font, with UTF-8 input, instead.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $font = PDF::Builder::Resource::CIDFont::CJKFont-&gt;new($pdf, $cjkname, %opts)
</pre>

<p>Returns a cjk-font object.</p>
<ul> <li><b>Traditional Chinese:</b> Ming, Ming-Bold, Ming-Italic, Ming-BoldItalic</li> <li><b>Simplified Chinese:</b> Song, Song-Bold, Song-Italic, Song-BoldItalic</li> <li><b>Korean:</b> MyungJo, MyungJo-Bold, MyungJo-Italic, MyungJo-BoldItalic</li> <li><b>Japanese (Mincho):</b> KozMin, KozMin-Bold, KozMin-Italic, KozMin-BoldItalic</li> <li><b>Japanese (Gothic):</b> KozGo, KozGo-Bold, KozGo-Italic, KozGo-BoldItalic</li>
</ul>
<p>Defined Options (%opts):</p>
<dl> 
<dt>encode</dt> 
<dd>specify fonts encoding for non-utf8 text.</dd>
</dl> <h3>glyphByCId</h3>
<pre>    $n = $font-&gt;glyphByCId($gid)
</pre>

<p>Returns a character's glyph name (string), given its glyph ID.</p>
