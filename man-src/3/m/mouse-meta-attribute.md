---
title: "Mouse::Meta::Attribute(3)"
name: "mouse-meta-attribute"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mouse-meta-attribute/"
description: "Mouse::Meta::Attribute – The Mouse attribute metaclass"
---

<p>Mouse::Meta::Attribute – The Mouse attribute metaclass</p> <h2>VERSION</h2>
<p>This document describes Mouse version v2.6.2</p> <h2>DESCRIPTION</h2>
<p>This is a meta object protocol for Mouse attributes, which is a subset of Moose::Meta::Attribute.</p> <h2>METHODS</h2> <h3>&quot;new(%options) -&gt; Mouse::Meta::Attribute&quot;</h3>
<p>Instantiates a new Mouse::Meta::Attribute. Does nothing else.</p>
<p>It adds the following options to the constructor:</p>
<dl> 
<dt>&quot;is =&gt; 'ro', 'rw', 'bare'&quot;</dt> 
<dd>This provides a shorthand for specifying the &quot;reader&quot;, &quot;writer&quot;, or &quot;accessor&quot; names. If the attribute is read-only ('ro') then it will have a &quot;reader&quot; method with the same attribute as the name. <p>If it is read-write ('rw') then it will have an &quot;accessor&quot; method with the same name. If you provide an explicit &quot;writer&quot; for a read-write attribute, then you will have a &quot;reader&quot; with the same name as the attribute, and a &quot;writer&quot; with the name you provided.</p> <p>Use 'bare' when you are deliberately not installing any methods (accessor, reader, etc.) associated with this attribute; otherwise, Moose will issue a deprecation warning when this attribute is added to a metaclass.</p> </dd> 
<dt>&quot;isa =&gt; Type&quot;</dt> 
<dd>This option accepts a type. The type can be a string, which should be a type name. If the type name is unknown, it is assumed to be a class name. <p>This option can also accept a Moose::Meta::TypeConstraint object.</p> <p>If you <i>also</i> provide a &quot;does&quot; option, then your &quot;isa&quot; option must be a class name, and that class must do the role specified with &quot;does&quot;.</p> </dd> 
<dt>&quot;does =&gt; Role&quot;</dt> 
<dd>This is short-hand for saying that the attribute's type must be an object which does the named role. <p><b>This option is not yet supported.</b></p> </dd> 
<dt>&quot;coerce =&gt; Bool&quot;</dt> 
<dd>This option is only valid for objects with a type constraint (&quot;isa&quot;). If this is true, then coercions will be applied whenever this attribute is set. <p>You can make both this and the &quot;weak_ref&quot; option true.</p> </dd> 
<dt>&quot;trigger =&gt; CodeRef&quot;</dt> 
<dd>This option accepts a subroutine reference, which will be called after the attribute is set.</dd> 
<dt>&quot;required =&gt; Bool&quot;</dt> 
<dd>An attribute which is required must be provided to the constructor. An attribute which is required can also have a &quot;default&quot; or &quot;builder&quot;, which will satisfy its required-ness. <p>A required attribute must have a &quot;default&quot;, &quot;builder&quot; or a non-&quot;undef&quot; &quot;init_arg&quot;</p> </dd> 
<dt>&quot;lazy =&gt; Bool&quot;</dt> 
<dd>A lazy attribute must have a &quot;default&quot; or &quot;builder&quot;. When an attribute is lazy, the default value will not be calculated until the attribute is read.</dd> 
<dt>&quot;weak_ref =&gt; Bool&quot;</dt> 
<dd>If this is true, the attribute's value will be stored as a weak reference.</dd> 
<dt>&quot;auto_deref =&gt; Bool&quot;</dt> 
<dd>If this is true, then the reader will dereference the value when it is called. The attribute must have a type constraint which defines the attribute as an array or hash reference.</dd> 
<dt>&quot;lazy_build =&gt; Bool&quot;</dt> 
<dd>Setting this to true makes the attribute lazy and provides a number of default methods.  <pre>  has 'size' =&gt; (
      is         =&gt; 'ro',
      lazy_build =&gt; 1,
  );
    </pre> <p>is equivalent to this:</p>  <pre>  has 'size' =&gt; (
      is        =&gt; 'ro',
      lazy      =&gt; 1,
      builder   =&gt; '_build_size',
      clearer   =&gt; 'clear_size',
      predicate =&gt; 'has_size',
  );
    </pre> </dd>
</dl> <h3>associate_method(MethodName)</h3>
<p>Associates a method with the attribute. Typically, this is called internally when an attribute generates its accessors.</p>
<p>Currently the argument <i>MethodName</i> is ignored in Mouse.</p> <h3>&quot;verify_against_type_constraint(Item) -&gt; TRUE | ERROR&quot;</h3>
<p>Checks that the given value passes this attribute's type constraint. Returns &quot;true&quot; on success, otherwise &quot;confess&quot;es.</p> <h3>&quot;clone_and_inherit_options(options) -&gt; Mouse::Meta::Attribute&quot;</h3>
<p>Creates a new attribute in the owner class, inheriting options from parent classes. Accessors and helper methods are installed. Some error checking is done.</p> <h3>&quot;get_read_method_ref&quot;</h3> <h3>&quot;get_write_method_ref&quot;</h3>
<p>Returns the subroutine reference of a method suitable for reading or writing the attribute's value in the associated class. These methods always return a subroutine reference, regardless of whether or not the attribute is read- or write-only.</p> <h2>SEE ALSO</h2>
<p>Moose::Meta::Attribute</p>
<p>Class::MOP::Attribute</p>
