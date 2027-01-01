---
title: "Moose::Meta::Class(3)"
name: "moose-meta-class"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-class/"
description: "Moose::Meta::Class – The Moose metaclass"
---

<p>Moose::Meta::Class – The Moose metaclass</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This class is a subclass of Class::MOP::Class that provides additional Moose-specific functionality.</p>
<p>To really understand this class, you will need to start with the Class::MOP::Class documentation. This class can be understood as a set of additional features on top of the basic feature provided by that parent class.</p> <h2>INHERITANCE</h2>
<p>&quot;Moose::Meta::Class&quot; is a subclass of Class::MOP::Class.</p> <h2>METHODS</h2>
<dl> 
<dt><b>Moose::Meta::Class-&gt;initialize($package_name, </b><b>%options</b><b>)</b></dt> 
<dd>This overrides the parent's method in order to provide its own defaults for the &quot;attribute_metaclass&quot;, &quot;instance_metaclass&quot;, and &quot;method_metaclass&quot; options. <p>These all default to the appropriate Moose class.</p> </dd> 
<dt><b>Moose::Meta::Class-&gt;create($package_name, </b><b>%options</b><b>)</b></dt> 
<dd>This overrides the parent's method in order to accept a &quot;roles&quot; option. This should be an array reference containing roles that the class does, each optionally followed by a hashref of options (&quot;-excludes&quot; and &quot;-alias&quot;).  <pre>  my $metaclass = Moose::Meta::Class-&gt;create( 'New::Class', roles =&gt; [...] );
    </pre> </dd> 
<dt><b>Moose::Meta::Class-&gt;create_anon_class</b></dt> 
<dd>This overrides the parent's method to accept a &quot;roles&quot; option, just as &quot;create&quot; does. <p>It also accepts a &quot;cache&quot; option. If this is &quot;true&quot;, then the anonymous class will be cached based on its superclasses and roles. If an existing anonymous class in the cache has the same superclasses and roles, it will be reused.</p>  <pre>  my $metaclass = Moose::Meta::Class-&gt;create_anon_class(
      superclasses =&gt; ['Foo'],
      roles        =&gt; [qw/Some Roles Go Here/],
      cache        =&gt; 1,
  );
    </pre> <p>Each entry in both the &quot;superclasses&quot; and the &quot;roles&quot; option can be followed by a hash reference with arguments. The &quot;superclasses&quot; option can be supplied with a -version option that ensures the loaded superclass satisfies the required version. The &quot;role&quot; option also takes the &quot;-version&quot; as an argument, but the option hash reference can also contain any other role relevant values like exclusions or parameterized role arguments.</p> </dd> 
<dt><b>$metaclass</b><b>-&gt;new_object(%params)</b></dt> 
<dd>This overrides the parent's method in order to add support for attribute triggers.</dd> 
<dt><b>$metaclass</b><b>-&gt;superclasses(@superclasses)</b></dt> 
<dd>This is the accessor allowing you to read or change the parents of the class. <p>Each superclass can be followed by a hash reference containing a -version value. If the version requirement is not satisfied an error will be thrown.</p> <p>When you pass classes to this method, we will attempt to load them if they are not already loaded.</p> </dd> 
<dt><b>$metaclass</b><b>-&gt;add_override_method_modifier($name, </b><b>$sub</b><b>)</b></dt> 
<dd>This adds an &quot;override&quot; method modifier to the package.</dd> 
<dt><b>$metaclass</b><b>-&gt;add_augment_method_modifier($name, </b><b>$sub</b><b>)</b></dt> 
<dd>This adds an &quot;augment&quot; method modifier to the package.</dd> 
<dt><b>$metaclass</b><b>-&gt;calculate_all_roles</b></dt> 
<dd>This will return a unique list of Moose::Meta::Role instances which are attached to this class.</dd> 
<dt><b>$metaclass</b><b>-&gt;calculate_all_roles_with_inheritance</b></dt> 
<dd>This will return a unique list of Moose::Meta::Role instances which are attached to this class, and each of this class's ancestors.</dd> 
<dt><b>$metaclass</b><b>-&gt;add_role($role)</b></dt> 
<dd>This takes a Moose::Meta::Role object, and adds it to the class's list of roles. This <i>does not</i> actually apply the role to the class.</dd> 
<dt><b>$metaclass</b><b>-&gt;role_applications</b></dt> 
<dd>Returns a list of Moose::Meta::Role::Application::ToClass objects, which contain the arguments to role application.</dd> 
<dt><b>$metaclass</b><b>-&gt;add_role_application($application)</b></dt> 
<dd>This takes a Moose::Meta::Role::Application::ToClass object, and adds it to the class's list of role applications. This <i>does not</i> actually apply any role to the class; it is only for tracking role applications.</dd> 
<dt><b>$metaclass</b><b>-&gt;does_role($role)</b></dt> 
<dd>This returns a boolean indicating whether or not the class does the specified role. The role provided can be either a role name or a Moose::Meta::Role object. This tests both the class and its parents.</dd> 
<dt><b>$metaclass</b><b>-&gt;excludes_role($role_name)</b></dt> 
<dd>A class excludes a role if it has already composed a role which excludes the named role. This tests both the class and its parents.</dd> 
<dt><b>$metaclass</b><b>-&gt;add_attribute($attr_name, </b><b>%params</b><b>|$params)</b></dt> 
<dd>This overrides the parent's method in order to allow the parameters to be provided as a hash reference.</dd> 
<dt><b>$metaclass</b><b>-&gt;constructor_class($class_name)</b></dt> 
 
<dt><b>$metaclass</b><b>-&gt;destructor_class($class_name)</b></dt> 
<dd>These are the names of classes used when making a class immutable. These default to Moose::Meta::Method::Constructor and Moose::Meta::Method::Destructor respectively. These accessors are read-write, so you can use them to change the class name.</dd>
</dl> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
