---
title: "MooseX::Types::TypeDecorator(3)"
name: "moosex-types-typedecorator"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-typedecorator/"
description: "MooseX::Types::TypeDecorator – Wraps Moose::Meta::TypeConstraint objects with added features"
---

<p>MooseX::Types::TypeDecorator – Wraps Moose::Meta::TypeConstraint objects with added features</p> <h2>VERSION</h2>
<p>version 0.51</p> <h2>DESCRIPTION</h2>
<p>This is a decorator object that contains an underlying type constraint. We use this to control access to the type constraint and to add some features.</p> <h2>METHODS</h2>
<p>This class defines the following methods.</p> <h3>new</h3>
<p>Old school instantiation</p> <h3>__type_constraint ($type_constraint)</h3>
<p>Set/Get the type_constraint.</p> <h3>&quot;isa&quot;</h3>
<p>handle &quot;$self-&gt;isa&quot; since &quot;AUTOLOAD&quot; can't - this tries both the type constraint, and for a class type, the class.</p> <h3>can</h3>
<p>handle $self-&gt;can since AUTOLOAD can't.</p> <h3>_throw_error</h3>
<p>properly delegate error messages</p> <h3>DESTROY</h3>
<p>We might need it later</p> <h3>AUTOLOAD</h3>
<p>Delegate to the decorator target, unless this is a class type, in which case it will try to delegate to the type object, then if that fails try the class. The method 'new' is special cased to only be permitted on the class; if there is no class, or it does not provide a new method, an exception will be thrown.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types&gt; (or bug-MooseX-Types@rt.cpan.org &lt;mailto:bug-MooseX-Types@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Robert &quot;phaylon&quot; Sedlacek &lt;rs@474.at&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Robert &quot;phaylon&quot; Sedlacek.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
