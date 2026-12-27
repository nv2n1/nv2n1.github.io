---
title: "oo_objdefine(3)"
name: "oo_objdefine"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oo_objdefine/"
description: "oo::define, oo::objdefine, oo::Slot – define and configure classes and objects"
---

<p>oo::define, oo::objdefine, oo::Slot – define and configure classes and objects</p> <h2>SYNOPSIS</h2>
<pre><code>package require TclOO
oo::define class defScript
oo::define class subcommand arg ?arg ...?
oo::objdefine object defScript
oo::objdefine object subcommand arg ?arg ...?
oo::Slot arg...</code></pre><h2>CLASS HIERARCHY</h2>
<pre><b>oo::object</b>
   → <b>oo::Slot</b></pre>
 <h2>DESCRIPTION</h2>
<p>The <b>oo::define</b> command is used to control the configuration of classes, and the <b>oo::objdefine</b> command is used to control the configuration of objects (including classes as instance objects), with the configuration being applied to the entity named in the <i>class</i> or the <i>object</i> argument. Configuring a class also updates the configuration of all subclasses of the class and all objects that are instances of that class or which mix it in (as modified by any per-instance configuration). The way in which the configuration is done is controlled by either the <i>defScript</i> argument or by the <i>subcommand</i> and following <i>arg</i> arguments; when the second is present, it is exactly as if all the arguments from <i>subcommand</i> onwards are made into a list and that list is used as the <i>defScript</i> argument.</p> <h3>CONFIGURING CLASSES</h3>
<p>The following commands are supported in the <i>defScript</i> for <b>oo::define</b>, each of which may also be used in the <i>subcommand</i> form:</p>
<dl> 
<dt><b>constructor</b><i> argList bodyScript</i></dt> 
<dd>This creates or updates the constructor for a class. The formal arguments to the constructor (defined using the same format as for the Tcl <b>proc</b> command) will be <i>argList</i>, and the body of the constructor will be <i>bodyScript</i>. When the body of the constructor is evaluated, the current namespace of the constructor will be a namespace that is unique to the object being constructed. Within the constructor, the <b>next</b> command should be used to call the superclasses' constructors. If <i>bodyScript</i> is the empty string, the constructor will be deleted.</dd> 
<dt><b>deletemethod</b><i> name</i> ?<i>name ...</i>?</dt> 
<dd>This deletes each of the methods called <i>name</i> from a class. The methods must have previously existed in that class. Does not affect the superclasses of the class, nor does it affect the subclasses or instances of the class (except when they have a call chain through the class being modified) or the class object itself.</dd> 
<dt><b>destructor</b><i> bodyScript</i></dt> 
<dd>This creates or updates the destructor for a class. Destructors take no arguments, and the body of the destructor will be <i>bodyScript</i>. The destructor is called when objects of the class are deleted, and when called will have the object's unique namespace as the current namespace. Destructors should use the <b>next</b> command to call the superclasses' destructors. Note that destructors are not called in all situations (e.g. if the interpreter is destroyed). If <i>bodyScript</i> is the empty string, the destructor will be deleted.</dd>
</dl>
<p>Note that errors during the evaluation of a destructor <i>are not returned</i> to the code that causes the destruction of an object. Instead, they are passed to the currently-defined <b>bgerror</b> handler.</p>
<dl> 
<dt><b>export</b><i> name </i>?<i>name ...</i>?</dt> 
<dd>This arranges for each of the named methods, <i>name</i>, to be exported (i.e. usable outside an instance through the instance object's command) by the class being defined. Note that the methods themselves may be actually defined by a superclass; subclass exports override superclass visibility, and may in turn be overridden by instances.</dd> 
<dt><b>filter</b> ?<i>-slotOperation</i>? ?<i>methodName ...</i>?</dt> 
<dd>This slot (see <b>SLOTTED DEFINITIONS</b> below) sets or updates the list of method names that are used to guard whether method call to instances of the class may be called and what the method's results are. Each <i>methodName</i> names a single filtering method (which may be exposed or not exposed); it is not an error for a non-existent method to be named since they may be defined by subclasses. By default, this slot works by appending.</dd> 
<dt><b>forward</b><i> name cmdName </i>?<i>arg ...</i>?</dt> 
<dd>This creates or updates a forwarded method called <i>name</i>. The method is defined be forwarded to the command called <i>cmdName</i>, with additional arguments, <i>arg</i> etc., added before those arguments specified by the caller of the method. The <i>cmdName</i> will always be resolved using the rules of the invoking objects' namespaces, i.e., when <i>cmdName</i> is not fully-qualified, the command will be searched for in each object's namespace, using the instances' namespace's path, or by looking in the global namespace. The method will be exported if <i>name</i> starts with a lower-case letter, and non-exported otherwise.</dd> 
<dt><b>method</b><i> name argList bodyScript</i></dt> 
<dd>This creates or updates a method that is implemented as a procedure-like script. The name of the method is <i>name</i>, the formal arguments to the method (defined using the same format as for the Tcl <b>proc</b> command) will be <i>argList</i>, and the body of the method will be <i>bodyScript</i>. When the body of the method is evaluated, the current namespace of the method will be a namespace that is unique to the current object. The method will be exported if <i>name</i> starts with a lower-case letter, and non-exported otherwise; this behavior can be overridden via <b>export</b> and <b>unexport</b>.</dd> 
<dt><b>mixin</b> ?<i>-slotOperation</i>? ?<i>className ...</i>?</dt> 
<dd>This slot (see <b>SLOTTED DEFINITIONS</b> below) sets or updates the list of additional classes that are to be mixed into all the instances of the class being defined. Each <i>className</i> argument names a single class that is to be mixed in. By default, this slot works by replacement.</dd> 
<dt><b>renamemethod</b><i> fromName toName</i></dt> 
<dd>This renames the method called <i>fromName</i> in a class to <i>toName</i>. The method must have previously existed in the class, and <i>toName</i> must not previously refer to a method in that class. Does not affect the superclasses of the class, nor does it affect the subclasses or instances of the class (except when they have a call chain through the class being modified), or the class object itself. Does not change the export status of the method; if it was exported before, it will be afterwards.</dd> 
<dt><b>self</b><i> subcommand arg ...</i></dt> 
 
<dt><b>self</b><i> script</i></dt> 
<dd>This command is equivalent to calling <b>oo::objdefine</b> on the class being defined (see <b>CONFIGURING OBJECTS</b> below for a description of the supported values of <i>subcommand</i>). It follows the same general pattern of argument handling as the <b>oo::define</b> and <b>oo::objdefine</b> commands, and “<b>oo::define </b><i>cls </i><b>self </b><i>subcommand ...</i>” operates identically to “<b>oo::objdefine </b><i>cls subcommand ...</i>”.</dd> 
<dt><b>superclass</b> ?<i>-slotOperation</i>? ?<i>className ...</i>?</dt> 
<dd>This slot (see <b>SLOTTED DEFINITIONS</b> below) allows the alteration of the superclasses of the class being defined. Each <i>className</i> argument names one class that is to be a superclass of the defined class. Note that objects must not be changed from being classes to being non-classes or vice-versa, that an empty parent class is equivalent to <b>oo::object</b>, and that the parent classes of <b>oo::object</b> and <b>oo::class</b> may not be modified. By default, this slot works by replacement.</dd> 
<dt><b>unexport</b><i> name </i>?<i>name ...</i>?</dt> 
<dd>This arranges for each of the named methods, <i>name</i>, to be not exported (i.e. not usable outside the instance through the instance object's command, but instead just through the <b>my</b> command visible in each object's context) by the class being defined. Note that the methods themselves may be actually defined by a superclass; subclass unexports override superclass visibility, and may be overridden by instance unexports.</dd> 
<dt><b>variable</b> ?<i>-slotOperation</i>? ?<i>name ...</i>?</dt> 
<dd>This slot (see <b>SLOTTED DEFINITIONS</b> below) arranges for each of the named variables to be automatically made available in the methods, constructor and destructor declared by the class being defined. Each variable name must not have any namespace separators and must not look like an array access. All variables will be actually present in the instance object on which the method is executed. Note that the variable lists declared by a superclass or subclass are completely disjoint, as are variable lists declared by instances; the list of variable names is just for methods (and constructors and destructors) declared by this class. By default, this slot works by appending.</dd>
</dl> <h3>CONFIGURING OBJECTS</h3>
<p>The following commands are supported in the <i>defScript</i> for <b>oo::objdefine</b>, each of which may also be used in the <i>subcommand</i> form:</p>
<dl> 
<dt><b>class</b><i> className</i></dt> 
<dd>This allows the class of an object to be changed after creation. Note that the class's constructors are not called when this is done, and so the object may well be in an inconsistent state unless additional configuration work is done.</dd> 
<dt><b>deletemethod</b><i> name</i> ?<i>name ...</i></dt> 
<dd>This deletes each of the methods called <i>name</i> from an object. The methods must have previously existed in that object (e.g., because it was created through <b>oo::objdefine method</b>). Does not affect the classes that the object is an instance of, or remove the exposure of those class-provided methods in the instance of that class.</dd> 
<dt><b>export</b><i> name </i>?<i>name ...</i>?</dt> 
<dd>This arranges for each of the named methods, <i>name</i>, to be exported (i.e. usable outside the object through the object's command) by the object being defined. Note that the methods themselves may be actually defined by a class or superclass; object exports override class visibility.</dd> 
<dt><b>filter</b> ?<i>-slotOperation</i>? ?<i>methodName ...</i>?</dt> 
<dd>This slot (see <b>SLOTTED DEFINITIONS</b> below) sets or updates the list of method names that are used to guard whether a method call to the object may be called and what the method's results are. Each <i>methodName</i> names a single filtering method (which may be exposed or not exposed); it is not an error for a non-existent method to be named. Note that the actual list of filters also depends on the filters set upon any classes that the object is an instance of. By default, this slot works by appending.</dd> 
<dt><b>forward</b><i> name cmdName </i>?<i>arg ...</i>?</dt> 
<dd>This creates or updates a forwarded object method called <i>name</i>. The method is defined be forwarded to the command called <i>cmdName</i>, with additional arguments, <i>arg</i> etc., added before those arguments specified by the caller of the method. Forwarded methods should be deleted using the <b>method</b> subcommand. The method will be exported if <i>name</i> starts with a lower-case letter, and non-exported otherwise.</dd> 
<dt><b>method</b><i> name argList bodyScript</i></dt> 
<dd>This creates, updates or deletes an object method. The name of the method is <i>name</i>, the formal arguments to the method (defined using the same format as for the Tcl <b>proc</b> command) will be <i>argList</i>, and the body of the method will be <i>bodyScript</i>. When the body of the method is evaluated, the current namespace of the method will be a namespace that is unique to the object. The method will be exported if <i>name</i> starts with a lower-case letter, and non-exported otherwise.</dd> 
<dt><b>mixin</b> ?<i>-slotOperation</i>? ?<i>className ...</i>?</dt> 
<dd>This slot (see <b>SLOTTED DEFINITIONS</b> below) sets or updates a per-object list of additional classes that are to be mixed into the object. Each argument, <i>className</i>, names a single class that is to be mixed in. By default, this slot works by replacement.</dd> 
<dt><b>renamemethod</b><i> fromName toName</i></dt> 
<dd>This renames the method called <i>fromName</i> in an object to <i>toName</i>. The method must have previously existed in the object, and <i>toName</i> must not previously refer to a method in that object. Does not affect the classes that the object is an instance of and cannot rename in an instance object the methods provided by those classes (though a <b>oo::objdefine forward</b>ed method may provide an equivalent capability). Does not change the export status of the method; if it was exported before, it will be afterwards.</dd> 
<dt><b>unexport</b><i> name </i>?<i>name ...</i>?</dt> 
<dd>This arranges for each of the named methods, <i>name</i>, to be not exported (i.e. not usable outside the object through the object's command, but instead just through the <b>my</b> command visible in the object's context) by the object being defined. Note that the methods themselves may be actually defined by a class; instance unexports override class visibility.</dd> 
<dt><b>variable</b> ?<i>-slotOperation</i>? ?<i>name ...</i>?</dt> 
<dd>This slot (see <b>SLOTTED DEFINITIONS</b> below) arranges for each of the named variables to be automatically made available in the methods declared by the object being defined. Each variable name must not have any namespace separators and must not look like an array access. All variables will be actually present in the object on which the method is executed. Note that the variable lists declared by the classes and mixins of which the object is an instance are completely disjoint; the list of variable names is just for methods declared by this object. By default, this slot works by appending.</dd>
</dl> <h2>SLOTTED DEFINITIONS</h2>
<p>Some of the configurable definitions of a class or object are <i>slotted</i> <i>definitions</i>. This means that the configuration is implemented by a slot object, that is an instance of the class <b>oo::Slot</b>, which manages a list of values (class names, variable names, etc.) that comprises the contents of the slot.</p>
<p>The <b>oo::Slot</b> class defines three operations (as methods) that may be done on the slot:</p>
<dl> 
<dt><i>slot</i> <b>-append</b> ?<i>member ...</i>?</dt> 
<dd>This appends the given <i>member</i> elements to the slot definition.</dd> 
<dt><i>slot</i> <b>-clear</b></dt> 
<dd>This sets the slot definition to the empty list.</dd> 
<dt><i>slot</i> <b>-set</b> ?<i>member ...</i>?</dt> 
<dd>This replaces the slot definition with the given <i>member</i> elements.</dd>
</dl>
<p>A consequence of this is that any use of a slot's default operation where the first member argument begins with a hyphen will be an error. One of the above operations should be used explicitly in those circumstances.</p>
<p>You only need to make an instance of <b>oo::Slot</b> if you are definining your own slot that behaves like a standard slot.</p> <h3>SLOT IMPLEMENTATION</h3>
<p>Internally, slot objects also define a method <b>--default-operation</b> which is forwarded to the default operation of the slot (thus, for the class “<b>variable</b>” slot, this is forwarded to “<b>my -append</b>”), and these methods which provide the implementation interface:</p>
<dl> 
<dt><i>slot</i> <b>Get</b></dt> 
<dd>Returns a list that is the current contents of the slot. This method must always be called from a stack frame created by a call to <b>oo::define</b> or <b>oo::objdefine</b>.</dd> 
<dt><i>slot</i> <b>Resolve </b><i>element</i></dt> 
<dd>This converts an element of the slotted collection into its resolved form; for a simple value, it could just return the value, but for a slot that contains references to commands or classes it should convert those into their fully-qualified forms (so they can be compared with <b>string equals</b>): that could be done by forwarding to <b>namespace which</b> or similar.</dd> 
<dt><i>slot</i> <b>Set </b><i>elementList</i></dt> 
<dd>Sets the contents of the slot to the list <i>elementList</i> and returns the empty string. This method must always be called from a stack frame created by a call to <b>oo::define</b> or <b>oo::objdefine</b>.</dd>
</dl>
<p>The implementation of these methods is slot-dependent (and responsible for accessing the correct part of the class or object definition). Slots also have an unknown method handler to tie all these pieces together, and they hide their <b>destroy</b> method so that it is not invoked inadvertently. It is <i>recommended</i> that any user changes to the slot mechanism itself be restricted to defining new operations whose names start with a hyphen.</p>
<p>Note that slot instances are not expected to contain the storage for the slot they manage; that will be in or attached to the class or object that they manage. Those instances should provide their own implementations of the <b>Get</b> and <b>Set</b> methods (and optionally <b>Resolve</b>; that defaults to a do-nothing pass-through).</p> <h2>EXAMPLES</h2>
<p>This example demonstrates how to use both forms of the <b>oo::define</b> and <b>oo::objdefine</b> commands (they work in the same way), as well as illustrating four of the subcommands of them.</p>
 <pre>oo::class create c
c create o
<b>oo::define</b> c <b>method</b> foo {} {
    puts &quot;world&quot;
}
<b>oo::objdefine</b> o {
    <b>method</b> bar {} {
        my Foo &quot;hello &quot;
        my foo
    }
    <b>forward</b> Foo ::puts -nonewline
    <b>unexport</b> foo
}
o bar                <i>→ prints &quot;hello world&quot;</i>
o foo                <i>→ error &quot;unknown method foo&quot;</i>
o Foo Bar            <i>→ error &quot;unknown method Foo&quot;</i>
<b>oo::objdefine</b> o <b>renamemethod</b> bar lollipop
o lollipop           <i>→ prints &quot;hello world&quot;</i></pre> <p>This example shows how additional classes can be mixed into an object. It also shows how <b>mixin</b> is a slot that supports appending:</p>
 <pre>oo::object create inst
inst m1              <i>→ error &quot;unknown method m1&quot;</i>
inst m2              <i>→ error &quot;unknown method m2&quot;</i>
oo::class create A {
    <b>method</b> m1 {} {
        puts &quot;red brick&quot;
    }
}
<b>oo::objdefine</b> inst {
    <b>mixin</b> A
}
inst m1              <i>→ prints &quot;red brick&quot;</i>
inst m2              <i>→ error &quot;unknown method m2&quot;</i>
oo::class create B {
    <b>method</b> m2 {} {
        puts &quot;blue brick&quot;
    }
}
<b>oo::objdefine</b> inst {
    <b>mixin -append</b> B
}
inst m1              <i>→ prints &quot;red brick&quot;</i>
inst m2              <i>→ prints &quot;blue brick&quot;</i></pre> <h2>SEE ALSO</h2>
<p>next(3tcl), oo::class(3tcl), oo::object(3tcl)</p> <h2>KEYWORDS</h2>
<p>class, definition, method, object, slot</p>
