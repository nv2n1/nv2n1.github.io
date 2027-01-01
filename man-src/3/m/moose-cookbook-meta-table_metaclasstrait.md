---
title: "Moose::Cookbook::Meta::Table_MetaclassTrait(3)"
name: "moose-cookbook-meta-table_metaclasstrait"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-meta-table_metaclasstrait/"
description: "Moose::Cookbook::Meta::Table_MetaclassTrait – Adding a \"table\" attribute as a metaclass trait"
---

<p>Moose::Cookbook::Meta::Table_MetaclassTrait – Adding a &quot;table&quot; attribute as a metaclass trait</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  # in lib/MyApp/Meta/Class/Trait/HasTable.pm
  package MyApp::Meta::Class::Trait::HasTable;
  use Moose::Role;
  Moose::Util::meta_class_alias('HasTable');
  has table =&gt; (
      is  =&gt; 'rw',
      isa =&gt; 'Str',
  );
  # in lib/MyApp/User.pm
  package MyApp::User;
  use Moose -traits =&gt; 'HasTable';
  __PACKAGE__-&gt;meta-&gt;table('User');</code></pre><h2>DESCRIPTION</h2>
<p>In this recipe, we'll create a class metaclass trait which has a &quot;table&quot; attribute. This trait is for classes associated with a DBMS table, as one might do for an ORM.</p>
<p>In this example, the table name is just a string, but in a real ORM the table might be an object describing the table.</p> <h2>THE METACLASS TRAIT</h2>
<p>This really is as simple as the recipe &quot;SYNOPSIS&quot; shows. The trick is getting your classes to use this metaclass, and providing some sort of sugar for declaring the table. This is covered in Moose::Cookbook::Extending::Debugging_BaseClassRole, which shows how to make a module like &quot;Moose.pm&quot; itself, with sugar like has_table().</p> <h3>Using this Metaclass Trait in Practice</h3>
<p>Accessing this new &quot;table&quot; attribute is quite simple. Given a class named &quot;MyApp::User&quot;, we could simply write the following:</p>

<pre>  my $table = MyApp::User-&gt;meta-&gt;table;
</pre>
<p>As long as &quot;MyApp::User&quot; has arranged to apply the &quot;MyApp::Meta::Class::Trait::HasTable&quot; to its metaclass, this method call just works. If we want to be more careful, we can check that the class metaclass object has a &quot;table&quot; method:</p>

<pre>  $table = MyApp::User-&gt;meta-&gt;table
      if MyApp::User-&gt;meta-&gt;can('table');
</pre>
<p>In theory, this is not entirely correct, since the metaclass might be getting its &quot;table&quot; method from a <i>different</i> trait. In practice, you are unlikely to encounter this sort of problem.</p> <h2>RECIPE CAVEAT</h2>
<p>This recipe doesn't work when you paste it all into a single file. This is because the &quot;use Moose -traits =&gt; 'HasTable';&quot; line ends up being executed before the &quot;table&quot; attribute is defined.</p>
<p>When the two packages are separate files, this just works.</p> <h2>SEE ALSO</h2>
<p>Moose::Cookbook::Meta::Labeled_AttributeTrait - Labels implemented via attribute traits =pod</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
