---
title: "MooseX::POE::Meta::Trait::Instance(3)"
name: "moosex-poe-meta-trait-instance"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-poe-meta-trait-instance/"
description: "MooseX::POE::Meta::Trait::Instance – A Instance Metaclass for MooseX::POE"
---

<p>MooseX::POE::Meta::Trait::Instance – A Instance Metaclass for MooseX::POE</p> <h2>VERSION</h2>
<p>version 0.215</p> <h2>SYNOPSIS</h2>
<pre><code>    Moose::Util::MetaRole::apply_metaclass_roles(
      for_class =&gt; $for_class,
      metaclass_roles =&gt; [ 
        'MooseX::POE::Meta::Trait::Class' 
      ],
      instance_metaclass_roles =&gt; [
        'MooseX::POE::Meta::Trait::Instance',
      ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>A metaclass for MooseX::POE. This module is only of use to developers so there is no user documentation provided.</p> <h2>METHODS</h2> <h3>create_instance</h3> <h3>get_slot_value</h3> <h3>inline_slot_access</h3> <h3>is_slot_initialized</h3> <h3>set_slot_value</h3> <h3>weaken_slot_value</h3> <h3>get_session_id</h3>  <h2>AUTHORS</h2>
<ul> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Ash Berlin &lt;ash@cpan.org&gt;</li> <li>Chris Williams &lt;chris@bingosnet.co.uk&gt;</li> <li>Yuval (nothingmuch) Kogman</li> <li>Torsten Raudssus &lt;torsten@raudssus.de&gt; &lt;http://www.raudssus.de/&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Chris Prather, Ash Berlin, Chris Williams, Yuval Kogman, Torsten Raudssus.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
