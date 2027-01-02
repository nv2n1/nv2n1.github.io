---
title: "LaTeXML::Core::Token(3)"
name: "latexml-core-token"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-token/"
description: "\"LaTeXML::Core::Token\" – representation of a Token: a pair of character and category code (catcode); It extends LaTeXML::Common::Object."
---

<p>&quot;LaTeXML::Core::Token&quot; – representation of a Token: a pair of character and category code (catcode); It extends LaTeXML::Common::Object.</p> <h3>Exported functions</h3>
<dl> 
<dt>&quot;$catcode = CC_ESCAPE;&quot;</dt> 
<dd>Constants for the category codes:  <pre>  CC_BEGIN, CC_END, CC_MATH, CC_ALIGN, CC_EOL,
  CC_PARAM, CC_SUPER, CC_SUB, CC_IGNORE,
  CC_SPACE, CC_LETTER, CC_OTHER, CC_ACTIVE,
  CC_COMMENT, CC_INVALID, CC_CS.
    </pre> <p>[The last 2 are (apparent) extensions, with catcodes 16 and 17, respectively].</p> </dd> 
<dt>&quot;$token = Token($string,$cc);&quot;</dt> 
<dd>Creates a LaTeXML::Core::Token with the given content and catcode. The following shorthand versions are also exported for convenience:  <pre>  T_BEGIN, T_END, T_MATH, T_ALIGN, T_PARAM,
  T_SUB, T_SUPER, T_SPACE, T_LETTER($letter),
  T_OTHER($char), T_ACTIVE($char),
  T_COMMENT($comment), T_CS($cs)
    </pre> </dd> 
<dt>&quot;@tokens = Explode($string);&quot;</dt> 
<dd>Returns a list of the tokens corresponding to the characters in $string. All tokens have catcode CC_OTHER, except for spaces which have catcode CC_SPACE.</dd> 
<dt>&quot;@tokens = ExplodeText($string);&quot;</dt> 
<dd>Returns a list of the tokens corresponding to the characters in $string. All (roman) letters have catcode CC_LETTER, all others have catcode CC_OTHER, except for spaces which have catcode CC_SPACE.</dd> 
<dt>&quot;UnTeX($object, $suppress_linebreaks);&quot;</dt> 
<dd>Converts $object to a string containing TeX that created it (or could have). Note that this is not necessarily the original TeX code; expansions or other substitutions may have taken place. <p>Line-breaking of the generated TeX can be explicitly requested or disabled by passing 0 or 1 as the second $suppress_linebreaks argument. The default behavior of line-breaking is controlled by the global State value &quot;SUPPRESS_UNTEX_LINEBREAKS&quot;.</p> </dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;@tokens = $object-&gt;unlist;&quot;</dt> 
<dd>Return a list of the tokens making up this $object.</dd> 
<dt>&quot;$string = $object-&gt;toString;&quot;</dt> 
<dd>Return a string representing $object.</dd> 
<dt>&quot;$string = $token-&gt;getCSName;&quot;</dt> 
<dd>Return the string or character part of the $token; for the special category codes, returns the standard string (eg. &quot;T_BEGIN-&gt;getCSName&quot; returns &quot;{&quot;).</dd> 
<dt>&quot;$string = $token-&gt;getString;&quot;</dt> 
<dd>Return the string or character part of the $token.</dd> 
<dt>&quot;$code = $token-&gt;getCharcode;&quot;</dt> 
<dd>Return the character code of the character part of the $token, or 256 if it is a control sequence.</dd> 
<dt>&quot;$code = $token-&gt;getCatcode;&quot;</dt> 
<dd>Return the catcode of the $token.</dd>
</dl> <h2>AUTHOR</h2>
<p>pBruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
