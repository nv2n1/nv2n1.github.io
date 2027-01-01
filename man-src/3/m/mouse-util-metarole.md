---
title: "Mouse::Util::MetaRole(3)"
name: "mouse-util-metarole"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mouse-util-metarole/"
description: "Mouse::Util::MetaRole – Apply roles to any metaclass, as well as the object base class"
---

<p>Mouse::Util::MetaRole – Apply roles to any metaclass, as well as the object base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Mouse;
  use Mouse ();
  use Mouse::Exporter;
  use Mouse::Util::MetaRole;
  use MyApp::Role::Meta::Class;
  use MyApp::Role::Meta::Method::Constructor;
  use MyApp::Role::Object;
  Mouse::Exporter-&gt;setup_import_methods( also =&gt; 'Mouse' );
  sub init_meta {
      shift;
      my %args = @_;
      Mouse-&gt;init_meta(%args);
      Mouse::Util::MetaRole::apply_metaroles(
          for             =&gt; $args{for_class},
          class_metaroles =&gt; {
              class       =&gt; ['MyApp::Role::Meta::Class'],
              constructor =&gt; ['MyApp::Role::Meta::Method::Constructor'],
          },
      );
      Mouse::Util::MetaRole::apply_base_class_roles(
          for   =&gt; $args{for_class},
          roles =&gt; ['MyApp::Role::Object'],
      );
      return $args{for_class}-&gt;meta();
  }</code></pre><h2>DESCRIPTION</h2>
<p>This utility module is designed to help authors of Mouse extensions write extensions that are able to cooperate with other Mouse extensions. To do this, you must write your extensions as roles, which can then be dynamically applied to the caller's metaclasses.</p>
<p>This module makes sure to preserve any existing superclasses and roles already set for the meta objects, which means that any number of extensions can apply roles in any order.</p> <h2>USAGE</h2>
<p><b>It is very important that you only call this module's functions when</b> <b>your module is imported by the caller</b>. The process of applying roles to the metaclass reinitializes the metaclass object, which wipes out any existing attributes already defined. However, as long as you do this when your module is imported, the caller should not have any attributes defined yet.</p>
<p>The easiest way to ensure that this happens is to use Mouse::Exporter, which can generate the appropriate &quot;init_meta&quot; method for you, and make sure it is called when imported.</p> <h2>FUNCTIONS</h2>
<p>This module provides two functions.</p> <h3>apply_metaroles( ... )</h3>
<p>This function will apply roles to one or more metaclasses for the specified class. It accepts the following parameters:</p>
<ul> <li>for =&gt; $name <p>This specifies the class or for which to alter the meta classes. This can be a package name, or an appropriate meta-object (a Mouse::Meta::Class or Mouse::Meta::Role).</p> </li> <li>class_metaroles =&gt; \%roles <p>This is a hash reference specifying which metaroles will be applied to the class metaclass and its contained metaclasses and helper classes.</p> <p>Each key should in turn point to an array reference of role names.</p> <p>It accepts the following keys:</p> </li>
</ul> <dl> 
<dt>class</dt> 
 
<dt>attribute</dt> 
 
<dt>method</dt> 
 
<dt>constructor</dt> 
 
<dt>destructor</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>role_metaroles =&gt; \%roles <p>This is a hash reference specifying which metaroles will be applied to the role metaclass and its contained metaclasses and helper classes.</p> <p>It accepts the following keys:</p> </dd>
</dl> <dl> 
<dt>role</dt> 
 
<dt>method</dt> 

</dl>  <h3>apply_base_class_roles( for =&gt; $class, roles =&gt; \@roles )</h3>
<p>This function will apply the specified roles to the object's base class.</p> <h2>SEE ALSO</h2>
<p>Moose::Util::MetaRole</p>
