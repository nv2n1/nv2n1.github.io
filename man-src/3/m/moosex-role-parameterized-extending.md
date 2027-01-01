---
title: "MooseX::Role::Parameterized::Extending(3)"
name: "moosex-role-parameterized-extending"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-role-parameterized-extending/"
description: "MooseX::Role::Parameterized::Extending – extending MooseX::Role::Parameterized roles"
---

<p>MooseX::Role::Parameterized::Extending – extending MooseX::Role::Parameterized roles</p> <h2>VERSION</h2>
<p>version 1.11</p> <h2>DESCRIPTION</h2>
<p>There are heaps of useful modules in the &quot;MooseX&quot; namespace that you can use to make your roles more powerful. However, they do not always work out of the box with MooseX::Role::Parameterized, but it's fairly straight-forward to achieve the functionality you desire.</p>
<p>MooseX::Role::Parameterized was designed to be as extensible as the rest of Moose, and as such it is possible to apply custom traits to both the parameterizable role or the ordinary roles they generate. In this example, we will look at applying the fake trait &quot;MooseX::MagicRole&quot; to a parameterizable role.</p>
<p>First we need to define a new metaclass for our parameterizable role.</p>

<pre>    package MyApp::Meta::Role::Parameterizable;
    use Moose;
    extends 'MooseX::Role::Parameterized::Meta::Role::Parameterizable';
    with 'MooseX::MagicRole';
</pre>
<p>This is a class (observe that it uses Moose, not Moose::Role) which extends the class which governs parameterizable roles. MooseX::Role::Parameterized::Meta::Role::Parameterizable is the metaclass that packages using MooseX::Role::Parameterized receive by default.</p>
<p>Note that the class we are extending, MooseX::Role::Parameterized::Meta::Role::Parameteriz<b></b><b><i>able</i></b><b></b>, is entirely distinct from the similarly-named class which governs the ordinary roles that parameterized roles generate. An instance of MooseX::Role::Parameterized::Meta::Role::Parameteriz<b></b><b><i>ed</i></b><b></b> represents a role with its parameters already bound.</p>
<p>Now we can take advantage of our new subclass by specifying that we want to use &quot;MyApp::Meta::Role::Parameterizable&quot; as our metaclass when importing MooseX::Role::Parameterized:</p>

<pre>    package MyApp::Role;
    use MooseX::Role::Parameterized -metaclass =&gt; 'MyApp::Meta::Role::Parameterizable';
    role {
        ...
    }
</pre>
<p>And there you go! &quot;MyApp::Role&quot; now has the &quot;MooseX::MagicRole&quot; trait applied.</p>  <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Role-Parameterized&gt; (or bug-MooseX-Role-Parameterized@rt.cpan.org &lt;mailto:bug-MooseX-Role-Parameterized@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore &lt;code@sartak.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
