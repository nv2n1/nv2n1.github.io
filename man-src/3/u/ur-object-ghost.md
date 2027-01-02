---
title: "UR::Object::Ghost(3)"
name: "ur-object-ghost"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object-ghost/"
description: "UR::Object::Ghost – Abstract class for representing deleted objects not yet committed"
---

<p>UR::Object::Ghost – Abstract class for representing deleted objects not yet committed</p> <h2>SYNOPSIS</h2>
<pre><code>  my $obj = Some::Class-&gt;get(1234);
  $obj-&gt;some_method();
  $obj-&gt;delete();   # $obj is now a UR::DeletedRef
  $ghost = Some::Class::Ghost-&gt;get(1234);
  $ghost-&gt;some_method;  # Works</code></pre><h2>DESCRIPTION</h2>
<p>Ghost objects are a bookkeeping entity for tracking objects which have been loaded from an external data source, deleted within the application, and not yet committed. This implies that they still exist in the external data source. When the Context is committed, the existence of Ghost objects triggers commands to the external data sources to also delete the object(s). When objects are brought into the Context by querying a data source, they are compared against any ghosts that may already exist, and matching objects are not re-loaded or returned to the user from a call to <b>get()</b>. If the user wants to get Ghost objects, they must call <b>get()</b> explicitly on the Ghost class.</p>
<p>Each class in the system also has an associated Ghost class, the name of which is formed by tacking '::Ghost' to the name of the regular class. Ghost classes do not have ghosts themselves.</p>
<p>Instances of Ghosts are not instantiated with <b>create()</b> directly, they are created as a concequence of deleting a regular object instance. A Ghost can be turned back into a &quot;live&quot; object by re-creating it, or rolling back the transaction it was deleted in.</p> <h2>DEPRECATED</h2>
<p>Applications will not, and should not, normally interact with Ghosts. The whole Ghost system is scheduled for elimination as we refactor the Context and software transaction framework.</p> <h2>SEE ALSO</h2>
<p>UR::Object, UR::Object::Type</p>
