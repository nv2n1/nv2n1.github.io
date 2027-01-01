---
title: "MooseX::Aliases::Meta::Trait::Attribute(3)"
name: "moosex-aliases-meta-trait-attribute"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-aliases-meta-trait-attribute/"
description: "MooseX::Aliases::Meta::Trait::Attribute – attribute metaclass trait for MooseX::Aliases"
---

<p>MooseX::Aliases::Meta::Trait::Attribute – attribute metaclass trait for MooseX::Aliases</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Role;
    use Moose::Role;
    use MooseX::Aliases;
    has this =&gt; (
        isa   =&gt; 'Str',
        is    =&gt; 'rw',
        alias =&gt; 'that',
    );</code></pre><h2>DESCRIPTION</h2>
<p>This trait adds the &quot;alias&quot; option to attribute creation. It is automatically applied to all attributes when &quot;use MooseX::Aliases;&quot; is run.</p> <h2>AUTHORS</h2>
<ul> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Justin Hunter &lt;justin.d.hunter@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Jesse Luehrs.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
