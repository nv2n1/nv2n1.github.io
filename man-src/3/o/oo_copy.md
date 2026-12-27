---
title: "oo_copy(3)"
name: "oo_copy"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oo_copy/"
description: "oo::copy – create copies of objects and classes"
---

<p>oo::copy – create copies of objects and classes</p> <h2>SYNOPSIS</h2>
<pre><code>package require TclOO
oo::copy sourceObject ?targetObject? ?targetNamespace?
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>oo::copy</b> command creates a copy of an object or class. It takes the name of the object or class to be copied, <i>sourceObject</i>, and optionally the name of the object or class to create, <i>targetObject</i>, which will be resolved relative to the current namespace if not an absolute qualified name and <i>targetNamespace</i> which is the name of the namespace that will hold the internal state of the object (<b>my</b> command, etc.); it <i>must not</i> refer to an existing namespace. If either <i>targetObject</i> or <i>targetNamespace</i> is omitted or is given as the empty string, a new name is chosen. Names, unless specified, are chosen with the same algorithm used by the <b>new</b> method of <b>oo::class</b>. The copied object will be of the same class as the source object, and will have all its per-object methods copied. If it is a class, it will also have all the class methods in the class copied, but it will not have any of its instances copied.</p>
<p>After the <i>targetObject</i> has been created and all definitions of its configuration (e.g., methods, filters, mixins) copied, the <b>&lt;cloned&gt;</b> method of <i>targetObject</i> will be invoked, to allow for customization of the created object such as installing related variable traces. The only argument given will be <i>sourceObject</i>. The default implementation of this method (in <b>oo::object</b>) just copies the procedures and variables in the namespace of <i>sourceObject</i> to the namespace of <i>targetObject</i>. If this method call does not return a result that is successful (i.e., an error or other kind of exception) then the <i>targetObject</i> will be deleted and an error returned.</p>
<p>The result of the <b>oo::copy</b> command will be the fully-qualified name of the new object or class.</p> <h2>EXAMPLES</h2>
<p>This example creates an object, copies it, modifies the source object, and then demonstrates that the copied object is indeed a copy.</p>
 <pre>oo::object create src
oo::objdefine src method msg {} {puts foo}
<b>oo::copy</b> src dst
oo::objdefine src method msg {} {puts bar}
src msg              <i>→ prints &quot;bar&quot;</i>
dst msg              <i>→ prints &quot;foo&quot;</i></pre> <h2>SEE ALSO</h2>
<p>oo::class(3tcl), oo::define(3tcl), oo::object(3tcl)</p> <h2>KEYWORDS</h2>
<p>clone, copy, duplication, object</p>
