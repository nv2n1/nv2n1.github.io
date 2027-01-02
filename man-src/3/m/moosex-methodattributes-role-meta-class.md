---
title: "MooseX::MethodAttributes::Role::Meta::Class(3)"
name: "moosex-methodattributes-role-meta-class"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-methodattributes-role-meta-class/"
description: "MooseX::MethodAttributes::Role::Meta::Class – metaclass role for storing code attributes"
---

<p>MooseX::MethodAttributes::Role::Meta::Class – metaclass role for storing code attributes</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>METHODS</h2> <h3>get_method_with_attributes_list</h3>
<p>Gets the list of meta methods for local methods of this class that have attributes in the order they have been registered.</p> <h3>get_all_methods_with_attributes</h3>
<p>Gets the list of meta methods of local and inherited methods of this class, that have attributes. Base class methods come before subclass methods. Methods of one class have the order they have been declared in.</p> <h3>get_nearest_methods_with_attributes</h3>
<p>The same as get_all_methods_with_attributes, except that methods from parent classes are not included if there is an attribute-less method in a child class.</p>
<p>For example, given:</p>

<pre>    package BaseClass;
    sub foo : Attr {}
    sub bar : Attr {}
    package SubClass;
    use base qw/BaseClass/;
    sub foo {}
    after bar =&gt; sub {}
</pre>
<p>&quot;SubClass-&gt;meta-&gt;get_all_methods_with_attributes&quot; will return &quot;BaseClass-&gt;meta-&gt;get_method('foo')&quot; for the above example, but this method will not, and will return the wrapped bar method, whereas &quot;get_all_methods_with_attributes&quot; will return the original method.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-MethodAttributes&gt; (or bug-MooseX-MethodAttributes@rt.cpan.org &lt;mailto:bug-MooseX-MethodAttributes@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
