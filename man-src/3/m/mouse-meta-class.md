---
title: "Mouse::Meta::Class(3)"
name: "mouse-meta-class"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mouse-meta-class/"
description: "Mouse::Meta::Class – The Mouse class metaclass"
---

<p>Mouse::Meta::Class – The Mouse class metaclass</p> <h2>VERSION</h2>
<p>This document describes Mouse version v2.6.2</p> <h2>DESCRIPTION</h2>
<p>This class is a meta object protocol for Mouse classes, which is a subset of Moose::Meta:::Class.</p> <h2>METHODS</h2> <h3>&quot;initialize(ClassName) -&gt; Mouse::Meta::Class&quot;</h3>
<p>Finds or creates a &quot;Mouse::Meta::Class&quot; instance for the given ClassName. Only one instance should exist for a given class.</p> <h3>&quot;name -&gt; ClassName&quot;</h3>
<p>Returns the name of the owner class.</p> <h3>&quot;superclasses -&gt; ClassNames&quot; superclass(ClassNames)</h3>
<p>Gets (or sets) the list of superclasses of the owner class.</p> <h3>&quot;add_method(name =&gt; CodeRef)&quot;</h3>
<p>Adds a method to the owner class.</p> <h3>&quot;has_method(name) -&gt; Bool&quot;</h3>
<p>Returns whether we have a method with the given name.</p> <h3>&quot;get_method(name) -&gt; Mouse::Meta::Method | undef&quot;</h3>
<p>Returns a Mouse::Meta::Method with the given name.</p>
<p>Note that you can also use &quot;$metaclass-&gt;name-&gt;can($name)&quot; for a method body.</p> <h3>&quot;get_method_list -&gt; Names&quot;</h3>
<p>Returns a list of method names which are defined in the local class. If you want a list of all applicable methods for a class, use the &quot;get_all_methods&quot; method.</p> <h3>&quot;get_all_methods -&gt; (Mouse::Meta::Method)&quot;</h3>
<p>Return the list of all Mouse::Meta::Method instances associated with the class and its superclasses.</p> <h3>&quot;add_attribute(name =&gt; spec | Mouse::Meta::Attribute)&quot;</h3>
<p>Begins keeping track of the existing Mouse::Meta::Attribute for the owner class.</p> <h3>&quot;has_attribute(Name) -&gt; Bool&quot;</h3>
<p>Returns whether we have a Mouse::Meta::Attribute with the given name.</p> <h3>&quot;get_attribute Name -&gt; Mouse::Meta::Attribute | undef&quot;</h3>
<p>Returns the Mouse::Meta::Attribute with the given name.</p> <h3>&quot;get_attribute_list -&gt; Names&quot;</h3>
<p>Returns a list of attribute names which are defined in the local class. If you want a list of all applicable attributes for a class, use the &quot;get_all_attributes&quot; method.</p> <h3>&quot;get_all_attributes -&gt; (Mouse::Meta::Attribute)&quot;</h3>
<p>Returns the list of all Mouse::Meta::Attribute instances associated with this class and its superclasses.</p> <h3>&quot;linearized_isa -&gt; [ClassNames]&quot;</h3>
<p>Returns the list of classes in method dispatch order, with duplicates removed.</p> <h3>&quot;new_object(Parameters) -&gt; Instance&quot;</h3>
<p>Creates a new instance.</p> <h3>&quot;clone_object(Instance, Parameters) -&gt; Instance&quot;</h3>
<p>Clones the given instance which must be an instance governed by this metaclass.</p> <h3>&quot;throw_error(Message, Parameters)&quot;</h3>
<p>Throws an error with the given message.</p> <h2>SEE ALSO</h2>
<p>Mouse::Meta::Module</p>
<p>Moose::Meta::Class</p>
<p>Class::MOP::Class</p>
