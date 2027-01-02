---
title: "MooseX::MethodAttributes::Role::Meta::Role(3)"
name: "moosex-methodattributes-role-meta-role"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-methodattributes-role-meta-role/"
description: "MooseX::MethodAttributes::Role::Meta::Role – metarole role for storing code attributes"
---

<p>MooseX::MethodAttributes::Role::Meta::Role – metarole role for storing code attributes</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyRole;
    use MooseX::MethodAttributes::Role;
    sub foo : Bar Baz('corge') { ... }
    package MyClass
    use Moose;
    with 'MyRole';
    my $attrs = MyClass-&gt;meta-&gt;get_method('foo')-&gt;attributes; # ["Bar", "Baz('corge')"]</code></pre><h2>DESCRIPTION</h2>
<p>This module is a metaclass role which is applied by MooseX::MethodAttributes::Role, allowing you to add code attributes to methods in Moose roles.</p>
<p>These attributes can then be found by introspecting the role metaclass, and are automatically copied into any classes or roles that the role is composed onto.</p> <h2>METHODS</h2> <h3>initialize</h3>
<p>Ensures that the package containing the role methods does the MooseX::MethodAttributes::Role::AttrContainer role during initialisation, which in turn is responsible for capturing the method attributes on the class and registering them with the metaclass.</p> <h3>method_metaclass</h3>
<p>Wraps the normal method and ensures that the method metaclass performs the MooseX::MethodAttributes::Role::Meta::Method role, which allows you to introspect the attributes from the method objects returned by the MOP when querying the metaclass.</p> <h2>CAVEATS</h2>
<dl> 
<dt>•</dt> 
<dd>Currently roles with attributes cannot have methods excluded or aliased, and will in turn confer this property onto any roles they are composed onto.</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-MethodAttributes&gt; (or bug-MooseX-MethodAttributes@rt.cpan.org &lt;mailto:bug-MooseX-MethodAttributes@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
