---
title: "LaTeXML::Core::Gullet(3)"
name: "latexml-core-gullet"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-gullet/"
description: "\"LaTeXML::Core::Gullet\" – expands expandable tokens and parses common token sequences."
---

<p>&quot;LaTeXML::Core::Gullet&quot; – expands expandable tokens and parses common token sequences.</p> <h2>DESCRIPTION</h2>
<p>A &quot;LaTeXML::Core::Gullet&quot; reads tokens (LaTeXML::Core::Token) from a LaTeXML::Core::Mouth. It is responsible for expanding macros and expandable control sequences, if the current definition associated with the token in the LaTeXML::Core::State is an LaTeXML::Core::Definition::Expandable definition. The &quot;LaTeXML::Core::Gullet&quot; also provides a variety of methods for reading various types of input such as arguments, optional arguments, as well as for parsing LaTeXML::Common::Number, LaTeXML::Common::Dimension, etc, according to TeX's rules.</p>
<p>It extends LaTeXML::Common::Object.</p> <h3>Managing Input</h3>
<dl> 
<dt>&quot;$gullet-&gt;openMouth($mouth, $noautoclose);&quot;</dt> 
<dd>Is this public? Prepares to read tokens from $mouth. If $noautoclose is true, the Mouth will not be automatically closed when it is exhausted.</dd> 
<dt>&quot;$gullet-&gt;closeMouth;&quot;</dt> 
<dd>Is this public? Finishes reading from the current mouth, and reverts to the one in effect before the last openMouth.</dd> 
<dt>&quot;$gullet-&gt;flush;&quot;</dt> 
<dd>Is this public? Clears all inputs.</dd> 
<dt>&quot;$gullet-&gt;getLocator;&quot;</dt> 
<dd>Returns an object describing the current location in the input stream.</dd>
</dl> <h3>Low-level methods</h3>
<dl> 
<dt>&quot;$tokens = $gullet-&gt;expandTokens($tokens);&quot;</dt> 
<dd>Return the LaTeXML::Core::Tokens resulting from expanding all the tokens in $tokens. This is actually only used in a few circumstances where the arguments to an expandable need explicit expansion; usually expansion happens at the right time.</dd> 
<dt>&quot;$token = $gullet-&gt;readToken;&quot;</dt> 
<dd>Return the next token from the input source, or undef if there is no more input.</dd> 
<dt>&quot;$token = $gullet-&gt;readXToken($toplevel,$commentsok);&quot;</dt> 
<dd>Return the next unexpandable token from the input source, or undef if there is no more input. If the next token is expandable, it is expanded, and its expansion is reinserted into the input. If $commentsok, a comment read or pending will be returned.</dd> 
<dt>&quot;$gullet-&gt;unread(@tokens);&quot;</dt> 
<dd>Push the @tokens back into the input stream to be re-read.</dd>
</dl> <h3>Mid-level methods</h3>
<dl> 
<dt>&quot;$token = $gullet-&gt;readNonSpace;&quot;</dt> 
<dd>Read and return the next non-space token from the input after discarding any spaces.</dd> 
<dt>&quot;$gullet-&gt;skipSpaces;&quot;</dt> 
<dd>Skip the next spaces from the input.</dd> 
<dt>&quot;$gullet-&gt;skip1Space($expanded);&quot;</dt> 
<dd>Skip the next token from the input if it is a space. If C($expanded&gt; is true, expands ( like &quot; &lt;one optional space&quot; &gt; ).</dd> 
<dt>&quot;$tokens = $gullet-&gt;readBalanced;&quot;</dt> 
<dd>Read a sequence of tokens from the input until the balancing '}' (assuming the '{' has already been read). Returns a LaTeXML::Core::Tokens, except in an array context, returns the collected tokens and the closing token.</dd> 
<dt>&quot;$boole = $gullet-&gt;ifNext($token);&quot;</dt> 
<dd>Returns true if the next token in the input matches $token; the possibly matching token remains in the input.</dd> 
<dt>&quot;$tokens = $gullet-&gt;readMatch(@choices);&quot;</dt> 
<dd>Read and return whichever of @choices matches the input, or undef if none do. Each of the choices is an LaTeXML::Core::Tokens.</dd> 
<dt>&quot;$keyword = $gullet-&gt;readKeyword(@keywords);&quot;</dt> 
<dd>Read and return whichever of @keywords (each a string) matches the input, or undef if none do. This is similar to readMatch, but case and catcodes are ignored. Also, leading spaces are skipped.</dd> 
<dt>&quot;$tokens = $gullet-&gt;readUntil(@delims);&quot;</dt> 
<dd>Read and return a (balanced) sequence of LaTeXML::Core::Tokens until matching one of the tokens in @delims. In a list context, it also returns which of the delimiters ended the sequence.</dd>
</dl> <h3>High-level methods</h3>
<dl> 
<dt>&quot;$tokens = $gullet-&gt;readArg;&quot;</dt> 
<dd>Read and return a TeX argument; the next Token or Tokens (if surrounded by braces).</dd> 
<dt>&quot;$tokens = $gullet-&gt;readOptional($default);&quot;</dt> 
<dd>Read and return a LaTeX optional argument; returns $default if there is no '[', otherwise the contents of the [].</dd> 
<dt>&quot;$thing = $gullet-&gt;readValue($type);&quot;</dt> 
<dd>Reads an argument of a given type: one of 'Number', 'Dimension', 'Glue', 'MuGlue' or 'any'.</dd> 
<dt>&quot;$value = $gullet-&gt;readRegisterValue($type);&quot;</dt> 
<dd>Read a control sequence token (and possibly it's arguments) that names a register, and return the value. Returns undef if the next token isn't such a register.</dd> 
<dt>&quot;$number = $gullet-&gt;readNumber;&quot;</dt> 
<dd>Read a LaTeXML::Common::Number according to TeX's rules of the various things that can be used as a numerical value.</dd> 
<dt>&quot;$dimension = $gullet-&gt;readDimension;&quot;</dt> 
<dd>Read a LaTeXML::Common::Dimension according to TeX's rules of the various things that can be used as a dimension value.</dd> 
<dt>&quot;$mudimension = $gullet-&gt;readMuDimension;&quot;</dt> 
<dd>Read a LaTeXML::Core::MuDimension according to TeX's rules of the various things that can be used as a mudimension value.</dd> 
<dt>&quot;$glue = $gullet-&gt;readGlue;&quot;</dt> 
<dd>Read a LaTeXML::Common::Glue according to TeX's rules of the various things that can be used as a glue value.</dd> 
<dt>&quot;$muglue = $gullet-&gt;readMuGlue;&quot;</dt> 
<dd>Read a LaTeXML::Core::MuGlue according to TeX's rules of the various things that can be used as a muglue value.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
