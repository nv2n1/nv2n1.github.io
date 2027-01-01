---
title: "Moose::Cookbook::Legacy::Table_ClassMetaclass(3)"
name: "moose-cookbook-legacy-table_classmetaclass"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-legacy-table_classmetaclass/"
description: "Moose::Cookbook::Legacy::Table_ClassMetaclass – Adding a \"table\" attribute to the metaclass"
---

<p>Moose::Cookbook::Legacy::Table_ClassMetaclass – Adding a &quot;table&quot; attribute to the metaclass</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Meta::Class;
  use Moose;
  extends 'Moose::Meta::Class';
  has table =&gt; (
      is  =&gt; 'rw',
      isa =&gt; 'Str',
  );</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING: Subclassing metaclasses (as opposed to providing metaclass traits)</b> <b>is strongly discouraged. This recipe is provided solely for reference when</b> <b>encountering older code that does this.</b></p>
<p>In this recipe, we'll create a new metaclass which has a &quot;table&quot; attribute. This metaclass is for classes associated with a DBMS table, as one might do for an ORM.</p>
<p>In this example, the table name is just a string, but in a real ORM the table might be an object describing the table.</p> <h2>THE METACLASS</h2>
<p>This really is as simple as the recipe &quot;SYNOPSIS&quot; shows. The trick is getting your classes to use this metaclass, and providing some sort of sugar for declaring the table. This is covered in Moose::Cookbook::Extending::Recipe2, which shows how to make a module like &quot;Moose.pm&quot; itself, with sugar like has_table().</p> <h3>Using this Metaclass in Practice</h3>
<p>Accessing this new &quot;table&quot; attribute is quite simple. Given a class named &quot;MyApp::User&quot;, we could simply write the following:</p>

<pre>  my $table = MyApp::User-&gt;meta-&gt;table;
</pre>
<p>As long as &quot;MyApp::User&quot; has arranged to use &quot;MyApp::Meta::Class&quot; as its metaclass, this method call just works. If we want to be more careful, we can check the metaclass's class:</p>

<pre>  $table = MyApp::User-&gt;meta-&gt;table
      if MyApp::User-&gt;meta-&gt;isa('MyApp::Meta::Class');
</pre> <h2>CONCLUSION</h2>
<p>Creating custom metaclass is trivial. Using it is a little harder, and is covered in other recipes. We will also talk about applying traits to a class metaclass, which is a more flexible and cooperative implementation.</p> <h2>SEE ALSO</h2>
<p>Moose::Cookbook::Meta::Recipe5 - The &quot;table&quot; attribute implemented as a metaclass trait</p>
<p>Moose::Cookbook::Extending::Recipe2 - Acting like Moose.pm and providing sugar Moose-style</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
