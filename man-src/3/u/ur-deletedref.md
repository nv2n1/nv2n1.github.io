---
title: "UR::DeletedRef(3)"
name: "ur-deletedref"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-deletedref/"
description: "UR::DeletedRef – Represents an instance of a no-longer-existent object"
---

<p>UR::DeletedRef – Represents an instance of a no-longer-existent object</p> <h2>SYNOPSIS</h2>
<pre><code>  my $obj = Some::Class-&gt;get(123);
  
  $obj-&gt;delete;
  print ref($obj),"\n";  # prints 'UR::DeletedRef'
  $obj-&gt;some_method();   # generates an exception through Carp::confess
  $obj-&gt;resurrect; 
  print ref($obj),"\n";  # prints 'Some::Class'</code></pre><h2>DESCRIPTION</h2>
<p>Object instances become UR::DeletedRefs when some part of the application calls <b>delete()</b> or <b>unload()</b> on them, meaning that they no longer exist in that Context. The extant object reference is turned into a UR::DeletedRef so that if that same reference is used in any capacity later in the program, it will generate an exception through its AUTOLOAD to prevent using it by mistake.</p>
<p>Note that UR::DeletedRef instances are different than Ghost objects. When a UR-based object is deleted through <b>delete()</b>, a new Ghost object reference is created from the data in the old object, and the old object reference is re-blessed as a UR::DeletedRef. Any variables still referencing the original object now hold a reference to this UR::DeletedRef. The Ghost object can be retrieved by issuing a <b>get()</b> against the Ghost class.</p>
<p>Objects unloaded from the Context using <b>unload()</b>, or indirectly by rolling-back a transaction which triggers unload of objects loaded during the transaction, are also turned into UR::DeletedRefs.</p>
<p>You aren't likely to encounter UR::DeletedRefs in normal use. What usually happens is that an object will be deleted with <b>delete()</b> (or <b>unload()</b>), the lexical variable pointing to the DeletedRef will soon go out of scope and the DeletedRef will then be garbage-colelcted.</p> <h2>SEE ALSO</h2>
<p>UR::Object, UR::Object::Ghost, UR::Context</p>
