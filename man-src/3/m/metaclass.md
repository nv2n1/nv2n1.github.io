---
title: "metaclass(3)"
name: "metaclass"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metaclass/"
description: "metaclass – a pragma for installing and using Class::MOP metaclasses"
---

<p>metaclass – a pragma for installing and using Class::MOP metaclasses</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  # use Class::MOP::Class
  use metaclass;
  # ... or use a custom metaclass
  use metaclass 'MyMetaClass';
  # ... or use a custom metaclass
  # and custom attribute and method
  # metaclasses
  use metaclass 'MyMetaClass' =&gt; (
      'attribute_metaclass' =&gt; 'MyAttributeMetaClass',
      'method_metaclass'    =&gt; 'MyMethodMetaClass',
  );
  # ... or just specify custom attribute
  # and method classes, and Class::MOP::Class
  # is the assumed metaclass
  use metaclass (
      'attribute_metaclass' =&gt; 'MyAttributeMetaClass',
      'method_metaclass'    =&gt; 'MyMethodMetaClass',
  );
  # if we'd rather not install a 'meta' method, we can do this
  use metaclass meta_name =&gt; undef;
  # or if we'd like it to have a different name,
  use metaclass meta_name =&gt; 'my_meta';</code></pre><h2>DESCRIPTION</h2>
<p>This is a pragma to make it easier to use a specific metaclass and a set of custom attribute and method metaclasses. It also installs a &quot;meta&quot; method to your class as well, unless &quot;undef&quot; is passed to the &quot;meta_name&quot; option.</p>
<p>Note that if you are using Moose, you most likely do <b>not</b> want to be using this - look into Moose::Util::MetaRole instead.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
