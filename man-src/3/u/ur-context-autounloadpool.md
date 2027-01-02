---
title: "UR::Context::AutoUnloadPool(3)"
name: "ur-context-autounloadpool"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-context-autounloadpool/"
description: "UR::Context::AutoUnloadPool – Automatically unload objects when scope ends"
---

<p>UR::Context::AutoUnloadPool – Automatically unload objects when scope ends</p> <h2>SYNOPSIS</h2>
<pre><code>  my $not_unloaded = Some::Class-&gt;get(...);
  do {
    my $guard = UR::Context::AutoUnloadPool-&gt;create();
    my $object = Some::Class-&gt;get(...);  # load an object from the database
    ...                                  # load more things
  };  # $guard goes out of scope - unloads objects</code></pre><h2>DESCRIPTION</h2>
<p>UR Objects retrieved from the database normally live in the object cache for the life of the program. When a UR::Context::AutoUnloadPool is instantiated, it tracks every object loaded during its life. The Pool's destructor calls <b>unload()</b> on those objects.</p>
<p>Changed objects and objects loaded before before the Pool is created will not get unloaded.</p> <h2>METHODS</h2>
<dl> 
<dt>create</dt> 
<dd> <pre>  my $guard = UR::Context::AutoUnloadPool-&gt;create();
    </pre> <p>Creates a Pool object. All UR Objects loaded from the database during this object's lifetime will get unloaded when the Pool goes out of scope.</p> </dd> 
<dt>delete</dt> 
<dd> <pre>  $guard-&gt;delete();
    </pre> <p>Invalidates the Pool object. No objects are unloaded. When the Pool later goes out of scope, no objects will be unloaded.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>UR::Object, UR::Context</p>
