---
title: "LaTeXML::Core::Mouth(3)"
name: "latexml-core-mouth"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-mouth/"
description: "\"LaTeXML::Core::Mouth\" – tokenize the input."
---

<p>&quot;LaTeXML::Core::Mouth&quot; – tokenize the input.</p> <h2>DESCRIPTION</h2>
<p>A &quot;LaTeXML::Core::Mouth&quot; (and subclasses) is responsible for <i>tokenizing</i>, ie. converting plain text and strings into LaTeXML::Core::Tokens according to the current category codes (catcodes) stored in the &quot;LaTeXML::Core::State&quot;.</p>
<p>It extends LaTeXML::Common::Object.</p> <h3>Creating Mouths</h3>
<dl> 
<dt>&quot;$mouth = LaTeXML::Core::Mouth-&gt;create($source, %options);&quot;</dt> 
<dd>Creates a new Mouth of the appropriate class for reading from $source.</dd> 
<dt>&quot;$mouth = LaTeXML::Core::Mouth-&gt;new($string, %options);&quot;</dt> 
<dd>Creates a new Mouth reading from $string.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;$token = $mouth-&gt;readToken;&quot;</dt> 
<dd>Returns the next LaTeXML::Core::Token from the source.</dd> 
<dt>&quot;$boole = $mouth-&gt;hasMoreInput;&quot;</dt> 
<dd>Returns whether there is more data to read.</dd> 
<dt>&quot;$string = $mouth-&gt;getLocator;&quot;</dt> 
<dd>Return a description of current position in the source, for reporting errors.</dd> 
<dt>&quot;$tokens = $mouth-&gt;readTokens;&quot;</dt> 
<dd>Reads all remaining tokens in the mouth, removing any trailing space catcode tokens</dd> 
<dt>&quot;$lines = $mouth-&gt;readRawLine;&quot;</dt> 
<dd>Reads a raw (untokenized) line from $mouth, or undef if none is found.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
