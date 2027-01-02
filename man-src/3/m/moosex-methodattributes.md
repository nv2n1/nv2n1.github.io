---
title: "MooseX::MethodAttributes(3)"
name: "moosex-methodattributes"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-methodattributes/"
description: "MooseX::MethodAttributes – Code attribute introspection"
---

<p>MooseX::MethodAttributes – Code attribute introspection</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyClass;
    use Moose;
    use MooseX::MethodAttributes;
    sub foo : Bar Baz('corge') { ... }
    my $attrs = MyClass-&gt;meta-&gt;get_method('foo')-&gt;attributes; # ["Bar", "Baz('corge')"]</code></pre><h2>DESCRIPTION</h2>
<p>This module allows code attributes of methods to be introspected using Moose meta method objects.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-MethodAttributes&gt; (or bug-MooseX-MethodAttributes@rt.cpan.org &lt;mailto:bug-MooseX-MethodAttributes@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Marcus Ramberg &lt;marcus@nordaaker.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Peter E Karman &lt;pek@dewpoint.msi.umn.edu&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
