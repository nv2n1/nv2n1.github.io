---
title: "Moose::Role(3)"
name: "moose-role"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-role/"
description: "Moose::Role – The Moose Role"
---

<p>Moose::Role – The Moose Role</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package Eq;
  use Moose::Role; # automatically turns on strict and warnings
  requires 'equal';
  sub no_equal {
      my ($self, $other) = @_;
      !$self-&gt;equal($other);
  }
  # ... then in your classes
  package Currency;
  use Moose; # automatically turns on strict and warnings
  with 'Eq';
  sub equal {
      my ($self, $other) = @_;
      $self-&gt;as_float == $other-&gt;as_float;
  }
  # ... and also
  package Comparator;
  use Moose;
  has compare_to =&gt; (
      is      =&gt; 'ro',
      does    =&gt; 'Eq',
      handles =&gt; 'Eq',
  );
  # ... which allows
  my $currency1 = Currency-&gt;new(...);
  my $currency2 = Currency-&gt;new(...);
  Comparator-&gt;new(compare_to =&gt; $currency1)-&gt;equal($currency2);</code></pre><h2>DESCRIPTION</h2>
<p>The concept of roles is documented in Moose::Manual::Roles. This document serves as API documentation.</p> <h2>EXPORTED FUNCTIONS</h2>
<p>Moose::Role currently supports all of the functions that Moose exports, but differs slightly in how some items are handled (see &quot;CAVEATS&quot; below for details).</p>
<p>Moose::Role also offers two role-specific keyword exports:</p> <h3>requires (@method_names)</h3>
<p>Roles can require that certain methods are implemented by any class which &quot;does&quot; the role.</p>
<p>Note that attribute accessors also count as methods for the purposes of satisfying the requirements of a role.</p> <h3>excludes (@role_names)</h3>
<p>Roles can &quot;exclude&quot; other roles, in effect saying &quot;I can never be combined with these @role_names&quot;. This is a feature which should not be used lightly.</p> <h3>no Moose::Role</h3>
<p>Moose::Role offers a way to remove the keywords it exports, through the &quot;unimport&quot; method. You simply have to say &quot;no Moose::Role&quot; at the bottom of your code for this to work.</p> <h2>METACLASS</h2>
<p>When you use Moose::Role, you can specify traits which will be applied to your role metaclass:</p>

<pre>    use Moose::Role -traits =&gt; 'My::Trait';
</pre>
<p>This is very similar to the attribute traits feature. When you do this, your class's &quot;meta&quot; object will have the specified traits applied to it. See &quot;Metaclass and Trait Name Resolution&quot; in Moose for more details.</p>
<p>All role metaclasses (note, not the role itself) extend Moose::Meta::Role. You can test if a package is a role or not using &quot;is_role&quot; in Moose::Util.</p> <h2>APPLYING ROLES</h2>
<p>In addition to being applied to a class using the 'with' syntax (see Moose::Manual::Roles) and using the Moose::Util 'apply_all_roles' method, roles may also be applied to an instance of a class using Moose::Util 'apply_all_roles' or the role's metaclass:</p>

<pre>   MyApp::Test::SomeRole-&gt;meta-&gt;apply( $instance );
</pre>
<p>Doing this creates a new, mutable, anonymous subclass, applies the role to that, and reblesses. In a debugger, for example, you will see class names of the form &quot; Moose::Meta::Class::__ANON__::SERIAL::6 &quot;, which means that doing a 'ref' on your instance may not return what you expect. See Moose::Object for 'DOES'.</p>
<p>Additional params may be added to the new instance by providing 'rebless_params'. See Moose::Meta::Role::Application::ToInstance.</p> <h2>CAVEATS</h2>
<p>Role support has only a few caveats:</p>
<ul> <li>Roles cannot use the &quot;extends&quot; keyword; it will throw an exception for now. The same is true of the &quot;augment&quot; and &quot;inner&quot; keywords (not sure those really make sense for roles). All other Moose keywords will be <i>deferred</i> so that they can be applied to the consuming class.</li> <li>Role composition does its best to <b>not</b> be order-sensitive when it comes to conflict resolution and requirements detection. However, it is order-sensitive when it comes to method modifiers. All before/around/after modifiers are included whenever a role is composed into a class, and then applied in the order in which the roles are used. This also means that there is no conflict for before/around/after modifiers. <p>In most cases, this will be a non-issue; however, it is something to keep in mind when using method modifiers in a role. You should never assume any ordering.</p> </li>
</ul> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
