---
title: "JE::Object::Math(3)"
name: "je-object-math"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-object-math/"
description: "JE::Object::Math – JavaScript Math object"
---

<p>JE::Object::Math – JavaScript Math object</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE;
  use JE::Object::Math;
  $j = new JE;
  $math_obj = new JE::Object::Math $j;</code></pre><h2>DESCRIPTION</h2>
<p>This class implements the JavaScript Math object.</p> <h2>METHODS</h2>
<p>See JE::Types for descriptions of most of the methods. Only what is specific to JE::Object::Math is explained here.</p>
<dl> 
<dt>JE::Object::Math-&gt;new($global_obj)</dt> 
<dd>Creates a new Math object.</dd> 
<dt>value</dt> 
<dd>Not particularly useful. Returns a hash ref that is completely empty, unless you've added your own properties to the object. This may change in a future release.</dd> 
<dt>class</dt> 
<dd>Returns the string 'Math'</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>JE</dt> 
 
<dt>JE::Types</dt> 
 
<dt>JE::Object</dt> 
 
<dt>JE::Number</dt> 

</dl>
