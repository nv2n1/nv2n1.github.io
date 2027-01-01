---
title: "MooseX::Role::Parameterized::Meta::Trait::Parameterized(3)"
name: "moosex-role-parameterized-meta-trait-parameterized"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-role-parameterized-meta-trait-parameterized/"
description: "MooseX::Role::Parameterized::Meta::Trait::Parameterized – trait for parameterized roles"
---

<p>MooseX::Role::Parameterized::Meta::Trait::Parameterized – trait for parameterized roles</p> <h2>VERSION</h2>
<p>version 1.11</p> <h2>DESCRIPTION</h2>
<p>This is the trait for parameterized roles; that is, parameterizable roles with their parameters bound. All this actually provides is a place to store the MooseX::Role::Parameterized::Parameters object as well as the MooseX::Role::Parameterized::Meta::Role::Parameterizable object that generated this role object.</p> <h2>ATTRIBUTES</h2> <h3>genitor</h3>
<p>Returns the MooseX::Role::Parameterized::Meta::Role::Parameterizable metaobject that generated this role.</p> <h3>parameters</h3>
<p>Returns the MooseX::Role::Parameterized::Parameters object that represents the specific parameter values for this parameterized role.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Role-Parameterized&gt; (or bug-MooseX-Role-Parameterized@rt.cpan.org &lt;mailto:bug-MooseX-Role-Parameterized@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore &lt;code@sartak.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
