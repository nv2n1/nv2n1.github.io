---
title: "MooseX::Meta::TypeConstraint::Structured(3)"
name: "moosex-meta-typeconstraint-structured"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-meta-typeconstraint-structured/"
description: "MooseX::Meta::TypeConstraint::Structured – Structured type constraints"
---

<p>MooseX::Meta::TypeConstraint::Structured – Structured type constraints</p> <h2>VERSION</h2>
<p>version 0.36</p> <h2>DESCRIPTION</h2>
<p>A structure is a set of Moose::Meta::TypeConstraint that are 'aggregated' in such a way as that they are all applied to an incoming list of arguments. The idea here is that a Type Constraint could be something like, &quot;An &quot;Int&quot; followed by an &quot;Int&quot; and then a &quot;Str&quot;&quot; and that this could be done so with a declaration like:</p>

<pre>    Tuple[Int,Int,Str]; ## Example syntax
</pre>
<p>So a structure is a list of type constraints (the &quot;Int,Int,Str&quot; in the above example) which are intended to function together.</p> <h2>ATTRIBUTES</h2> <h3>type_constraints</h3>
<p>A list of Moose::Meta::TypeConstraint objects.</p> <h3>constraint_generator</h3> <h2>METHODS</h2> <h3>validate</h3>
<p>Messing with validate so that we can support nicer error messages.</p> <h3>generate_constraint_for ($type_constraints)</h3>
<p>Given some type constraints, use them to generate validation rules for an ref of values (to be passed at check time)</p> <h3>parameterize (@type_constraints)</h3>
<p>Given a ref of type constraints, create a structured type.</p> <h3>__infer_constraint_generator</h3> <h3>compile_type_constraint</h3>
<p>hook into compile_type_constraint so we can set the correct validation rules.</p> <h3>create_child_type</h3>
<p>modifier to make sure we get the constraint_generator</p> <h3>is_a_type_of</h3> <h3>is_subtype_of</h3> <h3>equals</h3>
<p>Override the base class behavior.</p> <h3>type_constraints_equals</h3>
<p>Checks to see if the internal type constraints are equal.</p> <h3>get_message</h3>
<p>Give you a better peek into what's causing the error. For now we stringify the incoming deep value with Devel::PartialDump and pass that on to either your custom error message or the default one. In the future we'll try to provide a more complete stack trace of the actual offending elements</p>
<p>A subref or closure that contains the way we validate incoming values against a set of type constraints.</p>
<p>This returns a CODEREF which generates a suitable constraint generator. Not user servicable, you'll never call this directly.</p> <h2>SEE ALSO</h2>
<p>The following modules or resources may be of interest.</p>
<p>Moose, Moose::Meta::TypeConstraint</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types-Structured&gt; (or bug-MooseX-Types-Structured@rt.cpan.org &lt;mailto:bug-MooseX-Types-Structured@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>John Napiorkowski &lt;jjnapiork@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Tomas (t0m) Doran &lt;bobtfish@bobtfish.net&gt;</li> <li>Robert Sedlacek &lt;rs@474.at&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by John Napiorkowski.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
