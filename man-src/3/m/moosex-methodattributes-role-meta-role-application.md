---
title: "MooseX::MethodAttributes::Role::Meta::Role::Application(3)"
name: "moosex-methodattributes-role-meta-role-application"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-methodattributes-role-meta-role-application/"
description: "MooseX::MethodAttributes::Role::Meta::Role::Application – generic role for applying a role with method attributes to something"
---

<p>MooseX::MethodAttributes::Role::Meta::Role::Application – generic role for applying a role with method attributes to something</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>METHODS</h2> <h3>apply</h3>
<p>The apply method is wrapped to ensure that the correct metaclasses to hold and propagate method attribute data are present on the target for role application, delegates to the original method to actually apply the role, then ensures that any attributes from the role are copied to the target class.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-MethodAttributes&gt; (or bug-MooseX-MethodAttributes@rt.cpan.org &lt;mailto:bug-MooseX-MethodAttributes@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
