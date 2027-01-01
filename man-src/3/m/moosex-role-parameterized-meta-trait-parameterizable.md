---
title: "MooseX::Role::Parameterized::Meta::Trait::Parameterizable(3)"
name: "moosex-role-parameterized-meta-trait-parameterizable"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-role-parameterized-meta-trait-parameterizable/"
description: "MooseX::Role::Parameterized::Meta::Trait::Parameterizable – trait for parameterizable roles"
---

<p>MooseX::Role::Parameterized::Meta::Trait::Parameterizable – trait for parameterizable roles</p> <h2>VERSION</h2>
<p>version 1.11</p> <h2>DESCRIPTION</h2>
<p>This is the trait that is applied to the metaclass for parameterizable roles, roles that have their parameters currently unbound. These are the roles that you use &quot;with&quot; in Moose, but instead of composing the parameterizable role, we construct a new parameterized role (MooseX::Role::Parameterized::Meta::Role::Parameterized) and use that new parameterized role instead.</p> <h2>ATTRIBUTES</h2> <h3>parameterized_role_metaclass</h3>
<p>The name of the class that will be used to construct the parameterized role.</p> <h3>parameters_class</h3>
<p>The name of the class that will be used to construct the parameters object.</p> <h3>parameters_metaclass</h3>
<p>A metaclass representing this role's parameters. It will be an anonymous subclass of &quot;parameters_class&quot;. Each call to &quot;parameter&quot; in MooseX::Role::Parameters adds an attribute to this metaclass.</p>
<p>When this role is consumed, the parameters object will be instantiated using this metaclass.</p> <h3>role_generator</h3>
<p>A code reference that is used to generate a role based on the parameters provided by the consumer. The user usually specifies it using the &quot;role&quot; in MooseX::Role::Parameterized keyword.</p> <h2>METHODS</h2> <h3>add_parameter $name, %options</h3>
<p>Delegates to &quot;add_attribute&quot; in Moose::Meta::Class on the &quot;parameters_metaclass&quot; object.</p> <h3>construct_parameters %arguments</h3>
<p>Creates a new MooseX::Role::Parameterized::Parameters object using metaclass &quot;parameters_metaclass&quot;.</p>
<p>The arguments are those specified by the consumer as parameter values.</p> <h3>generate_role %arguments</h3>
<p>This method generates and returns a new instance of &quot;parameterized_role_metaclass&quot;. It can take any combination of three named arguments:</p>
<dl> 
<dt>parameters</dt> 
<dd>A hashref of parameters for the role, same as would be passed in at a &quot;with&quot; statement.</dd> 
<dt>package</dt> 
<dd>A package name that, if present, we will use for the generated role; if not, we generate an anonymous role.</dd> 
<dt>consumer</dt> 
<dd>A consumer metaobject, if available.</dd>
</dl> <h3>apply</h3>
<p>Overrides &quot;apply&quot; in Moose::Meta::Role to automatically generate the parameterized role.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Role-Parameterized&gt; (or bug-MooseX-Role-Parameterized@rt.cpan.org &lt;mailto:bug-MooseX-Role-Parameterized@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore &lt;code@sartak.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
