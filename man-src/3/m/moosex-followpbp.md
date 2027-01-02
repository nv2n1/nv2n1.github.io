---
title: "MooseX::FollowPBP(3)"
name: "moosex-followpbp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-followpbp/"
description: "MooseX::FollowPBP – Name your accessors get_foo() and set_foo()"
---

<p>MooseX::FollowPBP – Name your accessors get_foo() and set_foo()</p> <h2>VERSION</h2>
<p>version 0.05</p> <h2>SYNOPSIS</h2>
<pre><code>    use Moose;
    use MooseX::FollowPBP;
    # make some attributes</code></pre><h2>DESCRIPTION</h2>
<p>This module does not provide any methods. Simply loading it changes the default naming policy for the loading class so that accessors are separated into get and set methods. The get methods are prefixed with &quot;get_&quot; as the accessor, while set methods are prefixed with &quot;set_&quot;. This is the naming style recommended by Damian Conway in <i>Perl Best Practices</i>.</p>
<p>If you define an attribute with a leading underscore, then both the get and set method will also have an underscore prefix.</p>
<p>If you explicitly set a &quot;reader&quot; or &quot;writer&quot; name when creating an attribute, then that attribute's naming scheme is left unchanged.</p> <h2>ACCESSORS IN ROLES</h2>
<p>Prior to version 1.9900 of Moose, attributes added to a class ended up with that class's attribute traits. That means that if your class used &quot;MooseX::FollowPBP&quot;, any attributes provided by roles you consumed had the semi-affordance style of accessor.</p>
<p>As of Moose 1.9900, that is no longer the case. Attributes provided by roles no longer acquire the consuming class's attribute traits. However, with Moose 1.9900+, you can now use &quot;MooseX::FollowPBP&quot; directly in roles. Attributes defined by that role will have semi-affordance style accessors, regardless of what attribute traits the consuming class has.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-moosex-followpbp@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2011 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
