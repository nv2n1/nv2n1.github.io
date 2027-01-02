---
title: "JE::Object::Error(3)"
name: "je-object-error"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-object-error/"
description: "JE::Object::Error – JavaScript Error object class"
---

<p>JE::Object::Error – JavaScript Error object class</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE::Object::Error;
  # Somewhere in code called by an eval{}
  die new JE::Object::Error $global, "(Error message here)";
  # Later:
  $@-&gt;prop('message');  # error message
  $@-&gt;prop('name');     # 'Error'
  "$@";                 # 'Error: ' plus the error message</code></pre><h2>DESCRIPTION</h2>
<p>This class implements JavaScript Error objects for JE. This is the base class for all JavaScript's native error objects. (See &quot;SEE ALSO&quot;, below.)</p> <h2>METHODS</h2>
<p>See JE::Types for descriptions of most of the methods. Only what is specific to JE::Object::Error is explained here.</p>
<p>The &quot;value&quot; method returns the string 'Error: ' followed by the error message. 'Error' will be replaced with the class name (the result of calling &quot;-&gt;class&quot;) for subclasses.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>JE</dt> 
 
<dt>JE::Object</dt> 
 
<dt>JE::Object::Error::RangeError</dt> 
 
<dt>JE::Object::Error::SyntaxError</dt> 
 
<dt>JE::Object::Error::TypeError</dt> 
 
<dt>JE::Object::Error::URIError</dt> 
 
<dt>JE::Object::Error::ReferenceError</dt> 

</dl>
