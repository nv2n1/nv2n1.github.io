---
title: "User::grent(3)"
name: "user-grent"
section: "3"
letter: "u"
url: "/docs/linux/man/3-user-grent/"
description: "User::grent – by-name interface to Perl's built-in getgr*() functions"
---

<p>User::grent – by-name interface to Perl's built-in getgr*() functions</p> <h2>SYNOPSIS</h2>
<pre><code> use User::grent;
 my $gr = getgrgid(0) or die "No group zero";
 if ( $gr-&gt;name eq 'wheel' &amp;&amp; @{$gr-&gt;members} &gt; 1 ) {
     print "gid zero name wheel, with other members";
 } 
 use User::grent qw(:FIELDS);
 getgrgid(0) or die "No group zero";
 if ( $gr_name eq 'wheel' &amp;&amp; @gr_members &gt; 1 ) {
     print "gid zero name wheel, with other members";
 } 
 my $gr = getgr($whoever);</code></pre><h2>DESCRIPTION</h2>
<p>This module's default exports override the core <b>getgrent()</b>, <b>getgrgid()</b>, and <b>getgrnam()</b> functions, replacing them with versions that return &quot;User::grent&quot; objects. This object has methods that return the similarly named structure field name from the C's passwd structure from <i>grp.h</i>; namely name, passwd, gid, and members (not mem). The first three return scalars, the last an array reference.</p>
<p>You may also import all the structure fields directly into your namespace as regular variables using the :FIELDS import tag. (Note that this still overrides your core functions.) Access these fields as variables named with a preceding &quot;gr_&quot;. Thus, &quot;$group_obj-&gt;gid()&quot; corresponds to $gr_gid if you import the fields. Array references are available as regular array variables, so &quot;@{ $group_obj-&gt;members() }&quot; would be simply @gr_members.</p>
<p>The <b>getgr()</b> function is a simple front-end that forwards a numeric argument to <b>getgrgid()</b> and the rest to <b>getgrnam()</b>.</p>
<p>To access this functionality without the core overrides, pass the &quot;use&quot; an empty import list, and then access function functions with their full qualified names. On the other hand, the built-ins are still available via the &quot;CORE::&quot; pseudo-package.</p> <h2>NOTE</h2>
<p>While this class is currently implemented using the Class::Struct module to build a struct-like class, you shouldn't rely upon this.</p> <h2>AUTHOR</h2>
<p>Tom Christiansen</p>
