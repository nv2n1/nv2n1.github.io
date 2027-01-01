---

title: "find(3)"
name: "find"
section: "3"
letter: "f"
url: "/docs/linux/man/3-find/"
description: "find – search for classes and objects"
---

<p>find – search for classes and objects</p> <h2>SYNOPSIS</h2>
<p>itcl::find option ?arg arg ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>find</b> command is used to find classes and objects that are available in the current interpreter. Classes and objects are reported first in the active namespace, then in all other namespaces in the interpreter.</p>
<p>The <i>option</i> argument determines what action is carried out by the command. The legal <i>options</i> (which may be abbreviated) are:</p>
<dl> 
<dt><b>find classes ?</b><i>pattern</i>?</dt> 
<dd>Returns a list of [incr Tcl] classes. Classes in the current namespace are listed first, followed by classes in all other namespaces in the interpreter. If the optional <i>pattern</i> is specified, then the reported names are compared using the rules of the &quot;<b>string match</b>&quot; command, and only matching names are reported. <p>If a class resides in the current namespace context, this command reports its simple name--without any qualifiers. However, if the <i>pattern</i> contains <b>::</b> qualifiers, or if the class resides in another context, this command reports its fully-qualified name. Therefore, you can use the following command to obtain a list where all names are fully-qualified:</p> </dd>
</dl> <pre>itcl::find classes ::*</pre> <dl> 
<dt><b>find objects ?</b><i>pattern</i>? ?<b>-class </b><i>className</i>? ?<b>-isa </b><i>className</i>?</dt> 
<dd>Returns a list of [incr Tcl] objects. Objects in the current namespace are listed first, followed by objects in all other namespaces in the interpreter. If the optional <i>pattern</i> is specified, then the reported names are compared using the rules of the &quot;<b>string match</b>&quot; command, and only matching names are reported. If the optional &quot;<b>-class</b>&quot; parameter is specified, this list is restricted to objects whose most-specific class is <i>className</i>. If the optional &quot;<b>-isa</b>&quot; parameter is specified, this list is further restricted to objects having the given <i>className</i> anywhere in their heritage. <p>If an object resides in the current namespace context, this command reports its simple name--without any qualifiers. However, if the <i>pattern</i> contains <b>::</b> qualifiers, or if the object resides in another context, this command reports its fully-qualified name. Therefore, you can use the following command to obtain a list where all names are fully-qualified:</p> </dd>
</dl> <pre>itcl::find objects ::*</pre>  <h2>KEYWORDS</h2>
<p>class, object, search, import</p>
