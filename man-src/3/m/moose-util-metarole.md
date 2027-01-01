---
title: "Moose::Util::MetaRole(3)"
name: "moose-util-metarole"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-util-metarole/"
description: "Moose::Util::MetaRole – Apply roles to any metaclass, as well as the object base class"
---

<p>Moose::Util::MetaRole – Apply roles to any metaclass, as well as the object base class</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Moose;
  use Moose ();
  use Moose::Exporter;
  use Moose::Util::MetaRole;
  use MyApp::Role::Meta::Class;
  use MyApp::Role::Meta::Method::Constructor;
  use MyApp::Role::Object;
  Moose::Exporter-&gt;setup_import_methods( also =&gt; 'Moose' );
  sub init_meta {
      shift;
      my %args = @_;
      Moose-&gt;init_meta(%args);
      Moose::Util::MetaRole::apply_metaroles(
          for             =&gt; $args{for_class},
          class_metaroles =&gt; {
              class       =&gt; ['MyApp::Role::Meta::Class'],
              constructor =&gt; ['MyApp::Role::Meta::Method::Constructor'],
          },
      );
      Moose::Util::MetaRole::apply_base_class_roles(
          for   =&gt; $args{for_class},
          roles =&gt; ['MyApp::Role::Object'],
      );
      return $args{for_class}-&gt;meta();
  }</code></pre><h2>DESCRIPTION</h2>
<p>This utility module is designed to help authors of Moose extensions write extensions that are able to cooperate with other Moose extensions. To do this, you must write your extensions as roles, which can then be dynamically applied to the caller's metaclasses.</p>
<p>This module makes sure to preserve any existing superclasses and roles already set for the meta objects, which means that any number of extensions can apply roles in any order.</p> <h2>USAGE</h2>
<p>The easiest way to use this module is through Moose::Exporter, which can generate the appropriate &quot;init_meta&quot; method for you, and make sure it is called when imported.</p> <h2>FUNCTIONS</h2>
<p>This module provides two functions.</p> <h3>apply_metaroles( ... )</h3>
<p>This function will apply roles to one or more metaclasses for the specified class. It will return a new metaclass object for the class or role passed in the &quot;for&quot; parameter.</p>
<p>It accepts the following parameters:</p>
<ul> <li>for =&gt; $name <p>This specifies the class for which to alter the meta classes. This can be a package name, or an appropriate meta-object (a Moose::Meta::Class or Moose::Meta::Role).</p> </li> <li>class_metaroles =&gt; \%roles <p>This is a hash reference specifying which metaroles will be applied to the class metaclass and its contained metaclasses and helper classes.</p> <p>Each key should in turn point to an array reference of role names.</p> <p>It accepts the following keys:</p> </li>
</ul> <dl> 
<dt>class</dt> 
 
<dt>attribute</dt> 
 
<dt>method</dt> 
 
<dt>wrapped_method</dt> 
 
<dt>instance</dt> 
 
<dt>constructor</dt> 
 
<dt>destructor</dt> 
 
<dt>error</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>role_metaroles =&gt; \%roles <p>This is a hash reference specifying which metaroles will be applied to the role metaclass and its contained metaclasses and helper classes.</p> <p>It accepts the following keys:</p> </dd>
</dl> <dl> 
<dt>role</dt> 
 
<dt>attribute</dt> 
 
<dt>method</dt> 
 
<dt>required_method</dt> 
 
<dt>conflicting_method</dt> 
 
<dt>application_to_class</dt> 
 
<dt>application_to_role</dt> 
 
<dt>application_to_instance</dt> 
 
<dt>application_role_summation</dt> 
 
<dt>applied_attribute</dt> 

</dl>  <h3>apply_base_class_roles( for =&gt; $class, roles =&gt; \@roles )</h3>
<p>This function will apply the specified roles to the object's base class.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
