---
title: "Moose::Meta::Role::Attribute(3)"
name: "moose-meta-role-attribute"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-role-attribute/"
description: "Moose::Meta::Role::Attribute – The Moose attribute metaclass for Roles"
---

<p>Moose::Meta::Role::Attribute – The Moose attribute metaclass for Roles</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This class implements the API for attributes in roles. Attributes in roles are more like attribute prototypes than full blown attributes. While they are introspectable, they have very little behavior.</p> <h2>METHODS</h2> <h3>Moose::Meta::Role::Attribute-&gt;new(...)</h3>
<p>This method accepts all the options that would be passed to the constructor for Moose::Meta::Attribute.</p> <h3>$attr-&gt;metaclass</h3> <h3>$attr-&gt;is</h3>
<p>Returns the option as passed to the constructor.</p> <h3>$attr-&gt;associated_role</h3>
<p>Returns the Moose::Meta::Role to which this attribute belongs, if any.</p> <h3>$attr-&gt;original_role</h3>
<p>Returns the Moose::Meta::Role in which this attribute was first defined. This may not be the same as the value of associated_role() for attributes in a composite role, or when one role consumes other roles.</p> <h3>$attr-&gt;original_options</h3>
<p>Returns a hash reference of options passed to the constructor. This is used when creating a Moose::Meta::Attribute object from this object.</p> <h3>$attr-&gt;attach_to_role($role)</h3>
<p>Attaches the attribute to the given Moose::Meta::Role.</p> <h3>$attr-&gt;attribute_for_class($metaclass)</h3>
<p>Given an attribute metaclass name, this method calls &quot;$metaclass-&gt;interpolate_class_and_new&quot; to construct an attribute object which can be added to a Moose::Meta::Class.</p> <h3>$attr-&gt;clone</h3>
<p>Creates a new object identical to the object on which the method is called.</p> <h3>$attr-&gt;is_same_as($other_attr)</h3>
<p>Compares two role attributes and returns true if they are identical.</p>
<p>In addition, this class implements all informational predicates implements by Moose::Meta::Attribute (and Class::MOP::Attribute).</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
