---
title: "PDF::Builder::Resource::Font::Postscript(3)"
name: "pdf-builder-resource-font-postscript"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-font-postscript/"
description: "PDF::Builder::Resource::Font::Postscript – Support routines for using PostScript (Type 1) fonts"
---

<p>PDF::Builder::Resource::Font::Postscript – Support routines for using PostScript (Type 1) fonts</p>
<p>Inherits from PDF::Builder::Resource::Font</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    PDF::Builder::Resource::Font::Postscript-&gt;new($pdf, $psfile, %opts)
</pre>

<p>Create an object for a PostScript font. Handles ASCII (.pfa), binary (.pfb), and T1 (.t1) font files, as well as ASCII (.afm) and binary (.pfm) metrics files.</p><p>See &quot;PS Fonts&quot; in PDF::Builder::Docs for additional information.</p>
<p>Valid %opts are:</p>
<dl> 
<dt>encode</dt> 
<dd>Changes the encoding of the font from its default. Notice that the encoding (<i>not</i> the entire font's glyph list) is shown in a PDF object (record), listing 256 glyphs associated with this encoding (<i>and</i> that are available in this font).</dd> 
<dt>afmfile</dt> 
<dd>Specifies the location of the <i>ASCII</i> font metrics file (.afm). It may be used with either an ASCII (.pfa) or binary (.pfb) glyph file. <p>&quot;afm_file&quot; is still accepted as an (older) <b>alternative</b> to &quot;afmfile&quot;.</p> </dd> 
<dt>pfmfile</dt> 
<dd>Specifies the location of the <i>binary</i> font metrics file (.pfm). It may be used with either an ASCII (.pfa) or binary (.pfb) glyph file. <p>&quot;pfm_file&quot; is still accepted as an (older) <b>alternative</b> to &quot;pfmfile&quot;.</p> </dd> 
<dt>pdfname</dt> 
<dd>Changes the reference-name of the font from its default. The reference-name is normally generated automatically and can be retrieved via $pdfname=$font-&gt;<b>name()</b>.</dd> 
<dt>dokern</dt> 
<dd>Enables kerning if data is available. <p>&quot;kerning&quot; is still accepted as an (older) <b>alternative</b> to &quot;dokern&quot;.</p> </dd>
</dl>
