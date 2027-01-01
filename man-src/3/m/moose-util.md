---
title: "Moose::Util(3)"
name: "moose-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-util/"
description: "Moose::Util – Utilities for working with Moose classes"
---

<p>Moose::Util – Utilities for working with Moose classes</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  use Moose::Util qw/find_meta does_role search_class_by_role/;
  my $meta = find_meta($object) || die "No metaclass found";
  if (does_role($object, $role)) {
    print "The object can do $role!\n";
  }
  my $class = search_class_by_role($object, 'FooRole');
  print "Nearest class with 'FooRole' is $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a set of utility functions. Many of these functions are intended for use in Moose itself or MooseX modules, but some of them may be useful for use in your own code.</p> <h2>EXPORTED FUNCTIONS</h2> <h3>find_meta($class_or_obj)</h3>
<p>This method takes a class name or object and attempts to find a metaclass for the class, if one exists. It will <b>not</b> create one if it does not yet exist.</p> <h3>is_role($package_or_obj)</h3>
<p>Returns true if the provided package name or object is a Moose::Role.</p> <h3>does_role($class_or_obj, $role_or_obj)</h3>
<p>Returns true if $class_or_obj does the given $role_or_obj. The role can be provided as a name or a Moose::Meta::Role object.</p>
<p>The class must already have a metaclass for this to work. If it doesn't, this function simply returns false.</p> <h3>search_class_by_role($class_or_obj, $role_or_obj)</h3>
<p>Returns the first class in the class's precedence list that does $role_or_obj, if any. The role can be either a name or a Moose::Meta::Role object.</p>
<p>The class must already have a metaclass for this to work.</p> <h3>apply_all_roles($applicant, @roles)</h3>
<p>This function applies one or more roles to the given $applicant. The applicant can be a role name, class name, or object.</p>
<p>The $applicant must already have a metaclass object.</p>
<p>The list of @roles should a list of names or Moose::Meta::Role objects, each of which can be followed by an optional hash reference of options (&quot;-excludes&quot; and &quot;-alias&quot;).</p> <h3>ensure_all_roles($applicant, @roles)</h3>
<p>This function is similar to &quot;apply_all_roles&quot;, but only applies roles that $applicant does not already consume.</p> <h3>with_traits($class_name, @role_names)</h3>
<p>This function creates a new class from $class_name with each of @role_names applied. It returns the name of the new class.</p> <h3>get_all_attribute_values($meta, $instance)</h3>
<p>Returns a hash reference containing all of the $instance's attributes. The keys are attribute names.</p> <h3>get_all_init_args($meta, $instance)</h3>
<p>Returns a hash reference containing all of the &quot;init_arg&quot; values for the instance's attributes. The values are the associated attribute values. If an attribute does not have a defined &quot;init_arg&quot;, it is skipped.</p>
<p>This could be useful in cloning an object.</p> <h3>resolve_metaclass_alias($category, $name, %options)</h3> <h3>resolve_metatrait_alias($category, $name, %options)</h3>
<p>Resolves a short name to a full class name. Short names are often used when specifying the &quot;metaclass&quot; or &quot;traits&quot; option for an attribute:</p>

<pre>    has foo =&gt; (
        metaclass =&gt; &quot;Bar&quot;,
    );
</pre>
<p>The name resolution mechanism is covered in &quot;Metaclass and Trait Name Resolution&quot; in Moose.</p> <h3>meta_class_alias($to[, $from])</h3> <h3>meta_attribute_alias($to[, $from])</h3>
<p>Create an alias from the class $from (or the current package, if $from is unspecified), so that &quot;Metaclass and Trait Name Resolution&quot; in Moose works properly.</p> <h3>english_list(@items)</h3>
<p>Given a list of scalars, turns them into a proper list in English (&quot;one and two&quot;, &quot;one, two, three, and four&quot;). This is used to help us make nicer error messages.</p> <h3>throw_exception( $class_name, %arguments_to_exception)</h3>
<p>Calls die with an object of Moose::Exception::$class_name, with %arguments_to_exception passed as arguments.</p> <h2>TODO</h2>
<p>Here is a list of possible functions to write</p>
<dl> 
<dt>discovering original method from modified method</dt> 
 
<dt>search for origin class of a method or attribute</dt> 

</dl> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
