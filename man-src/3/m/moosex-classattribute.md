---
title: "MooseX::ClassAttribute(3)"
name: "moosex-classattribute"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-classattribute/"
description: "MooseX::ClassAttribute – Declare class attributes Moose-style"
---

<p>MooseX::ClassAttribute – Declare class attributes Moose-style</p> <h2>VERSION</h2>
<p>version 0.29</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Class;
    use Moose;
    use MooseX::ClassAttribute;
    class_has 'Cache' =&gt;
        ( is      =&gt; 'rw',
          isa     =&gt; 'HashRef',
          default =&gt; sub { {} },
        );
    __PACKAGE__-&gt;meta()-&gt;make_immutable();
    no Moose;
    no MooseX::ClassAttribute;
    # then later ...
    My::Class-&gt;Cache()-&gt;{thing} = ...;</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to declare class attributes in exactly the same way as object attributes, using &quot;class_has()&quot; instead of &quot;has()&quot;.</p>
<p>You can use any feature of Moose's attribute declarations, including overriding a parent's attributes, delegation (&quot;handles&quot;), attribute traits, etc. All features should just work. The one exception is the &quot;required&quot; flag, which is not allowed for class attributes.</p>
<p>The accessor methods for class attribute may be called on the class directly, or on objects of that class. Passing a class attribute to the constructor will not set that attribute.</p> <h2>FUNCTIONS</h2>
<p>This class exports one function when you use it, &quot;class_has()&quot;. This works exactly like Moose's &quot;has()&quot;, but it declares class attributes.</p>
<p>One little nit is that if you include &quot;no Moose&quot; in your class, you won't remove the &quot;class_has()&quot; function. To do that you must include &quot;no MooseX::ClassAttribute&quot; as well. Or you can just use namespace::autoclean instead.</p> <h3>Implementation and Immutability</h3>
<p>This module will add a role to your class's metaclass, See MooseX::ClassAttribute::Trait::Class for details. This role provides introspection methods for class attributes.</p>
<p>Class attributes themselves do the MooseX::ClassAttribute::Trait::Attribute role.</p> <h3>Cooperation with Metaclasses and Traits</h3>
<p>This module should work with most attribute metaclasses and traits, but it's possible that conflicts could occur. This module has been tested to work with Moose's native traits.</p> <h3>Class Attributes in Roles</h3>
<p>You can add a class attribute to a role. When that role is applied to a class, the class will have the relevant class attributes added. Note that attribute defaults will be calculated when the class attribute is composed into the class.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-ClassAttribute&gt; (or bug-moosex-classattribute@rt.cpan.org &lt;mailto:bug-moosex-classattribute@rt.cpan.org&gt;).</p>
<p>I am also usually active on IRC as 'drolsky' on &quot;irc://irc.perl.org&quot;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;http://www.urth.org/~autarch/fs-donation.html&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Rodland &lt;andrew@cleverdomain.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Rafael Kitover &lt;rkitover@cpan.org&gt;</li> <li>Robert Buels &lt;rmb32@cornell.edu&gt;</li> <li>Shawn M Moore &lt;sartak@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is Copyright (c) 2016 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
