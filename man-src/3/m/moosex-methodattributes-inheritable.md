---
title: "MooseX::MethodAttributes::Inheritable(3)"
name: "moosex-methodattributes-inheritable"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-methodattributes-inheritable/"
description: "MooseX::MethodAttributes::Inheritable – inheritable code attribute introspection"
---

<p>MooseX::MethodAttributes::Inheritable – inheritable code attribute introspection</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>SYNOPSIS</h2>
<pre><code>    package BaseClass;
    use base qw/MooseX::MethodAttributes::Inheritable/;
    package SubClass;
    use base qw/BaseClass/;
    sub foo : Bar {}
    my $attrs = SubClass-&gt;meta-&gt;get_method('foo')-&gt;attributes; # ["Bar"]</code></pre><h2>DESCRIPTION</h2>
<p>This module does the same as &quot;MooseX::MethodAttributes&quot;, except that classes inheriting from other classes using it don't need to do anything special to get their code attributes captured.</p>
<p>Note that instead of inheriting from this module, you can instead simply compose (&quot;with&quot;) the MooseX::MethodAttributes::Role::AttrContainer::Inheritable role.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-MethodAttributes&gt; (or bug-MooseX-MethodAttributes@rt.cpan.org &lt;mailto:bug-MooseX-MethodAttributes@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
