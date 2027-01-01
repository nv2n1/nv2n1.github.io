---
title: "Moose::Cookbook::Legacy::Debugging_BaseClassReplacement(3)"
name: "moose-cookbook-legacy-debugging_baseclassreplacement"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-legacy-debugging_baseclassreplacement/"
description: "Moose::Cookbook::Legacy::Debugging_BaseClassReplacement – Providing an alternate base object class"
---

<p>Moose::Cookbook::Legacy::Debugging_BaseClassReplacement – Providing an alternate base object class</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Base;
  use Moose;
  extends 'Moose::Object';
  before 'new' =&gt; sub { warn "Making a new " . $_[0] };
  no Moose;
  package MyApp::UseMyBase;
  use Moose ();
  use Moose::Exporter;
  Moose::Exporter-&gt;setup_import_methods( also =&gt; 'Moose' );
  sub init_meta {
      shift;
      return Moose-&gt;init_meta( @_, base_class =&gt; 'MyApp::Base' );
  }</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING: Replacing the base class entirely, as opposed to applying roles to</b> <b>the base class, is strongly discouraged. This recipe is provided solely for</b> <b>reference when encountering older code that does this.</b></p>
<p>A common extension is to provide an alternate base class. One way to do that is to make a &quot;MyApp::Base&quot; and add &quot;extends 'MyApp::Base'&quot; to every class in your application. That's pretty tedious. Instead, you can create a Moose-alike module that sets the base object class to &quot;MyApp::Base&quot; for you.</p>
<p>Then, instead of writing &quot;use Moose&quot; you can write &quot;use MyApp::UseMyBase&quot;.</p>
<p>In this particular example, our base class issues some debugging output every time a new object is created, but you can think of some more interesting things to do with your own base class.</p>
<p>This uses the magic of Moose::Exporter. When we call &quot;Moose::Exporter-&gt;setup_import_methods( also =&gt; 'Moose' )&quot; it builds &quot;import&quot; and &quot;unimport&quot; methods for you. The &quot;also =&gt; 'Moose'&quot; bit says that we want to export everything that Moose does.</p>
<p>The &quot;import&quot; method that gets created will call our &quot;init_meta&quot; method, passing it &quot;for_caller =&gt; $caller&quot; as its arguments. The $caller is set to the class that actually imported us in the first place.</p>
<p>See the Moose::Exporter docs for more details on its API.</p> <h2>USING MyApp::UseMyBase</h2>
<p>To actually use our new base class, we simply use &quot;MyApp::UseMyBase&quot; <i>instead</i> of &quot;Moose&quot;. We get all the Moose sugar plus our new base class.</p>

<pre>  package Foo;
  use MyApp::UseMyBase;
  has 'size' =&gt; ( is =&gt; 'rw' );
  no MyApp::UseMyBase;
</pre> <h2>CONCLUSION</h2>
<p>This is an awful lot of magic for a simple base class. You will often want to combine a metaclass trait with a base class extension, and that's when this technique is useful.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
