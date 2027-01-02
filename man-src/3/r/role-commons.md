---
title: "Role::Commons(3)"
name: "role-commons"
section: "3"
letter: "r"
url: "/docs/linux/man/3-role-commons/"
description: "Role::Commons – roles that can be commonly used, for the mutual benefit of all"
---

<p>Role::Commons – roles that can be commonly used, for the mutual benefit of all</p> <h2>SYNOPSIS</h2>
<pre><code> use 5.010;
 
 {
   package Local::Class;
   use Moo;
   use Role::Commons -all;
   our $AUTHORITY = 'cpan:JOEBLOGGS';
   our $VERSION   = '1.000';
 }
 
 say Local::Class-&gt;AUTHORITY
   if Local::Class-&gt;DOES('Role::Commons::Authority');
 
 my $obj = Local::Class-&gt;new;
 say $obj-&gt;object_id
   if $obj-&gt;DOES('Role::Commons::ObjectID');</code></pre><h2>DESCRIPTION</h2>
<p>Role-Commons is not yet another implementation of roles. It is a collection of generic, reusable roles that hopefully you will love to apply to your classes. These roles are built using Moo::Role, so automatically integrate into the Moose object system if you're using it, but they do not require Moose.</p>
<p>The Role::Commons module itself provides shortcuts for applying roles to your package, so that instead of doing:</p>

<pre> {
   package Local::Class;
   
   use Moo;  # or &quot;use Moose&quot;
   with qw( Role::Commons::Authority Role::Commons::ObjectID );
 }
</pre>
<p>You can just do this:</p>

<pre> {
   package Local::Class;
   
   use Moo;
   use Role::Commons qw( Authority ObjectID );
 }
</pre>
<p>It also handles passing some simple parameters through to the role from the consuming class. (Because Moo doesn't have anything like MooseX::Role::Parameterized.)</p> <h3>Roles</h3>
<dl> 
<dt>Role::Commons::Authority</dt> 
<dd>Sets up a &quot;AUTHORITY&quot; method for your class which is conceptually a little like &quot;VERSION&quot;.</dd> 
<dt>Role::Commons::ObjectID</dt> 
<dd>Provides an &quot;object_id&quot; method for your class which returns a unique identifier for each object.</dd> 
<dt>Role::Commons::Tap</dt> 
<dd>Provides a &quot;tap&quot; method for your class, inspired by Ruby's method of the same name. Helpful for writing chained method calls.</dd>
</dl> <h3>Obsolescence</h3>
<p>Role-Commons is the successor for my older projects: authority-shared, Object-AUTHORITY, Object-DOES, Object-Role, and Object-Tap.</p>
<p>Role-Commons bundles Object::AUTHORITY for the sake of backwards compatibility. This is being phased out.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Role-Commons&gt;.</p> <h2>SEE ALSO</h2>
<p>Role::Commons::Authority, Role::Commons::ObjectID, Role::Commons::Tap.</p>
<p>Role::Tiny, Moo::Role, Moose::Role.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012, 2014 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
