---
title: "LaTeXML::Common::Number(3)"
name: "latexml-common-number"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-common-number/"
description: "\"LaTeXML::Common::Number\" – representation of numbers; extends LaTeXML::Common::Object."
---

<p>&quot;LaTeXML::Common::Number&quot; – representation of numbers; extends LaTeXML::Common::Object.</p> <h3>Exported functions</h3>
<dl> 
<dt>&quot;$number = Number($num);&quot;</dt> 
<dd>Creates a Number object representing $num.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;@tokens = $object-&gt;unlist;&quot;</dt> 
<dd>Return a list of the tokens making up this $object.</dd> 
<dt>&quot;$string = $object-&gt;toString;&quot;</dt> 
<dd>Return a string representing $object.</dd> 
<dt>&quot;$string = $object-&gt;ptValue;&quot;</dt> 
<dd>Return a value representing $object without the measurement unit (pt) with limited decimal places.</dd> 
<dt>&quot;$string = $object-&gt;pxValue;&quot;</dt> 
<dd>Return an integer value representing $object in pixels. Uses the state variable &quot;DPI&quot; (dots per inch).</dd> 
<dt>&quot;$n = $object-&gt;valueOf;&quot;</dt> 
<dd>Return the value in scaled points (ignoring shrink and stretch, if any).</dd> 
<dt>&quot;$n = $object-&gt;smaller($other);&quot;</dt> 
<dd>Return $object or $other, whichever is smaller</dd> 
<dt>&quot;$n = $object-&gt;larger($other);&quot;</dt> 
<dd>Return $object or $other, whichever is larger</dd> 
<dt>&quot;$n = $object-&gt;absolute;&quot;</dt> 
<dd>Return an object representing the absolute value of the $object.</dd> 
<dt>&quot;$n = $object-&gt;sign;&quot;</dt> 
<dd>Return an integer: -1 for negatives, 0 for 0 and 1 for positives</dd> 
<dt>&quot;$n = $object-&gt;negate;&quot;</dt> 
<dd>Return an object representing the negative of the $object.</dd> 
<dt>&quot;$n = $object-&gt;add($other);&quot;</dt> 
<dd>Return an object representing the sum of $object and $other</dd> 
<dt>&quot;$n = $object-&gt;subtract($other);&quot;</dt> 
<dd>Return an object representing the difference between $object and $other</dd> 
<dt>&quot;$n = $object-&gt;multiply($n);&quot;</dt> 
<dd>Return an object representing the product of $object and $n (a regular number).</dd> 
<dt>&quot;$n = $object-&gt;divide($n);&quot;</dt> 
<dd>Return an object representing the (truncating) division of $object by $n (a regular number).</dd> 
<dt>&quot;$n = $object-&gt;divideround($n);&quot;</dt> 
<dd>Return an object representing the (rounding) division of $object by $n (a regular number).</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
