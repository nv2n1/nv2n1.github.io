---
title: "mdbFontEncoding(5)"
name: "mdbfontencoding"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mdbfontencoding/"
description: "mdbFontEncoding – Font Encoding"
---

<p>mdbFontEncoding – Font Encoding</p>
 <h2>DESCRIPTION</h2>
<p>The m17n library loads information about the encoding of each font form the m17n database by the tags &lt;font, encoding&gt;. The data is loaded as a plist of this format.</p>

<pre>FONT-ENCODING ::= PER-FONT *
PER-FONT ::= '(' FONT-SPEC ENCODING [ REPERTORY ] ')'
FONT-SPEC ::=
    '(' [ FOUNDRY FAMILY
          [ WEIGHT [ STYLE [ STRETCH [ ADSTYLE ]]]]]
    REGISTRY ')'
ENCODING ::= SYMBOL</pre>
<p>FONT-SPEC is to specify properties of a font. FOUNDRY to REGISTRY are symbols corresponding to #Mfoundry to #Mregistry property of a font. See <b>m17nFont</b> for the meaning of each property.</p>
<p>For instance, this FONT-SPEC<b>:</b></p>

<pre>    (nil alice0 lao iso8859-1)</pre>
<p>should be applied to all fonts whose family name is 'alice0 lao', and registry is 'iso8859-1'.</p>
<p>ENCODING<b> is a symbol representing a charset. A font matching FONT-SPEC</b> supports all characters of the charset, and a character code is mapped to the corresponding glyph code of the font by this charset.</p>
<p>REPERTORY<b> is a symbol representing a charset or 'nil'. Omitting it is the same as specifying ENCODING</b> as REPERTORY<b>. If it is not 'nil', the charset specifies the repertory of the font, i.e, which character it supports. Otherwise, whether a specific character is supported by the font or not is asked to each font driver.</b></p>
<p>For so called Unicode fonts (registry is 'iso10646-1'), it is recommended to specify 'nil' as REPERTORY<b> because such fonts usually supports only a subset of Unicode characters.</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
