---
title: "JE::Object::String(3)"
name: "je-object-string"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-object-string/"
description: "JE::Object::String – JavaScript String object class"
---

<p>JE::Object::String – JavaScript String object class</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE;
  use JE::Object::String;
  $j = new JE;
  $js_str_obj = new JE::Object::String $j, "etetfyoyfoht";
  $perl_str = $js_str_obj-&gt;value;</code></pre><h2>DESCRIPTION</h2>
<p>This class implements JavaScript String objects for JE. The difference between this and JE::String is that that module implements <i>primitive</i> string value, while this module implements the <i>objects.</i></p> <h2>METHODS</h2>
<p>See JE::Types for descriptions of most of the methods. Only what is specific to JE::Object::String is explained here.</p>
<dl> 
<dt>value</dt> 
<dd>Returns a Perl scalar.</dd> 
<dt>value16</dt> 
<dd>Returns a Perl scalar containing a UTF-16 string (i.e., with surrogate pairs if the string has chars outside the BMP). This is here more for internal usage than anything else.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>JE</dt> 
 
<dt>JE::Types</dt> 
 
<dt>JE::String</dt> 
 
<dt>JE::Object</dt> 

</dl>
