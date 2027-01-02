---
title: "iwidgets_scopedobject(3)"
name: "iwidgets_scopedobject"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_scopedobject/"
description: "scopedobject – Create and manipulate a scoped [incr Tcl] class object."
---

<p>scopedobject – Create and manipulate a scoped [incr Tcl] class object.</p> <h2>SYNOPSIS</h2>
<pre><code>scopedobject objName ?options?</code></pre><h2>INHERITANCE</h2>
<p>None</p> <h2>STANDARD OPTIONS</h2>
<pre>Name:	<b>enterscopecommand:</b>
Command-Line Switch:	<b>-enterscopecommand</b></pre>
<dl> 
 
<dd>Specifies a Tcl command to invoke when an object enters scope (i.e. when it is created..). The default is {}.</dd>
</dl>

<pre>Name:	<b>enterscopecommand:</b>
Command-Line Switch:	<b>-enterscopecommand</b></pre>
<dl> 
 
<dd>Specifies a Tcl command to invoke when an object exits scope (i.e. when it is deleted..). The default is {}.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>scopedobject</b> command creates a base class for defining Itcl classes which posses scoped behavior like Tcl variables. The objects are only accessible within the procedure in which they are instantiated and are deleted when the procedure returns. This class was designed to be a general purpose base class for supporting scoped incr Tcl classes. The options include the execute a Tcl script command when an object enters and exits its scope.</p> <h2>METHODS</h2>
<p>The <b>scopedobject</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the object. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for scopedobject objects:</p> <h2>OBJECT-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>scopedobject</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the object. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i>. If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given objects option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>scopedobject</b> command.  </dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
 
<dd>The scopedobject was primarily meant to be a base class. The following is an example of usage without inheritance:</dd>
</dl>
 <pre>  proc scopedobject_demo {} {
    iwidgets::scopedobject #auto         -exitscopecommand {puts &quot;enter scopedobject_demo&quot;}         -exitscopecommand {puts &quot;exit scopedobject_demo&quot;}
  }
  scopedobject_demo
</pre>  <h2>AUTHOR</h2>
<p>John A. Tucker</p> <h2>KEYWORDS</h2>
<p>scopedobject, object</p>
