---
title: "Moose::Meta::Role(3)"
name: "moose-meta-role"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-role/"
description: "Moose::Meta::Role – The Moose Role metaclass"
---

<p>Moose::Meta::Role – The Moose Role metaclass</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This class is a subclass of Class::MOP::Module that provides additional Moose-specific functionality.</p>
<p>Its API looks a lot like Moose::Meta::Class, but internally it implements many things differently. This may change in the future.</p> <h2>INHERITANCE</h2>
<p>&quot;Moose::Meta::Role&quot; is a subclass of Class::MOP::Module.</p> <h2>METHODS</h2> <h3>Construction</h3>
<p><i>Moose::Meta::Role-&gt;initialize($role_name)</i></p>
<p>This method creates a new role object with the provided name.</p>
<p><i>Moose::Meta::Role-&gt;combine( [ </i><i>$role</i><i> =&gt; { ... } ], [ </i><i>$role</i><i> ], ... )</i></p>
<p>This method accepts a list of array references. Each array reference should contain a role name or Moose::Meta::Role object as its first element. The second element is an optional hash reference. The hash reference can contain &quot;-excludes&quot; and &quot;-alias&quot; keys to control how methods are composed from the role.</p>
<p>The return value is a new Moose::Meta::Role::Composite that represents the combined roles.</p>
<p><i>$metarole</i><i>-&gt;composition_class_roles</i></p>
<p>When combining multiple roles using &quot;combine&quot;, this method is used to obtain a list of role names to be applied to the Moose::Meta::Role::Composite instance returned by &quot;combine&quot;. The default implementation returns an empty list. Extensions that need to hook into role combination may wrap this method to return additional role names.</p>
<p><i>Moose::Meta::Role-&gt;create($name, </i><i>%options</i><i>)</i></p>
<p>This method is identical to the Moose::Meta::Class &quot;create&quot; method.</p>
<p><i>Moose::Meta::Role-&gt;create_anon_role</i></p>
<p>This method is identical to the Moose::Meta::Class &quot;create_anon_class&quot; method.</p>
<p><i>$metarole</i><i>-&gt;is_anon_role</i></p>
<p>Returns true if the role is an anonymous role.</p>
<p><i>$metarole</i><i>-&gt;consumers</i></p>
<p>Returns a list of names of classes and roles which consume this role.</p> <h3>Role application</h3>
<p><i>$metarole</i><i>-&gt;apply( </i><i>$thing</i><i>, </i><i>@options</i><i> )</i></p>
<p>This method applies a role to the given $thing. That can be another Moose::Meta::Role, object, a Moose::Meta::Class object, or a (non-meta) object instance.</p>
<p>The options are passed directly to the constructor for the appropriate Moose::Meta::Role::Application subclass.</p>
<p>Note that this will apply the role even if the $thing in question already &quot;does&quot; this role. &quot;does_role&quot; in Moose::Util is a convenient wrapper for finding out if role application is necessary.</p> <h3>Roles and other roles</h3>
<p><i>$metarole</i><i>-&gt;get_roles</i></p>
<p>This returns an array reference of roles which this role does. This list may include duplicates.</p>
<p><i>$metarole</i><i>-&gt;calculate_all_roles</i></p>
<p>This returns a <i>unique</i> list of all roles that this role does, and all the roles that its roles do.</p>
<p><i>$metarole</i><i>-&gt;does_role($role)</i></p>
<p>Given a role <i>name</i> or Moose::Meta::Role object, returns true if this role does the given role.</p>
<p><i>$metarole</i><i>-&gt;add_role($role)</i></p>
<p>Given a Moose::Meta::Role object, this adds the role to the list of roles that the role does.</p>
<p><i>$metarole</i><i>-&gt;get_excluded_roles_list</i></p>
<p>Returns a list of role names which this role excludes.</p>
<p><i>$metarole</i><i>-&gt;excludes_role($role_name)</i></p>
<p>Given a role <i>name</i>, returns true if this role excludes the named role.</p>
<p><i>$metarole</i><i>-&gt;add_excluded_roles(@role_names)</i></p>
<p>Given one or more role names, adds those roles to the list of excluded roles.</p> <h3>Methods</h3>
<p>The methods for dealing with a role's methods are all identical in API and behavior to the same methods in Class::MOP::Class.</p>
<p><i>$metarole</i><i>-&gt;method_metaclass</i></p>
<p>Returns the method metaclass name for the role. This defaults to Moose::Meta::Role::Method.</p>
<p><i>$metarole</i><i>-&gt;get_method($name)</i></p>
<p><i>$metarole</i><i>-&gt;has_method($name)</i></p>
<p><i>$metarole</i><i>-&gt;add_method( </i><i>$name</i><i>, </i><i>$body</i><i> )</i></p>
<p><i>$metarole</i><i>-&gt;get_method_list</i></p>
<p><i>$metarole</i><i>-&gt;find_method_by_name($name)</i></p>
<p>These methods are all identical to the methods of the same name in Class::MOP::Class</p> <h3>Attributes</h3>
<p>As with methods, the methods for dealing with a role's attribute are all identical in API and behavior to the same methods in Class::MOP::Class.</p>
<p>However, attributes stored in this class are <i>not</i> stored as objects. Rather, the attribute definition is stored as a hash reference. When a role is composed into a class, this hash reference is passed directly to the metaclass's &quot;add_attribute&quot; method.</p>
<p>This is quite likely to change in the future.</p>
<p><i>$metarole</i><i>-&gt;get_attribute($attribute_name)</i></p>
<p><i>$metarole</i><i>-&gt;has_attribute($attribute_name)</i></p>
<p><i>$metarole</i><i>-&gt;get_attribute_list</i></p>
<p><i>$metarole</i><i>-&gt;add_attribute($name, </i><i>%options</i><i>)</i></p>
<p><i>$metarole</i><i>-&gt;remove_attribute($attribute_name)</i></p> <h3>Overload introspection and creation</h3>
<p>The methods for dealing with a role's overloads are all identical in API and behavior to the same methods in Class::MOP::Class.</p>
<p><i>$metarole</i><i>-&gt;is_overloaded</i></p>
<p><i>$metarole</i><i>-&gt;get_overloaded_operator($op)</i></p>
<p><i>$metarole</i><i>-&gt;has_overloaded_operator($op)</i></p>
<p><i>$metarole</i><i>-&gt;get_overload_list</i></p>
<p><i>$metarole</i><i>-&gt;get_all_overloaded_operators</i></p>
<p><i>$metarole</i><i>-&gt;add_overloaded_operator($op, </i><i>$impl</i><i>)</i></p>
<p><i>$metarole</i><i>-&gt;remove_overloaded_operator($op)</i></p> <h3>Required methods</h3>
<p><i>$metarole</i><i>-&gt;get_required_method_list</i></p>
<p>Returns the list of methods required by the role.</p>
<p><i>$metarole</i><i>-&gt;requires_method($name)</i></p>
<p>Returns true if the role requires the named method.</p>
<p><i>$metarole</i><i>-&gt;add_required_methods(@names)</i></p>
<p>Adds the named methods to the role's list of required methods.</p>
<p><i>$metarole</i><i>-&gt;remove_required_methods(@names)</i></p>
<p>Removes the named methods from the role's list of required methods.</p>
<p><i>$metarole</i><i>-&gt;add_conflicting_method(%params)</i></p>
<p>Instantiate the parameters as a Moose::Meta::Role::Method::Conflicting object, then add it to the required method list.</p> <h3>Method modifiers</h3>
<p>These methods act like their counterparts in Class::MOP::Class and Moose::Meta::Class.</p>
<p>However, method modifiers are simply stored internally, and are not applied until the role itself is applied to a class or object.</p>
<p><i>$metarole</i><i>-&gt;add_after_method_modifier($method_name, </i><i>$method</i><i>)</i></p>
<p><i>$metarole</i><i>-&gt;add_around_method_modifier($method_name, </i><i>$method</i><i>)</i></p>
<p><i>$metarole</i><i>-&gt;add_before_method_modifier($method_name, </i><i>$method</i><i>)</i></p>
<p><i>$metarole</i><i>-&gt;add_override_method_modifier($method_name, </i><i>$method</i><i>)</i></p>
<p>These methods all add an appropriate modifier to the internal list of modifiers.</p>
<p><i>$metarole</i><i>-&gt;has_after_method_modifiers</i></p>
<p><i>$metarole</i><i>-&gt;has_around_method_modifiers</i></p>
<p><i>$metarole</i><i>-&gt;has_before_method_modifiers</i></p>
<p><i>$metarole</i><i>-&gt;has_override_method_modifier</i></p>
<p>Return true if the role has any modifiers of the given type.</p>
<p><i>$metarole</i><i>-&gt;get_after_method_modifiers($method_name)</i></p>
<p><i>$metarole</i><i>-&gt;get_around_method_modifiers($method_name)</i></p>
<p><i>$metarole</i><i>-&gt;get_before_method_modifiers($method_name)</i></p>
<p>Given a method name, returns a list of the appropriate modifiers for that method.</p>
<p><i>$metarole</i><i>-&gt;get_override_method_modifier($method_name)</i></p>
<p>Given a method name, returns the override method modifier for that method, if it has one.</p> <h3>Introspection</h3>
<p><i>Moose::Meta::Role-&gt;meta</i></p>
<p>This will return a Class::MOP::Class instance for this class.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
