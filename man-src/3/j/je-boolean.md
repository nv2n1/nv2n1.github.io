---
title: "JE::Boolean(3)"
name: "je-boolean"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-boolean/"
description: "JE::Boolean – JavaScript boolean value"
---

<p>JE::Boolean – JavaScript boolean value</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE;
  use JE::Boolean;
  $j = JE-&gt;new;
  $js_true  = new JE::Boolean $j, 1;
  $js_false = new JE::Boolean $j, 0;
  $js_true -&gt;value; # returns 1
  $js_false-&gt;value; # returns ""
  "$js_true"; # returns "true"
 
  $js_true-&gt;to_object; # returns a new JE::Object::Boolean</code></pre><h2>DESCRIPTION</h2>
<p>This class implements JavaScript boolean values for JE. The difference between this and JE::Object::Boolean is that that module implements boolean <i>objects,</i> while this module implements the <i>primitive</i> values.</p>
<p>The stringification and boolean operators are overloaded.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>JE</dt> 
 
<dt>JE::Types</dt> 
 
<dt>JE::Object::Boolean</dt> 

</dl>
