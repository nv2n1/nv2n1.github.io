---
title: "Mason::Component::Moose(3)"
name: "mason-component-moose"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-component-moose/"
description: "Mason::Component::Moose – Moose policies and exports for Mason components"
---

<p>Mason::Component::Moose – Moose policies and exports for Mason components</p> <h2>DESCRIPTION</h2>
<p>This module is automatically included in each generated Mason component class, and is equivalent to</p>

<pre>    use CLASS;
    use Moose;
    use MooseX::HasDefaults::RW;
    use Method::Signatures::Simple;
</pre> <h2>OVERRIDING</h2>
<p>To override the default behavior, subclass this class and specify it as &quot;base_component_moose_class&quot; to Mason::Interp.</p>
<p>For example, to use MooseX::StrictConstructor in every component:</p>

<pre>    package My::Mason::Component::Moose;
    use Moose::Exporter;
    use MooseX::StrictConstructor ();
    use base qw(Mason::Component::Moose);
    sub init_meta {
        my $class = shift;
        $class-&gt;SUPER::init_meta(@_);
        MooseX::StrictConstructor-&gt;init_meta(@_);
    }
    ...
    my $interp = Mason::Interp-&gt;new(..., base_component_moose_class =&gt; 'My::Mason::Component::Moose');
</pre> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
