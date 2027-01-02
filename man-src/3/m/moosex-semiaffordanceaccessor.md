---
title: "MooseX::SemiAffordanceAccessor(3)"
name: "moosex-semiaffordanceaccessor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-semiaffordanceaccessor/"
description: "MooseX::SemiAffordanceAccessor – Name your accessors foo() and set_foo()"
---

<p>MooseX::SemiAffordanceAccessor – Name your accessors foo() and set_foo()</p> <h2>VERSION</h2>
<p>version 0.10</p> <h2>SYNOPSIS</h2>
<pre><code>    use Moose;
    use MooseX::SemiAffordanceAccessor;
    # make some attributes</code></pre><h2>DESCRIPTION</h2>
<p>This module does not provide any methods. Simply loading it changes the default naming policy for the loading class so that accessors are separated into get and set methods. The get methods have the same name as the accessor, while set methods are prefixed with &quot;set_&quot;.</p>
<p>If you define an attribute with a leading underscore, then the set method will start with &quot;_set_&quot;.</p>
<p>If you explicitly set a &quot;reader&quot; or &quot;writer&quot; name when creating an attribute, then that attribute's naming scheme is left unchanged.</p>
<p>The name &quot;semi-affordance&quot; comes from David Wheeler's Class::Meta module.</p> <h2>ACCESSORS IN ROLES</h2>
<p>Prior to version 1.9900 of Moose, attributes added to a class ended up with that class's attribute traits. That means that if your class used &quot;MooseX::SemiAffordanceAccessor&quot;, any attributes provided by roles you consumed had the semi-affordance style of accessor.</p>
<p>As of Moose 1.9900, that is no longer the case. Attributes provided by roles no longer acquire the consuming class's attribute traits. However, with Moose 1.9900+, you can now use &quot;MooseX::SemiAffordanceAccessor&quot; directly in roles. Attributes defined by that role will have semi-affordance style accessors, regardless of what attribute traits the consuming class has.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-moosex-semiaffordanceaccessor@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2011 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
