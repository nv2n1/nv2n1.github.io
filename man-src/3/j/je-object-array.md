---
title: "JE::Object::Array(3)"
name: "je-object-array"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-object-array/"
description: "JE::Object – JavaScript Array object class"
---

<p>JE::Object – JavaScript Array object class</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE;
  use JE::Object::Array;
  $j = new JE;
  $js_array = new JE::Object::Array $j, 1, 2, 3;
  $perl_arrayref = $js_array-&gt;value; # returns [1, 2, 3]
  $js_array-&gt;[1]; # same as $js_array-&gt;value-&gt;[1]
  "$js_array"; # returns "1,2,3"</code></pre><h2>DESCRIPTION</h2>
<p>This module implements JavaScript Array objects.</p>
<p>The &quot;@{}&quot; (array ref) operator is overloaded and returns a tied array that you can use to modify the array object itself. The limitations and caveats mentioned in &quot;JE::Object/&quot;USING AN OBJECT AS A HASH&quot;&quot; apply here, too.</p> <h2>METHODS</h2>
<p>See JE::Types for descriptions of most of the methods. Only what is specific to JE::Object::Array is explained here.</p>
<dl> 
<dt>$a = JE::Object::Array-&gt;new($global_obj, \@elements)</dt> 
 
<dt>$a = JE::Object::Array-&gt;new($global_obj, $length)</dt> 
 
<dt>$a = JE::Object::Array-&gt;new($global_obj, @elements)</dt> 
<dd>This creates a new Array object. <p>If the second argument is an unblessed array ref, the elements of that array become the elements of the new array object.</p> <p>If there are two arguments and the second is a JE::Number, a new array is created with that number as the length.</p> <p>Otherwise, all arguments starting from the second one become elements of the new array object.</p> </dd> 
<dt>$a-&gt;value</dt> 
<dd>This returns a reference to an array. This is a copy of the Array object's internal array. If you want an array through which you can modify the object, use @$a.</dd>
</dl> <h2>SEE ALSO</h2>
<p>JE</p>
<p>JE::Types</p>
<p>JE::Object</p>
