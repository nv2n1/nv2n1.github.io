---
title: "JE::Number(3)"
name: "je-number"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-number/"
description: "JE::Number – JavaScript number value"
---

<p>JE::Number – JavaScript number value</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE;
  use JE::Number;
  $j = JE-&gt;new;
  $js_num = new JE::Number $j, 17;
  $perl_num = $js_num-&gt;value;
  $js_num-&gt;to_object; # returns a new JE::Object::Number</code></pre><h2>DESCRIPTION</h2>
<p>This class implements JavaScript number values for JE. The difference between this and JE::Object::Number is that that module implements number <i>objects,</i> while this module implements the <i>primitive</i> values.</p>
<p>Right now, this module simply uses Perl numbers underneath for storing the JavaScript numbers. It seems that whether Perl numbers are in accord with the IEEE 754 standard that ECMAScript uses is system-dependent. If anyone requires IEEE 754 compliancy, a patch would be welcome. :-)</p>
<p>The &quot;new&quot; method accepts a global (JE) object and a number as its two arguments. If the latter is an object with a &quot;to_number&quot; method whose return value isa JE::Number, that object's internal value will be used. Otherwise the arg itself is used. (The precise details of the behaviour of &quot;new&quot; when the second arg is a object are subject to change.) It is numified Perl-style, so 'nancy' becomes NaN and 'information' becomes Infinity.</p>
<p>The &quot;value&quot; method produces a Perl scalar. The &quot;0+&quot; numeric operator is overloaded and produces the same.</p>
<p>Stringification and boolification are overloaded and produce the same results as in JavaScript</p>
<p>The &quot;typeof&quot; and &quot;class&quot; methods produce the strings 'number' and 'Number', respectively.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>JE</dt> 
 
<dt>JE::Types</dt> 
 
<dt>JE::Object::Number</dt> 

</dl>
