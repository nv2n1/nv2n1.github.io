---
title: "mdbFontSize(5)"
name: "mdbfontsize"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mdbfontsize/"
description: "mdbFontSize – Font Size"
---

<p>mdbFontSize – Font Size</p>
 <h2>DESCRIPTION</h2>
<p>In some case, a font contains incorrect information about its size (typically in the case of a hacked TrueType font), which results in a bad text layout when such a font is used in combination with the other fonts. To overcome this problem, the m17n library loads information about font-size adjustment from the m17n database by the tags &lt;font, resize&gt;. The data is loaded as a plist of this format.</p>

<pre>FONT-SIZE-ADJUSTMENT ::= PER-FONT *
PER-FONT ::= '(' FONT-SPEC ADJUST-RATIO ')'
FONT-SPEC ::=
    '(' [ FOUNDRY FAMILY
          [ WEIGHT [ STYLE [ STRETCH [ ADSTYLE ]]]]]
    REGISTRY ')'
ADJUST-RATIO ::= INTEGER</pre>
<p>FONT-SPEC is to specify properties of a font. FOUNDRY to REGISTRY are symbols corresponding to #Mfoundry to #Mregistry property of a font. See <b>m17nFont</b> for the meaning of each property.</p>
<p>ADJUST-RATIO<b> is an integer number specifying by percentage how much the font-size must be adjusted. For instance, this PER-FONT</b>:</p>

<pre>    ((devanagari-cdac) 150)</pre>
<p>instructs the font handler of the m17n library to open a font of 1.5 times bigger than a requested size on opening a font whose registry is 'devanagari-cdac'.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
