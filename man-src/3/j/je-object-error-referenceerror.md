---
title: "JE::Object::Error::ReferenceError(3)"
name: "je-object-error-referenceerror"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-object-error-referenceerror/"
description: "JE::Object::Error::ReferenceError – JavaScript ReferenceError object class"
---

<p>JE::Object::Error::ReferenceError – JavaScript ReferenceError object class</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE::Object::Error::ReferenceError;
  # Somewhere in code called by an eval{}
  die new JE::Object::Error::ReferenceError $global,
          "(Error message here)";
  # Later:
  $@-&gt;prop('message');  # error message
  $@-&gt;prop('name');     # 'ReferenceError'
  "$@";                 # 'ReferenceError: ' plus the error message</code></pre><h2>DESCRIPTION</h2>
<p>This class implements JavaScript ReferenceError objects for JE.</p> <h2>METHODS</h2>
<p>See JE::Types and JE::Object::Error.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>JE</dt> 
 
<dt>JE::Types</dt> 
 
<dt>JE::Object</dt> 
 
<dt>JE::Object::Error</dt> 

</dl>
