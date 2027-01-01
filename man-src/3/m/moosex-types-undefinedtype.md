---
title: "MooseX::Types::UndefinedType(3)"
name: "moosex-types-undefinedtype"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-undefinedtype/"
description: "MooseX::Types::UndefinedType – a fallback type for when a type cannot be found"
---

<p>MooseX::Types::UndefinedType – a fallback type for when a type cannot be found</p> <h2>VERSION</h2>
<p>version 0.51</p> <h2>DESCRIPTION</h2>
<p>Whenever a type handle function (e.g. Int() can't find a type constraint under its full name, it assumes it has not yet been defined. It will then return an instance of this class, handling only stringification, name and possible identification of undefined types.</p>
<p>Later, when you try to use the Undefined Type Constraint, autovivification will be attempted.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Takes a full type name as argument and returns an instance of this class.</p> <h3>name</h3>
<p>Returns the stored type name.</p> <h3>__autovivify</h3>
<p>Try to see if the type constraint has yet been defined and if so create it.</p> <h3>can_be_inlined</h3>
<p>Make sure that if a type hasn't been defined yet when Moose wants to inline it, we don't allow inlining.</p> <h3>AUTOLOAD</h3>
<p>Try to autovivify and delegate</p> <h3>DESTROY</h3>
<p>Moose::Meta::TypeConstraint::Parameterizable complains if this isn't here. TODO to find out why.</p> <h2>SEE ALSO</h2>
<p>MooseX::Types::Moose, Moose::Util::TypeConstraints, Moose::Meta::TypeConstraint, Carp::Clan</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types&gt; (or bug-MooseX-Types@rt.cpan.org &lt;mailto:bug-MooseX-Types@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Robert &quot;phaylon&quot; Sedlacek &lt;rs@474.at&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Robert &quot;phaylon&quot; Sedlacek.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
