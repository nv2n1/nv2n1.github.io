---
title: "Moose::Cookbook::Snack::Keywords(3)"
name: "moose-cookbook-snack-keywords"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-snack-keywords/"
description: "Moose::Cookbook::Snack::Keywords – Restricted \"keywords\" in Moose"
---

<p>Moose::Cookbook::Snack::Keywords – Restricted &quot;keywords&quot; in Moose</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>Moose exports a number of sugar functions in order to emulate Perl built-in keywords. These can cause clashes with other user-defined functions. This document provides a list of those keywords for easy reference.</p> <h3>The 'meta' keyword</h3>
<p>&quot;use Moose&quot; adds a method called &quot;meta&quot; to your class. If this conflicts with a method or function you are using, you can rename it, or prevent it from being installed entirely. To do this, pass the &quot;-meta_name&quot; option when you &quot;use Moose&quot;. For instance:</p>

<pre>  # install it under a different name
  use Moose -meta_name =&gt; 'moose_meta';
  # don't install it at all
  use Moose -meta_name =&gt; undef;
</pre> <h3>Moose Keywords</h3>
<p>If you are using Moose or Moose::Role it is best to avoid these keywords:</p>
<dl> 
<dt>extends</dt> 
 
<dt>with</dt> 
 
<dt>has</dt> 
 
<dt>before</dt> 
 
<dt>after</dt> 
 
<dt>around</dt> 
 
<dt>super</dt> 
 
<dt>override</dt> 
 
<dt>inner</dt> 
 
<dt>augment</dt> 
 
<dt>confess</dt> 
 
<dt>blessed</dt> 
 
<dt>meta</dt> 

</dl> <h3>Moose::Util::TypeConstraints Keywords</h3>
<p>If you are using Moose::Util::TypeConstraints it is best to avoid these keywords:</p>
<dl> 
<dt>type</dt> 
 
<dt>subtype</dt> 
 
<dt>class_type</dt> 
 
<dt>role_type</dt> 
 
<dt>maybe_type</dt> 
 
<dt>duck_type</dt> 
 
<dt>as</dt> 
 
<dt>where</dt> 
 
<dt>message</dt> 
 
<dt>inline_as</dt> 
 
<dt>coerce</dt> 
 
<dt>from</dt> 
 
<dt>via</dt> 
 
<dt>enum</dt> 
 
<dt>find_type_constraint</dt> 
 
<dt>register_type_constraint</dt> 

</dl> <h3>Avoiding collisions</h3>
<p><i>Turning off Moose</i></p>
<p>To remove the sugar functions Moose exports, just add &quot;no Moose&quot; at the bottom of your code:</p>

<pre>  package Thing;
  use Moose;
  # code here
  no Moose;
</pre>
<p>This will unexport the sugar functions that Moose originally exported. The same will also work for Moose::Role and Moose::Util::TypeConstraints.</p>
<p><i>Sub::Exporter features</i></p>
<p>Moose, Moose::Role and Moose::Util::TypeConstraints all use Sub::Exporter to handle all their exporting needs. This means that all the features that Sub::Exporter provides are also available to them.</p>
<p>For instance, with Sub::Exporter you can rename keywords, like so:</p>

<pre>  package LOL::Cat;
  use Moose 'has' =&gt; { -as =&gt; 'i_can_haz' };
  i_can_haz 'cheeseburger' =&gt; (
      is      =&gt; 'rw',
      trigger =&gt; sub { print &quot;NOM NOM&quot; }
  );
  LOL::Cat-&gt;new-&gt;cheeseburger('KTHNXBYE');
</pre>
<p>See the Sub::Exporter docs for more information.</p>
<p><i>namespace::autoclean and namespace::clean</i></p>
<p>You can also use namespace::autoclean to clean up your namespace. This will remove all imported functions from your namespace. Note that if you are importing functions that are intended to be used as methods (this includes overload, due to internal implementation details), it will remove these as well.</p>
<p>Another option is to use namespace::clean directly, but you must be careful not to remove &quot;meta&quot; when doing so:</p>

<pre>  package Foo;
  use Moose;
  use namespace::clean -except =&gt; 'meta';
  # ...
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>Moose</dt> 
 
<dt>Moose::Role</dt> 
 
<dt>Moose::Util::TypeConstraints</dt> 
 
<dt>Sub::Exporter</dt> 
 
<dt>namespace::autoclean</dt> 
 
<dt>namespace::clean</dt> 

</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
