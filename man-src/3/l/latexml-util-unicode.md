---
title: "LaTeXML::Util::Unicode(3)"
name: "latexml-util-unicode"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-util-unicode/"
description: "\"LaTeXML::Util::Unicode\" – Unicode Utilities."
---

<p>&quot;LaTeXML::Util::Unicode&quot; – Unicode Utilities.</p> <h2>SYNOPSIS</h2>
<p>"LaTeXML::Util::Unicode" provides several useful utilities for manipulating Unicode for LaTeXML, mostly to assist with mathematics.</p><h2>DESCRIPTION</h2>
<dl> 
<dt>&quot;$string = UTF($codepoint);&quot;</dt> 
<dd>Converts the given numeric codepoint to unicode. This is useful for codepoints under 255, such as UTF(0xA0) for non-breaking space, which perl does not reliably handle.</dd> 
<dt>&quot;$mathvariant = unicode_mathvariant($font);&quot;</dt> 
<dd>Converts the font to a Unicode-appropriate mathvariant. The font should be in the string form generally found during post-processing, eg &quot;bold italic&quot;. The mathvariant returned can be used in MathML, or passed to &quot;unicode_convert&quot; to convert strings into the given style.</dd> 
<dt>&quot;$unicode = unicode_convert($string,$style);&quot;</dt> 
<dd>Converts the given string to the codepoints correspinding to the requested style. Returns undef if not all characters in the string can be converted. The recognized styles are &quot;bold&quot;, &quot;italic&quot;, &quot;bold-italic&quot;, &quot;sans-serif&quot;, &quot;bold-sans-serif&quot;, &quot;sans-serif-italic&quot;, &quot;sans-serif-bold-italic&quot;, &quot;monospace&quot;, &quot;script&quot;, &quot;bold-script&quot;, &quot;fraktur&quot;, &quot;bold-fraktur&quot;, &quot;double-struck&quot;, as well as &quot;superscript&quot; and &quot;subscript&quot;.</dd>
</dl>
