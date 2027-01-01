---
title: "Moose::Meta::TypeConstraint(3)"
name: "moose-meta-typeconstraint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-typeconstraint/"
description: "Moose::Meta::TypeConstraint – The Moose Type Constraint metaclass"
---

<p>Moose::Meta::TypeConstraint – The Moose Type Constraint metaclass</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This class represents a single type constraint. Moose's built-in type constraints, as well as constraints you define, are all stored in a Moose::Meta::TypeConstraint::Registry object as objects of this class.</p> <h2>INHERITANCE</h2>
<p>&quot;Moose::Meta::TypeConstraint&quot; is a subclass of Class::MOP::Object.</p> <h2>METHODS</h2> <h3>Moose::Meta::TypeConstraint-&gt;new(%options)</h3>
<p>This creates a new type constraint based on the provided %options:</p>
<ul> <li>name <p>The constraint name. If a name is not provided, it will be set to &quot;__ANON__&quot;.</p> </li> <li>parent <p>A &quot;Moose::Meta::TypeConstraint&quot; object which is the parent type for the type being created. This is optional.</p> </li> <li>constraint <p>This is the subroutine reference that implements the actual constraint check. This defaults to a subroutine which always returns true.</p> </li> <li>message <p>A subroutine reference which is used to generate an error message when the constraint fails. This is optional.</p> </li> <li>coercion <p>A Moose::Meta::TypeCoercion object representing the coercions to the type. This is optional.</p> </li> <li>inlined <p>A subroutine which returns a string suitable for inlining this type constraint. It will be called as a method on the type constraint object, and will receive a single additional parameter, a variable name to be tested (usually &quot;$_&quot; or &quot;$_[0]&quot;.</p> <p>This is optional.</p> </li> <li>inline_environment <p>A hash reference of variables to close over. The keys are variables names, and the values are <i>references</i> to the variables.</p> </li>
</ul> <h3>$constraint-&gt;equals($type_name_or_object)</h3>
<p>Returns true if the supplied name or type object is the same as the current type.</p> <h3>$constraint-&gt;is_subtype_of($type_name_or_object)</h3>
<p>Returns true if the supplied name or type object is a parent of the current type.</p> <h3>$constraint-&gt;is_a_type_of($type_name_or_object)</h3>
<p>Returns true if the given type is the same as the current type, or is a parent of the current type. This is a shortcut for checking &quot;equals&quot; and &quot;is_subtype_of&quot;.</p> <h3>$constraint-&gt;coerce($value)</h3>
<p>This will attempt to coerce the value to the type. If the type does not have any defined coercions this will throw an error.</p>
<p>If no coercion can produce a value matching $constraint, the original value is returned.</p> <h3>$constraint-&gt;assert_coerce($value)</h3>
<p>This method behaves just like &quot;coerce&quot;, but if the result is not valid according to $constraint, an error is thrown.</p> <h3>$constraint-&gt;check($value)</h3>
<p>Returns true if the given value passes the constraint for the type.</p> <h3>$constraint-&gt;validate($value)</h3>
<p>This is similar to &quot;check&quot;. However, if the type <i>is valid</i> then the method returns an explicit &quot;undef&quot;. If the type is not valid, we call &quot;$self-&gt;get_message($value)&quot; internally to generate an error message.</p> <h3>$constraint-&gt;assert_valid($value)</h3>
<p>Like &quot;check&quot; and &quot;validate&quot;, this method checks whether $value is valid under the constraint. If it is, it will return true. If it is not, an exception will be thrown with the results of &quot;$self-&gt;get_message($value)&quot;.</p> <h3>$constraint-&gt;name</h3>
<p>Returns the type's name, as provided to the constructor.</p> <h3>$constraint-&gt;parent</h3>
<p>Returns the type's parent, as provided to the constructor, if any.</p> <h3>$constraint-&gt;has_parent</h3>
<p>Returns true if the type has a parent type.</p> <h3>$constraint-&gt;parents</h3>
<p>Returns all of the types parents as an list of type constraint objects.</p> <h3>$constraint-&gt;constraint</h3>
<p>Returns the type's constraint, as provided to the constructor.</p> <h3>$constraint-&gt;get_message($value)</h3>
<p>This generates a method for the given value. If the type does not have an explicit message, we generate a default message.</p> <h3>$constraint-&gt;has_message</h3>
<p>Returns true if the type has a message.</p> <h3>$constraint-&gt;message</h3>
<p>Returns the type's message as a subroutine reference.</p> <h3>$constraint-&gt;coercion</h3>
<p>Returns the type's Moose::Meta::TypeCoercion object, if one exists.</p> <h3>$constraint-&gt;has_coercion</h3>
<p>Returns true if the type has a coercion.</p> <h3>$constraint-&gt;can_be_inlined</h3>
<p>Returns true if this type constraint can be inlined. A type constraint which subtypes an inlinable constraint and does not add an additional constraint &quot;inherits&quot; its parent type's inlining.</p> <h3>$constraint-&gt;create_child_type(%options)</h3>
<p>This returns a new type constraint of the same class using the provided %options. The &quot;parent&quot; option will be the current type.</p>
<p>This method exists so that subclasses of this class can override this behavior and change how child types are created.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
