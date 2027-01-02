---
title: "MooseX::Singleton::Role::Meta::Class(3)"
name: "moosex-singleton-role-meta-class"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-singleton-role-meta-class/"
description: "MooseX::Singleton::Role::Meta::Class – Metaclass role for MooseX::Singleton"
---

<p>MooseX::Singleton::Role::Meta::Class – Metaclass role for MooseX::Singleton</p> <h2>VERSION</h2>
<p>version 0.30</p> <h2>DESCRIPTION</h2>
<p>This metaclass role makes sure that there is only ever one instance of an object for a singleton class. The first call to &quot;construct_instance&quot; is run normally (and then cached). Subsequent calls will return the cached version.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Singleton&gt; (or bug-MooseX-Singleton@rt.cpan.org &lt;mailto:bug-MooseX-Singleton@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore &lt;code@sartak.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
