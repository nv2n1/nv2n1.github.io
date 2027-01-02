---
title: "LaTeXML::Core::Array(3)"
name: "latexml-core-array"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-array/"
description: "\"LaTeXML::Core::Array\" – support for Arrays of objects"
---

<p>&quot;LaTeXML::Core::Array&quot; – support for Arrays of objects</p> <h2>DESCRIPTION</h2>
<p>Provides a representation of arrays of digested objects. It extends LaTeXML::Common::Object.</p> <h3>Methods</h3>
<dl> 
<dt>&quot;LaTeXML::Core::Array-&gt;new(%options);&quot;</dt> 
<dd>Creates an Array object Options are <br/> values List of values; typically Tokens, initially. <br/> type The type of objects (as a ParameterType) <p>The following are Tokens lists that are used for reverting to raw TeX, each can be undef <br/> open the opening delimiter eg &quot;{&quot; <br/> close the closing delimiter eg &quot;}&quot; <br/> separator the separator between items, eg &quot;,&quot; <br/> itemopen the opening delimiter for each item <br/> itemclose the closing delimiter for each item</p> </dd>
</dl> <h3>Accessors</h3>
<dl> 
<dt>&quot;$value = $array-&gt;getValue($n)&quot;</dt> 
<dd>Return the $n-th item in the list.</dd> 
<dt>&quot;$array-&gt;setValue($n,$value)&quot;</dt> 
<dd>Sets the $n-th value to $value.</dd> 
<dt>&quot;@values = $keyval-&gt;getValues();&quot;</dt> 
<dd>Return the list of values.</dd> 
<dt>&quot;$keyval-&gt;beDigested;&quot;</dt> 
<dd>Return a new &quot;LaTeXML::Core::Array&quot; object with all values digested as appropriate.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
