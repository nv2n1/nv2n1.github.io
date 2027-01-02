---
title: "MooseX::Role::WithOverloading(3)"
name: "moosex-role-withoverloading"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-role-withoverloading/"
description: "MooseX::Role::WithOverloading – (DEPRECATED) Roles which support overloading"
---

<p>MooseX::Role::WithOverloading – (DEPRECATED) Roles which support overloading</p> <h2>VERSION</h2>
<p>version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyRole;
    use MooseX::Role::WithOverloading;
    use overload
        q{""}    =&gt; 'as_string',
        fallback =&gt; 1;
    has message =&gt; (
        is       =&gt; 'rw',
        isa      =&gt; 'Str',
    );
    sub as_string { shift-&gt;message }
    package MyClass;
    use Moose;
    use namespace::autoclean;
    with 'MyRole';
    package main;
    my $i = MyClass-&gt;new( message =&gt; 'foobar' );
    print $i; # Prints 'foobar'</code></pre><h2>DESCRIPTION</h2>
<p>MooseX::Role::WithOverloading allows you to write a Moose::Role which defines overloaded operators and allows those overload methods to be composed into the classes/roles/instances it's compiled to, where plain Moose::Roles would lose the overloading.</p>
<p>Starting with Moose version 2.1300, this module is no longer necessary, as the functionality is available already. In that case, &quot;use MooseX::Role::WithOverloading&quot; behaves identically to &quot;use Moose::Role&quot;.</p> <h2>DEPRECATION NOTICE</h2>
<p>This module is marked as deprecated, as starting with Moose version 2.1300, the functionality provided here is now built-in to Moose. You only need to use this module if you are using an older Moose (but please upgrade!).</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Role-WithOverloading&gt; (or bug-MooseX-Role-WithOverloading@rt.cpan.org &lt;mailto:bug-MooseX-Role-WithOverloading@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at irc://irc.perl.org/#moose.</p> <h2>AUTHORS</h2>
<ul> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Tomas Doran (t0m) &lt;t0m@state51.co.uk&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
