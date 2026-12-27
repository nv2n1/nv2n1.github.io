---
title: "oo_class(3)"
name: "oo_class"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oo_class/"
description: "oo::class – class of all classes"
---

<p>oo::class – class of all classes</p> <h2>SYNOPSIS</h2>
<pre><code>package require TclOO
oo::class method ?arg ...?</code></pre><h2>CLASS HIERARCHY</h2>
<pre><b>oo::object</b>
   → <b>oo::class</b></pre>
 <h2>DESCRIPTION</h2>
<p>Classes are objects that can manufacture other objects according to a pattern stored in the factory object (the class). An instance of the class is created by calling one of the class's factory methods, typically either <b>create</b> if an explicit name is being given, or <b>new</b> if an arbitrary unique name is to be automatically selected.</p>
<p>The <b>oo::class</b> class is the class of all classes; every class is an instance of this class, which is consequently an instance of itself. This class is a subclass of <b>oo::object</b>, so every class is also an object. Additional metaclasses (i.e., classes of classes) can be defined if necessary by subclassing <b>oo::class</b>. Note that the <b>oo::class</b> object hides the <b>new</b> method on itself, so new classes should always be made using the <b>create</b> method.</p> <h3>CONSTRUCTOR</h3>
<p>The constructor of the <b>oo::class</b> class takes an optional argument which, if present, is sent to the <b>oo::define</b> command (along with the name of the newly-created class) to allow the class to be conveniently configured at creation time.</p> <h3>DESTRUCTOR</h3>
<p>The <b>oo::class</b> class does not define an explicit destructor. However, when a class is destroyed, all its subclasses and instances are also destroyed, along with all objects that it has been mixed into.</p> <h3>EXPORTED METHODS</h3>
<dl> 
<dt><i>cls </i><b>create </b><i>name </i>?<i>arg ...</i>?</dt> 
<dd>This creates a new instance of the class <i>cls</i> called <i>name</i> (which is resolved within the calling context's namespace if not fully qualified), passing the arguments, <i>arg ...</i>, to the constructor, and (if that returns a successful result) returning the fully qualified name of the created object (the result of the constructor is ignored). If the constructor fails (i.e. returns a non-OK result) then the object is destroyed and the error message is the result of this method call.</dd> 
<dt><i>cls </i><b>new </b>?<i>arg ...</i>?</dt> 
<dd>This creates a new instance of the class <i>cls</i> with a new unique name, passing the arguments, <i>arg ...</i>, to the constructor, and (if that returns a successful result) returning the fully qualified name of the created object (the result of the constructor is ignored). If the constructor fails (i.e., returns a non-OK result) then the object is destroyed and the error message is the result of this method call.</dd>
</dl> <p>Note that this method is not exported by the <b>oo::class</b> object itself, so classes should not be created using this method.</p> <h3>NON-EXPORTED METHODS</h3>
<p>The <b>oo::class</b> class supports the following non-exported methods:</p>
<dl> 
<dt><i>cls </i><b>createWithNamespace</b><i> name nsName</i> ?<i>arg ...</i>?</dt> 
<dd>This creates a new instance of the class <i>cls</i> called <i>name</i> (which is resolved within the calling context's namespace if not fully qualified), passing the arguments, <i>arg ...</i>, to the constructor, and (if that returns a successful result) returning the fully qualified name of the created object (the result of the constructor is ignored). The name of the instance's internal namespace will be <i>nsName</i>; it is an error if that namespace cannot be created. If the constructor fails (i.e., returns a non-OK result) then the object is destroyed and the error message is the result of this method call.</dd>
</dl> <h2>EXAMPLES</h2>
<p>This example defines a simple class hierarchy and creates a new instance of it. It then invokes a method of the object before destroying the hierarchy and showing that the destruction is transitive.</p>
 <pre><b>oo::class create</b> fruit {
    method eat {} {
        puts &quot;yummy!&quot;
    }
}
<b>oo::class create</b> banana {
    superclass fruit
    constructor {} {
        my variable peeled
        set peeled 0
    }
    method peel {} {
        my variable peeled
        set peeled 1
        puts &quot;skin now off&quot;
    }
    method edible? {} {
        my variable peeled
        return $peeled
    }
    method eat {} {
        if {![my edible?]} {
            my peel
        }
        next
    }
}
set b [banana <b>new</b>]
$b eat               <i>→ prints &quot;skin now off&quot; and &quot;yummy!&quot;</i>
fruit destroy
$b eat               <i>→ error &quot;unknown command&quot;</i></pre> <h2>SEE ALSO</h2>
<p>oo::define(3tcl), oo::object(3tcl)</p> <h2>KEYWORDS</h2>
<p>class, metaclass, object</p>
