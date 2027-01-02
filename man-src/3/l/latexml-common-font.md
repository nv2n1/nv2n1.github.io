---
title: "LaTeXML::Common::Font(3)"
name: "latexml-common-font"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-common-font/"
description: "\"LaTeXML::Common::Font\" – representation of fonts"
---

<p>&quot;LaTeXML::Common::Font&quot; – representation of fonts</p> <h2>DESCRIPTION</h2>
<p>&quot;LaTeXML::Common::Font&quot; represent fonts in LaTeXML. It extends LaTeXML::Common::Object.</p>
<p>This module defines Font objects. I'm not completely happy with the arrangement, or maybe just the use of it, so I'm not going to document extensively at this point.</p>
<p>The attributes are</p>

<pre> family : serif, sansserif, typewriter, caligraphic,
          fraktur, script
 series : medium, bold
 shape  : upright, italic, slanted, smallcaps
 size   : TINY, Tiny, tiny, SMALL, Small, small,
          normal, Normal, large, Large, LARGE,
          huge, Huge, HUGE, gigantic, Gigantic, GIGANTIC
 color  : any named color, default is Black
</pre>
<p>They are usually merged against the current font, attempting to mimic the, sometimes counter-intuitive, way that TeX does it, particularly for math</p> <h2>Methods</h2>
<dl> 
<dt>&quot;$font-&gt;specialize($string);&quot;</dt> 
<dd>In math mode, &quot;LaTeXML::Common::Font&quot; supports computing a font reflecting how the specific $string would be printed when $font is active; This (attempts to) handle the curious ways that lower case greek often doesn't get a different font. In particular, it recognizes the following classes of strings: single latin letter, single uppercase greek character, single lowercase greek character, digits, and others.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
