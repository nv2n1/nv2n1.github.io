---
title: "JE::Object::Boolean(3)"
name: "je-object-boolean"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-object-boolean/"
description: "JE::Object::Boolean – JavaScript Boolean object class"
---

<p>JE::Object::Boolean – JavaScript Boolean object class</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE;
  $j = new JE;
  $js_bool_obj = new JE::Object::Boolean $j, 1;
  $perl_bool = $js_bool_obj-&gt;value;
  "$js_bool_obj";  # true</code></pre><h2>DESCRIPTION</h2>
<p>This class implements JavaScript Boolean objects for JE. The difference between this and JE::Boolean is that that module implements <i>primitive</i> boolean values, while this module implements the <i>objects.</i></p> <h2>METHODS</h2>
<p>See JE::Types for descriptions of most of the methods. Only what is specific to JE::Object::Boolean is explained here.</p>
<dl> 
<dt>value</dt> 
<dd>Returns a Perl scalar, either 1 or the empty string (well, actually !1).</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>JE</dt> 
 
<dt>JE::Types</dt> 
 
<dt>JE::Object</dt> 
 
<dt>JE::Boolean</dt> 

</dl>
