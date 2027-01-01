---
title: "delete(3)"
name: "delete"
section: "3"
letter: "d"
url: "/docs/linux/man/3-delete/"
description: "delete – delete things in the interpreter"
---

<p>delete – delete things in the interpreter</p> <h2>SYNOPSIS</h2>
<p>itcl::delete option ?arg arg ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>delete</b> command is used to delete things in the interpreter. It is implemented as an ensemble, so extensions can add their own options and extend the behavior of this command. By default, the <b>delete</b> command handles the destruction of namespaces.</p>
<p>The <i>option</i> argument determines what action is carried out by the command. The legal <i>options</i> (which may be abbreviated) are:</p>
<dl> 
<dt><b>delete class </b><i>name</i> ?<i>name...</i>?</dt> 
<dd>Deletes one or more <b>[incr Tcl]</b> classes called <i>name</i>. This deletes all objects in the class, and all derived classes as well. <p>If an error is encountered while destructing an object, it will prevent the destruction of the class and any remaining objects. To destroy the entire class without regard for errors, use the &quot;<b>delete namespace</b>&quot; command.</p> </dd> 
<dt><b>delete object </b><i>name</i> ?<i>name...</i>?</dt> 
<dd>Deletes one or more <b>[incr Tcl]</b> objects called <i>name</i>. An object is deleted by invoking all destructors in its class hierarchy, in order from most- to least-specific. If all destructors are successful, data associated with the object is deleted and the <i>name</i> is removed as a command from the interpreter. <p>If the access command for an object resides in another namespace, then its qualified name can be used:</p> </dd>
</dl> <pre>itcl::delete object foo::bar::x</pre><p>If an error is encountered while destructing an object, the <b>delete</b> command is aborted and the object remains alive. To destroy an object without regard for errors, use the &quot;<b>rename</b>&quot; command to destroy the object access command.</p><dl> 
<dt><b>delete namespace </b><i>name</i> ?<i>name...</i>?</dt> 
<dd>Deletes one or more namespaces called <i>name</i>. This deletes all commands and variables in the namespace, and deletes all child namespaces as well. When a namespace is deleted, it is automatically removed from the import lists of all other namespaces.  </dd>
</dl> <h2>KEYWORDS</h2>
<p>namespace, proc, variable, ensemble</p>
