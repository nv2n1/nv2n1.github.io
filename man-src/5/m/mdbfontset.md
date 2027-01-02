---
title: "mdbFontset(5)"
name: "mdbfontset"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mdbfontset/"
description: "mdbFontset – Fontset"
---

<p>mdbFontset – Fontset</p>
 <h2>DESCRIPTION</h2>
<p>The m17n library loads a fontset definition from the m17n database by the tags &lt;fontset, FONTSET-NAME&gt;. The plist format of the data is as follows:</p>

<pre>FONTSET ::= PER-SCRIPT * PER-CHARSET * FALLBACK *
PER-SCRIPT ::= '(' SCRIPT PER-LANGUAGE + ')'
PER-LANGUAGE ::= '(' LANGUAGE FONT-SPEC-ELEMENT + ')'
PER-CHARSET ::= '(' CHARSET FONT-SPEC-ELEMENT + ')'
FALLBACK ::= FONT-SPEC-ELEMENT
FONT-SPEC-ELEMENT ::= '(' FONT-SPEC [ FLT-NAME ] ')'
FONT-SPEC ::=
     '(' [ FOUNDRY FAMILY
           [ WEIGHT [ STYLE [ STRETCH [ ADSTYLE ]]]]]
         REGISTRY
     [ OTF-SPEC ] [ LANG-SPEC ] ')'</pre>
<p>SCRIPT is a symbol of script name (e.g. latin, han) or nil. LANGUAGE is a two-letter symbol of language name code defined by ISO 639 (e.g. ja, zh) or nil.</p>
<p>FONT-SPEC is to specify properties of a font. FOUNDRY to REGISTRY are symbols corresponding to #Mfoundry to #Mregistry property of a font. See <b>m17nFont</b> for the meaning of each property.</p>
<p>OTF-SPEC<b> is a symbol specifyng the required OTF features. The symbol name has the following syntax.</b></p>

<pre>  OTF-SPEC-NAME ::= ':otf=' SCRIPT LANGSYS ? GSUB-FEATURES ? GPOS-FEATURES ?
  SCRIPT ::= SYMBOL
  LANGSYS ::= '/' SYMBOL
  GSUB-FEATURES ::= '=' FEATURE-LIST ?
  GPOS-FEATURES ::= '+' FEATURE-LIST ?
  FEATURE-LIST ::= '~' ? FEATURE ( ',' '~' ? FEATURE ',' ).fi</pre>
<pre>Here, FEATURE<b> is a four-letter Open Type feature.</b></pre>
<pre>LANG-SPEC<b> is a symbol specifying the required language support. The symbol name has the following syntax.</b></pre>
<pre>
  LANG-SPEC-NAME ::= ':lang=' LANG</pre>
<p>Here, LANG<b> is a two or three-letter ISO-639 language code.</b></p>
<p>FLT-NAME<b> is a name of Font Layout Table (</b><b>Font Layout Table</b><b>).</b></p> <h2>EXAMPLE</h2>
<p>This is an example of PER_SCRIPT<b>.</b></p>

<pre>(han
  (ja
    ((jisx0208.1983-0)))
  (zh
    ((gb2312.1980-0)))
  (nil
    ((big5-0))))</pre>
<p>It instructs the font selector to use a font of registry 'jisx0208.1983-0' for a 'han' character (i.e. a character whose #Mscript property is 'han') if the character has #Mlanguage text property 'ja' in an M-text and the character is in the repertories of such fonts. Otherwise, try a font of registry 'gb2312.1980-0' or 'big5-0'. If that 'han' character does not have #Mlanguage text property, try all three fonts.</p>
<p>See the function mdraw_text() for the detail of how a font is selected.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
