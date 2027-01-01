---
title: "Mouse::Role(3)"
name: "mouse-role"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mouse-role/"
description: "Mouse::Role – The Mouse Role"
---

<p>Mouse::Role – The Mouse Role</p> <h2>VERSION</h2>
<p>This document describes Mouse version v2.6.2</p> <h2>SYNOPSIS</h2>
<pre><code>    package Comparable;
    use Mouse::Role; # the package is now a Mouse role
    # Declare methods that are required by this role
    requires qw(compare);
    # Define methods this role provides
    sub equals {
        my($self, $other) = @_;
        return $self-&gt;compare($other) == 0;
    }
    # and later
    package MyObject;
    use Mouse;
    with qw(Comparable); # Now MyObject can equals()
    sub compare {
        # ...
    }
    my $foo = MyObject-&gt;new();
    my $bar = MyObject-&gt;new();
    $obj-&gt;equals($bar); # yes, it is comparable</code></pre><h2>DESCRIPTION</h2>
<p>This module declares the caller class to be a Mouse role.</p>
<p>The concept of roles is documented in Moose::Manual::Roles. This document serves as API documentation.</p> <h2>EXPORTED FUNCTIONS</h2>
<p>Mouse::Role supports all of the functions that Mouse exports, but differs slightly in how some items are handled (see &quot;CAVEATS&quot; below for details).</p>
<p>Mouse::Role also offers two role-specific keywords:</p> <h3>requires(@method_names)</h3>
<p>Roles can require that certain methods are implemented by any class which &quot;does&quot; the role.</p>
<p>Note that attribute accessors also count as methods for the purposes of satisfying the requirements of a role.</p> <h3>excludes(@role_names)</h3>
<p>This is exported but not implemented in Mouse.</p> <h2>IMPORT AND UNIMPORT</h2> <h3>import</h3>
<p>Importing Mouse::Role will give you sugar. &quot;-traits&quot; are also supported.</p> <h3>unimport</h3>
<p>Please unimport (&quot;no Mouse::Role&quot;) so that if someone calls one of the keywords (such as &quot;has&quot;) it will break loudly instead breaking subtly.</p> <h2>CAVEATS</h2>
<p>Role support has only a few caveats:</p>
<ul> <li>Roles cannot use the &quot;extends&quot; keyword; it will throw an exception for now. The same is true of the &quot;augment&quot; and &quot;inner&quot; keywords (not sure those really make sense for roles). All other Mouse keywords will be <i>deferred</i> so that they can be applied to the consuming class.</li> <li>Role composition does its best to <b>not</b> be order-sensitive when it comes to conflict resolution and requirements detection. However, it is order-sensitive when it comes to method modifiers. All before/around/after modifiers are included whenever a role is composed into a class, and then applied in the order in which the roles are used. This also means that there is no conflict for before/around/after modifiers. <p>In most cases, this will be a non-issue; however, it is something to keep in mind when using method modifiers in a role. You should never assume any ordering.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Mouse</p>
<p>Moose::Role</p>
<p>Moose::Manual::Roles</p>
<p>Moose::Spec::Role</p>
