---
title: "Class::C3::Componentised(3)"
name: "class-c3-componentised"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-c3-componentised/"
description: "Class::C3::Componentised – Load mix-ins or components to your C3-based class"
---

<p>Class::C3::Componentised – Load mix-ins or components to your C3-based class</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyModule;
  use strict;
  use warnings;
  use base 'Class::C3::Componentised';
  sub component_base_class { "MyModule::Component" }
  package main;
  MyModule-&gt;load_components( qw/Foo Bar/ );
  # Will load MyModule::Component::Foo and MyModule::Component::Bar</code></pre><h2>DESCRIPTION</h2>
<p>This will inject base classes to your module using the Class::C3 method resolution order.</p>
<p>Please note: these are not plugins that can take precedence over methods declared in MyModule. If you want something like that, consider MooseX::Object::Pluggable.</p> <h2>METHODS</h2> <h3>load_components( @comps )</h3>
<p>Loads the given components into the current module. If a module begins with a &quot;+&quot; character, it is taken to be a fully qualified class name, otherwise &quot;$class-&gt;component_base_class&quot; is prepended to it.</p>
<p>Calling this will call &quot;Class::C3::reinitialize&quot;.</p> <h3>load_own_components( @comps )</h3>
<p>Similar to load_components, but assumes every class is &quot;$class::$comp&quot;.</p> <h3>load_optional_components</h3>
<p>As load_components, but will silently ignore any components that cannot be found.</p> <h3>ensure_class_loaded</h3>
<p>Given a class name, tests to see if it is already loaded or otherwise defined. If it is not yet loaded, the package is require'd, and an exception is thrown if the class is still not loaded.</p>

<pre> BUG: For some reason, packages with syntax errors are added to %INC on
      require
</pre> <h3>ensure_class_found</h3>
<p>Returns true if the specified class is installed or already loaded, false otherwise.</p> <h3>inject_base</h3>
<p>Does the actual magic of adjusting @ISA on the target module.</p> <h3>load_optional_class</h3>
<p>Returns a true value if the specified class is installed and loaded successfully, throws an exception if the class is found but not loaded successfully, and false if the class is not installed</p> <h2>AUTHORS</h2>
<p>Matt S. Trout and the DBIx::Class team</p>
<p>Pulled out into separate module by Ash Berlin &quot;&lt;ash@cpan.org&gt;&quot;</p>
<p>Optimizations and overall bolt-tightening by Peter &quot;ribasushi&quot; Rabbitson &quot;&lt;ribasushi@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006 - 2011 the Class::C3::Componentised &quot;AUTHORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
