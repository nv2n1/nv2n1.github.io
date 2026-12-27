---
title: "oo_object(3)"
name: "oo_object"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oo_object/"
description: "oo::object – root class of the class hierarchy"
---

<p>oo::object – root class of the class hierarchy</p> <h2>SYNOPSIS</h2>
<pre><code>package require TclOO
oo::object method ?arg ...?</code></pre><h2>CLASS HIERARCHY</h2>
<pre><b>oo::object</b></pre>
 <h2>DESCRIPTION</h2>
<p>The <b>oo::object</b> class is the root class of the object hierarchy; every object is an instance of this class. Since classes are themselves objects, they are instances of this class too. Objects are always referred to by their name, and may be <b>rename</b>d while maintaining their identity.</p>
<p>Instances of objects may be made with either the <b>create</b> or <b>new</b> methods of the <b>oo::object</b> object itself, or by invoking those methods on any of the subclass objects; see <b>oo::class</b> for more details. The configuration of individual objects (i.e., instance-specific methods, mixed-in classes, etc.) may be controlled with the <b>oo::objdefine</b> command.</p>
<p>Each object has a unique namespace associated with it, the instance namespace. This namespace holds all the instance variables of the object, and will be the current namespace whenever a method of the object is invoked (including a method of the class of the object). When the object is destroyed, its instance namespace is deleted. The instance namespace contains the object's <b>my</b> command, which may be used to invoke non-exported methods of the object or to create a reference to the object for the purpose of invocation which persists across renamings of the object.</p> <h3>CONSTRUCTOR</h3>
<p>The <b>oo::object</b> class does not define an explicit constructor.</p> <h3>DESTRUCTOR</h3>
<p>The <b>oo::object</b> class does not define an explicit destructor.</p> <h3>EXPORTED METHODS</h3>
<p>The <b>oo::object</b> class supports the following exported methods:</p>
<dl> 
<dt><i>obj </i><b>destroy</b></dt> 
<dd>This method destroys the object, <i>obj</i>, that it is invoked upon, invoking any destructors on the object's class in the process. It is equivalent to using <b>rename</b> to delete the object command. The result of this method is always the empty string.</dd>
</dl> <h3>NON-EXPORTED METHODS</h3>
<p>The <b>oo::object</b> class supports the following non-exported methods:</p>
<dl> 
<dt><i>obj </i><b>eval</b> ?<i>arg ...</i>?</dt> 
<dd>This method concatenates the arguments, <i>arg</i>, as if with <b>concat</b>, and then evaluates the resulting script in the namespace that is uniquely associated with <i>obj</i>, returning the result of the evaluation.</dd>
</dl> <p>Note that object-internal commands such as <b>my</b> and <b>self</b> can be invoked in this context.</p> <dl> 
<dt><i>obj </i><b>unknown ?</b><i>methodName</i>? ?<i>arg ...</i>?</dt> 
<dd>This method is called when an attempt to invoke the method <i>methodName</i> on object <i>obj</i> fails. The arguments that the user supplied to the method are given as <i>arg</i> arguments. If <i>methodName</i> is absent, the object was invoked with no method name at all (or any other arguments). The default implementation (i.e., the one defined by the <b>oo::object</b> class) generates a suitable error, detailing what methods the object supports given whether the object was invoked by its public name or through the <b>my</b> command.</dd> 
<dt><i>obj </i><b>variable </b>?<i>varName ...</i>?</dt> 
<dd>This method arranges for each variable called <i>varName</i> to be linked from the object <i>obj</i>'s unique namespace into the caller's context. Thus, if it is invoked from inside a procedure then the namespace variable in the object is linked to the local variable in the procedure. Each <i>varName</i> argument must not have any namespace separators in it. The result is the empty string.</dd> 
<dt><i>obj </i><b>varname </b><i>varName</i></dt> 
<dd>This method returns the globally qualified name of the variable <i>varName</i> in the unique namespace for the object <i>obj</i>.</dd> 
<dt><i>obj </i><b>&lt;cloned&gt; </b><i>sourceObjectName</i></dt> 
<dd>This method is used by the <b>oo::object</b> command to copy the state of one object to another. It is responsible for copying the procedures and variables of the namespace of the source object (<i>sourceObjectName</i>) to the current object. It does not copy any other types of commands or any traces on the variables; that can be added if desired by overriding this method in a subclass.</dd>
</dl> <h2>EXAMPLES</h2>
<p>This example demonstrates basic use of an object.</p>
 <pre>set obj [<b>oo::object</b> new]
$obj foo             <i>→ error &quot;unknown method foo&quot;</i>
oo::objdefine $obj method foo {} {
    my <b>variable</b> count
    puts &quot;bar[incr count]&quot;
}
$obj foo             <i>→ prints &quot;bar1&quot;</i>
$obj foo             <i>→ prints &quot;bar2&quot;</i>
$obj variable count  <i>→ error &quot;unknown method variable&quot;</i>
$obj <b>destroy</b>
$obj foo             <i>→ error &quot;unknown command obj&quot;</i></pre> <h2>SEE ALSO</h2>
<p>my(3tcl), oo::class(3tcl)</p> <h2>KEYWORDS</h2>
<p>base class, class, object, root class</p>
