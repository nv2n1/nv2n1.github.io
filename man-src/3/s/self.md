---
title: "self(3)"
name: "self"
section: "3"
letter: "s"
url: "/docs/linux/man/3-self/"
description: "self – method call internal introspection"
---

<p>self – method call internal introspection</p> <h2>SYNOPSIS</h2>
<pre><code>package require TclOO
self ?subcommand?
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>self</b> command, which should only be used from within the context of a call to a method (i.e. inside a method, constructor or destructor body) is used to allow the method to discover information about how it was called. It takes an argument, <i>subcommand</i>, that tells it what sort of information is actually desired; if omitted the result will be the same as if <b>self</b> <b>object</b> was invoked. The supported subcommands are:</p>
<dl> 
<dt><b>self call</b></dt> 
<dd>This returns a two-element list describing the method implementations used to implement the current call chain. The first element is the same as would be reported by <b>info object</b> <b>call</b> for the current method (except that this also reports useful values from within constructors and destructors, whose names are reported as <b>&lt;constructor&gt;</b> and <b>&lt;destructor&gt;</b> respectively), and the second element is an index into the first element's list that indicates which actual implementation is currently executing (the first implementation to execute is always at index 0).</dd> 
<dt><b>self caller</b></dt> 
<dd>When the method was invoked from inside another object method, this subcommand returns a three element list describing the containing object and method. The first element describes the declaring object or class of the method, the second element is the name of the object on which the containing method was invoked, and the third element is the name of the method (with the strings <b>&lt;constructor&gt;</b> and <b>&lt;destructor&gt;</b> indicating constructors and destructors respectively).</dd> 
<dt><b>self class</b></dt> 
<dd>This returns the name of the class that the current method was defined within. Note that this will change as the chain of method implementations is traversed with <b>next</b>, and that if the method was defined on an object then this will fail.</dd>
</dl> <p>If you want the class of the current object, you need to use this other construct:</p>
 <pre>info object class [<b>self object</b>]</pre> <dl> 
<dt><b>self filter</b></dt> 
<dd>When invoked inside a filter, this subcommand returns a three element list describing the filter. The first element gives the name of the object or class that declared the filter (note that this may be different from the object or class that provided the implementation of the filter), the second element is either <b>object</b> or <b>class</b> depending on whether the declaring entity was an object or class, and the third element is the name of the filter.</dd> 
<dt><b>self method</b></dt> 
<dd>This returns the name of the current method (with the strings <b>&lt;constructor&gt;</b> and <b>&lt;destructor&gt;</b> indicating constructors and destructors respectively).</dd> 
<dt><b>self namespace</b></dt> 
<dd>This returns the name of the unique namespace of the object that the method was invoked upon.</dd> 
<dt><b>self next</b></dt> 
<dd>When invoked from a method that is not at the end of a call chain (i.e. where the <b>next</b> command will invoke an actual method implementation), this subcommand returns a two element list describing the next element in the method call chain; the first element is the name of the class or object that declares the next part of the call chain, and the second element is the name of the method (with the strings <b>&lt;constructor&gt;</b> and <b>&lt;destructor&gt;</b> indicating constructors and destructors respectively). If invoked from a method that is at the end of a call chain, this subcommand returns the empty string.</dd> 
<dt><b>self object</b></dt> 
<dd>This returns the name of the object that the method was invoked upon.</dd> 
<dt><b>self target</b></dt> 
<dd>When invoked inside a filter implementation, this subcommand returns a two element list describing the method being filtered. The first element will be the name of the declarer of the method, and the second element will be the actual name of the method.</dd>
</dl> <h2>EXAMPLES</h2>
<p>This example shows basic use of <b>self</b> to provide information about the current object:</p>
 <pre>oo::class create c {
    method foo {} {
        puts &quot;this is the [<b>self</b>] object&quot;
    }
}
c create a
c create b
a foo                <i>→ prints &quot;this is the ::a object&quot;</i>
b foo                <i>→ prints &quot;this is the ::b object&quot;</i></pre> <p>This demonstrates what a method call chain looks like, and how traversing along it changes the index into it:</p>
 <pre>oo::class create c {
    method x {} {
        puts &quot;Cls: [<b>self call</b>]&quot;
    }
}
c create a
oo::objdefine a {
    method x {} {
        puts &quot;Obj: [<b>self call</b>]&quot;
        next
        puts &quot;Obj: [<b>self call</b>]&quot;
    }
}
a x     <i>→ Obj: {{method x object method} {method x ::c method}} 0</i>
        <i>→ Cls: {{method x object method} {method x ::c method}} 1</i>
        <i>→ Obj: {{method x object method} {method x ::c method}} 0</i></pre> <h2>SEE ALSO</h2>
<p>info(3tcl), next(3tcl)</p> <h2>KEYWORDS</h2>
<p>call, introspection, object</p>
