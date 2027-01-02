---
title: "Role::Commons::ObjectID(3)"
name: "role-commons-objectid"
section: "3"
letter: "r"
url: "/docs/linux/man/3-role-commons-objectid/"
description: "Role::Commons::Authority – an object method providing a unique identifier"
---

<p>Role::Commons::Authority – an object method providing a unique identifier</p> <h2>SYNOPSIS</h2>
<pre><code>   use v5.14;
   
   package Person 1.0 {
      use Moo;
      use Role::Commons -all;
      has name =&gt; (is =&gt; 'ro');
   };
   
   my $bob1 = Person-&gt;new(name =&gt; "Bob");
   my $bob2 = Person-&gt;new(name =&gt; "Bob");
   
   say $bob1-&gt;object_id;  # an identifier
   say $bob2-&gt;object_id;  # a different identifier</code></pre><h2>DESCRIPTION</h2>
<p>This is a tiny shim between Object::ID and Role::Commons (and hence Moo::Role/Moose::Role too).</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Role-Commons&gt;.</p> <h2>SEE ALSO</h2>
<p>Role::Commons, Object::ID.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012, 2014 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
