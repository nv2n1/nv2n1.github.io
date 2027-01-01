---
title: "MooseX::Role::Parameterized(3)"
name: "moosex-role-parameterized"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-role-parameterized/"
description: "MooseX::Role::Parameterized – Moose roles with composition parameters"
---

<p>MooseX::Role::Parameterized – Moose roles with composition parameters</p> <h2>VERSION</h2>
<p>version 1.11</p> <h2>SYNOPSIS</h2>
<pre><code>    package Counter;
    use MooseX::Role::Parameterized;
    parameter name =&gt; (
        isa      =&gt; 'Str',
        required =&gt; 1,
    );
    role {
        my $p = shift;
        my $name = $p-&gt;name;
        has $name =&gt; (
            is      =&gt; 'rw',
            isa     =&gt; 'Int',
            default =&gt; 0,
        );
        method "increment_$name" =&gt; sub {
            my $self = shift;
            $self-&gt;$name($self-&gt;$name + 1);
        };
        method "reset_$name" =&gt; sub {
            my $self = shift;
            $self-&gt;$name(0);
        };
    };
    package MyGame::Weapon;
    use Moose;
    with Counter =&gt; { name =&gt; 'enchantment' };
    package MyGame::Wand;
    use Moose;
    with Counter =&gt; { name =&gt; 'zapped' };</code></pre><h2>DESCRIPTION</h2>
<p>Your parameterized role consists of two new things: parameter declarations and a &quot;role&quot; block.</p>
<p>Parameters are declared using the &quot;parameter&quot; keyword which very much resembles &quot;has&quot; in Moose. You can use any option that &quot;has&quot; in Moose accepts. The default value for the &quot;is&quot; option is &quot;ro&quot; as that's a very common case. Use &quot;is =&gt; 'bare'&quot; if you want no accessor. These parameters will get their values when the consuming class (or role) uses &quot;with&quot; in Moose. A parameter object will be constructed with these values, and passed to the &quot;role&quot; block.</p>
<p>The &quot;role&quot; block then uses the usual Moose::Role keywords to build up a role. You can shift off the parameter object to inspect what the consuming class provided as parameters. You use the parameters to customize your role however you wish.</p>
<p>There are many possible implementations for parameterized roles (hopefully with a consistent enough API); I believe this to be the easiest and most flexible design. Coincidentally, Pugs originally had an eerily similar design.</p>
<p>See MooseX::Role::Parameterized::Extending for some tips on how to extend this module.</p> <h3>Why a parameters object?</h3>
<p>I've been asked several times &quot;Why use a parameter <i>object</i> and not just a parameter <i>hashref</i>? That would eliminate the need to explicitly declare your parameters.&quot;</p>
<p>The benefits of using an object are similar to the benefits of using Moose. You get an easy way to specify lazy defaults, type constraint, delegation, and so on. You get to use MooseX modules.</p> <h2>MooseX::Role::Parameterized::Tutorial</h2>
<p><b>Stop!</b> If you're new here, please read MooseX::Role::Parameterized::Tutorial for a much gentler introduction.</p>
<p>You also get the usual introspective and intercessory abilities that come standard with the metaobject protocol. Ambitious users should be able to add traits to the parameters metaclass to further customize behavior. Please let me know if you're doing anything viciously complicated with this extension. :)</p> <h2>CAVEATS</h2>
<p>You must use this syntax to declare methods in the role block: &quot;method NAME =&gt; sub { ... };&quot;. This is due to a limitation in Perl. In return though you can use parameters <i>in your methods</i>!</p> <h2>SEE ALSO</h2>
<p>&lt;http://sartak.org/2009/01/parametric-roles-in-perl-5.html&gt;</p>
<p>&lt;http://sartak.org/2009/05/the-design-of-parameterized-roles.html&gt;</p>
<p>&lt;http://stevan-little.blogspot.com/2009/07/thoughts-on-parameterized-roles.html&gt;</p>
<p>&lt;http://perldition.org/articles/Parameterized%20Roles%20with%20MooseX::Declare.pod&gt;</p>
<p>&lt;http://www.modernperlbooks.com/mt/2011/01/the-parametric-role-of-my-mvc-plugin-system.html&gt;</p>
<p>&lt;http://jjnapiorkowski.typepad.com/modern-perl/2010/08/parameterized-roles-and-method-traits-redo.html&gt;</p>
<p>&lt;http://sartak.org/talks/yapc-asia-2009/(parameterized)-roles/&gt;</p>
<p>&lt;https://github.com/SamuraiJack/JooseX-Role-Parameterized&gt; - this extension ported to JavaScript's Joose</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Role-Parameterized&gt; (or bug-MooseX-Role-Parameterized@rt.cpan.org &lt;mailto:bug-MooseX-Role-Parameterized@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore &lt;code@sartak.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Oliver Charles &lt;oliver.g.charles@googlemail.com&gt;</li> <li>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</li> <li>Robert 'phaylon' Sedlacek &lt;rs@474.at&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Mark Fowler &lt;mark@twoshortplanks.com&gt;</li> <li>Chris Weyl &lt;cweyl@alumni.drew.edu&gt;</li> <li>Csson &lt;erik.carlsson@live.com&gt;</li> <li>Andy Jack &lt;github@veracity.ca&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Todd Hepler &lt;thepler@employees.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
