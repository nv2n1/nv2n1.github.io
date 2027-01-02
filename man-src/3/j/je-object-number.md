---
title: "JE::Object::Number(3)"
name: "je-object-number"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-object-number/"
description: "JE::Object::Number – JavaScript Number object class"
---

<p>JE::Object::Number – JavaScript Number object class</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE;
  use JE::Object::Number;
  $j = new JE;
  $js_num_obj = new JE::Object::Number $j, 953.7;
  $perl_scalar = $js_num_obj-&gt;value;
  0 + $js_num_obj;  # 953.7</code></pre><h2>DESCRIPTION</h2>
<p>This class implements JavaScript Number objects for JE. The difference between this and JE::Number is that that module implements <i>primitive</i> number values, while this module implements the <i>objects.</i></p> <h2>METHODS</h2>
<p>See JE::Types for descriptions of most of the methods. Only what is specific to JE::Object::Number is explained here.</p>
<dl> 
<dt>value</dt> 
<dd>Returns a Perl scalar containing the number that the object holds.</dd> 
<dt>class</dt> 
<dd>Returns the string 'Number'.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>JE</dt> 
 
<dt>JE::Types</dt> 
 
<dt>JE::Object</dt> 
 
<dt>JE::Number</dt> 

</dl>
