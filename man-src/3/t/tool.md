---
title: "tool(3)"
name: "tool"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tool/"
description: "tool – TclOO Library (TOOL) Framework"
---

<p>tool – TclOO Library (TOOL) Framework</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require sha1</p><p>package require dicttool</p><p>package require oo::meta</p><p>package require oo::dialect</p><p>tool::define class_method arglist body</p><p>tool::define array name contents</p><p>tool::define array_ensemble methodname varname ?cases?</p><p>tool::define dict_ensemble methodname varname ?cases?</p><p>tool::define method methodname arglist body</p><p>tool::define option name dictopts</p><p>tool::define property ?branch? field value</p><p>tool::define variable name value</p><p>object cget option</p><p>object configure ?keyvaluelist?</p><p>object configure field value ?field? ?value? ?...?</p><p>object configurelist ?keyvaluelist?</p><p>object forward stub forward</p><p>object graft stub forward</p><p>object InitializePublic</p><p>object Eval_Script ?script?</p><p>object Option_Default field</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This module implements the Tcl Object Oriented Library framework, or <i>TOOL</i>. It is intended to be a general purpose framework that is useable in its own right, and easily extensible.</p>
<p>TOOL defines a metaclass with provides several additional keywords to the TclOO description langauge, default behaviors for its consituent objects, and top-down integration with the capabilities provided by the <b>oo::meta</b> package.</p>
<p>The TOOL metaclass was build with the <b>oo::dialect</b> package, and thus can be used as the basis for additional metaclasses. As a metaclass, TOOL has it's own &quot;class&quot; class, &quot;object&quot; class, and define namespace.</p> <pre>package require tool
# tool::class workds just like oo::class
tool::class create myclass {
}
# tool::define works just like oo::define
tool::define myclass method noop {} {}
# tool::define and tool::class understand additional keywords
tool::define myclass array_ensemble mysettings mysettings {}
# And tool interoperates with oo::define
oo::define myclass method do_something {} { return something }
# TOOL and TclOO objects are interchangeable
oo::class create myooclass {
  superclass myclass
}
</pre> <p>Several manual pages go into more detail about specific keywords and methods.</p>
<dl> 
<dt><b>tool::array_ensemble</b></dt> 
 
<dt><b>tool::dict_ensemble</b></dt> 
 
<dt><b>tool::method_ensemble</b></dt> 
 
<dt><b>tool::object</b></dt> 
 
<dt><b>tool::option_handling</b></dt> 

</dl> <h2>KEYWORDS</h2>
<p>TOOL adds new (or modifies) keywords used in the definitions of classes. However, the new keywords are only available via calls to <i>tool::class create</i> or <i>tool::define</i></p>
<dl> 
<dt>tool::define <b>class_method</b> <i>arglist</i> <i>body</i></dt> 
<dd>Defines a method for the class object itself. This method will be passed on to descendents of the class, unlike <b>self method</b>.</dd> 
<dt>tool::define <b>array</b> <i>name</i> <i>contents</i></dt> 
<dd>Declares a variable <i>name</i> which will be initialized as an array, populated with <i>contents</i> for objects of this class, as well as any objects for classes which are descendents of this class.</dd> 
<dt>tool::define <b>array_ensemble</b> <i>methodname</i> <i>varname</i> ?cases?</dt> 
<dd>Declares a method ensemble <i>methodname</i> which will control access to variable <i>varname</i>. Cases are a key/value list of method names and bodies which will be overlaid on top of the standard template. See <b>tool::array_ensemble</b>. <p>One method name is reserved: <b>initialize</b>. <b>initialize</b> Declares the initial values to be populated in the array, as a key/value list, and will not be expressed as a method for the ensemble.</p> </dd> 
<dt>tool::define <b>dict_ensemble</b> <i>methodname</i> <i>varname</i> ?cases?</dt> 
<dd>Declares a method ensemble <i>methodname</i> which will control access to variable <i>varname</i>. Cases are a key/value list of method names and bodies which will be overlaid on top of the standard template. See <b>tool::dict_ensemble</b>. <p>One method name is reserved: <b>initialize</b>. <b>initialize</b> Declares the initial values to be populated in the array, as a key/value list, and will not be expressed as a method for the ensemble.</p> </dd> 
<dt>tool::define <b>method</b> <i>methodname</i> <i>arglist</i> <i>body</i></dt> 
<dd>If <i>methodname</i> contains ::, the method is considered to be part of a method ensemble. See <b>tool::method_ensembles</b>. Otherwise this command behaves exactly like the standard <b>oo::define</b> <b>method</b> command.</dd> 
<dt>tool::define <b>option</b> <i>name</i> <i>dictopts</i></dt> 
<dd>Declares an option. <i>dictopts</i> is a key/value list defining parameters for the option. See <b>tool::option_handling</b>.</dd>
</dl> <pre>tool::class create myclass {
  option color {
    post-command: {puts [list %self%'s %field% is now %value%]}
    default: green
  }
}
myclass create foo
foo configure color purple
&gt; foo's color is now purple
</pre> <dl> 
<dt>tool::define <b>property</b> ?branch? <i>field</i> <i>value</i></dt> 
<dd>Defines a new leaf in the class metadata tree. With no branch, the leaf will appear in the <i>const</i> section, accessible by either the object's <b>property</b> method, or via <b>oo::meta::info</b> <i>class</i> <b>get const</b> <i>field</i>:</dd> 
<dt>tool::define <b>variable</b> <i>name</i> <i>value</i></dt> 
<dd>Declares a variable <i>name</i> which will be initialized with the value <i>value</i> for objects of this class, as well as any objects for classes which are descendents of this class.</dd>
</dl> <h2>PUBLIC OBJECT METHODS</h2>
<p>The TOOL object mother of all classes defines several methods to enforces consistent behavior throughout the framework.</p>
<dl> 
<dt><i>object</i> <b>cget</b> <i>option</i></dt> 
<dd>Return the value of this object's option <i>option</i>. If the <b>property options_strict</b> is true for this class, calling an option which was not declared by the <b>option</b> keyword will throw an error. In all other cases if the value is present in the object's <i>options</i> array that value is returned. If it does not exist, the object will attempt to retrieve a property of the same name.</dd> 
<dt><i>object</i> <b>configure</b> ?keyvaluelist?</dt> 
 
<dt><i>object</i> <b>configure</b> <i>field</i> <i>value</i> ?field? ?value? ?...?</dt> 
<dd>This command will inject new values into the objects <i>options</i> array, according to the rules as set forth by the option descriptions. See <b>tool::option_handling</b> for details. <b>configure</b> will strip leading -'s off of field names, allowing it to behave in a quasi-backward compatible manner to tk options.</dd> 
<dt><i>object</i> <b>configurelist</b> ?keyvaluelist?</dt> 
<dd>This command will inject new values into the objects <i>options</i> array, according to the rules as set forth by the option descriptions. This command will perform validation and alternate storage rules. It will not invoke trigger rules. See <b>tool::option_handling</b> for details.</dd> 
<dt><i>object</i> <b>forward</b> <i>stub</i> <i>forward</i></dt> 
<dd>A passthrough to <b>oo:objdefine [self] forward</b></dd> 
<dt><i>object</i> <b>graft</b> <i>stub</i> <i>forward</i></dt> 
<dd>Delegates the <i>&lt;stub&gt;</i> method to the object or command designated by <i>forward</i></dd>
</dl> <pre>tool::object create A
tool::object create B
A graft buddy B
A configure color red
B configure color blue
A cget color
&gt; red
A &lt;buddy&gt; cget color
&gt; blue
</pre> <h2>PRIVATE OBJECT METHODS</h2>
<dl> 
<dt><i>object</i> <b>InitializePublic</b></dt> 
<dd>Consults the metadata for the class to ensure every array, option, and variable which has been declared but not initialized is initialized with the default value. This method is called by the constructor and the morph method. It is safe to invoke multiple times.</dd> 
<dt><i>object</i> <b>Eval_Script</b> ?script?</dt> 
<dd>Executes a block of text within the namespace of the object. Lines that begin with a # are ignored as comments. Commands that begin with :: are interpreted as calling a global command. All other Tcl commands that lack a &quot;my&quot; prefix are given one, to allow the script to exercise internal methods. This method is intended for configuration scripts, where the object's methods are intepreting a domain specific language.</dd>
</dl> <pre>tool::class myclass {
  constructor script {
    my Eval_Script $script
  }
  method node {nodename info} {
    my variable node
    dict set node $nodename $info
  }
  method get {args} {
    my variable node
    return [dict get $node $args]
  }
}
myclass create movies {
  # This block of code is executed by the object
  node {The Day the Earth Stood Still} {
    date: 1952
    characters: {GORT Klatoo}
  }
}
movies get {The Day the Earth Stood Still} date:
&gt; 1952
</pre> <dl> 
<dt><i>object</i> <b>Option_Default</b> <i>field</i></dt> 
<dd>Computes the default value for an option. See <b>tool::option_handling</b>.</dd>
</dl> <h2>AUTHORS</h2>
<p>Sean Woods</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>tcloo</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>TOOL, TclOO, framework</p> <h2>CATEGORY</h2>
<p>TclOO</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2015 Sean Woods &lt;yoda@etoyoc.com&gt;
</pre>
