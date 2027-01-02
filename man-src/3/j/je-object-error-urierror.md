---
title: "JE::Object::Error::URIError(3)"
name: "je-object-error-urierror"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-object-error-urierror/"
description: "JE::Object::Error::URIError – JavaScript URIError object class"
---

<p>JE::Object::Error::URIError – JavaScript URIError object class</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE::Object::Error::URIError;
  # Somewhere in code called by an eval{}
  die new JE::Object::Error::URIError $global, "(Error message here)";
  # Later:
  $@-&gt;prop('message');  # error message
  $@-&gt;prop('name');     # 'URIError'
  "$@";                 # 'URIError: ' plus the error message</code></pre><h2>DESCRIPTION</h2>
<p>This class implements JavaScript URIError objects for JE.</p> <h2>METHODS</h2>
<p>See JE::Types and JE::Object::Error.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>JE</dt> 
 
<dt>JE::Types</dt> 
 
<dt>JE::Object</dt> 
 
<dt>JE::Object::Error</dt> 

</dl>
