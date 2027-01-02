---
title: "Catalyst::Action::Role::ACL(3)"
name: "catalyst-action-role-acl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-action-role-acl/"
description: "Catalyst::Action::Role::ACL – Deprecated user role-based authorization action class"
---

<p>Catalyst::Action::Role::ACL – Deprecated user role-based authorization action class</p> <h2>SYNOPSIS</h2>
<pre><code> sub foo
 :Local
 :ActionClass(Role::ACL)
 :RequiresRole(admin)
 :ACLDetachTo(denied)
 {
     my ($self, $c) = @_;
     ...
 }
 sub denied :Private {
     my ($self, $c) = @_;
     $c-&gt;res-&gt;status('403');
     $c-&gt;res-&gt;body('Denied!');
 }</code></pre><h2>DESCRIPTION</h2>
<p>Provides a Catalyst reusable action for user role-based authorization. ACLs are applied via the assignment of attributes to application action subroutines.</p>
<p>You are better using Catalyst::ActionRole::ACL to do this, as it plays nicely with other extensions. This package is maintained to allow compatibility with people using this in existing code, but will warn once when used.</p> <h2>AUTHOR</h2>
<p>David P.C. Wollmann &lt;converter42@gmail.com&gt;</p> <h2>BUGS</h2>
<p>This is new code. Find the bugs and report them, please.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 by David P.C. Wollmann</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
