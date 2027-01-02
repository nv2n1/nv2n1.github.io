---
title: "DBIx::Class::Candy::Exports(3)"
name: "dbix-class-candy-exports"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-candy-exports/"
description: "DBIx::Class::Candy::Exports – Create sugar for your favorite ORM, DBIx::Class"
---

<p>DBIx::Class::Candy::Exports – Create sugar for your favorite ORM, DBIx::Class</p> <h2>SYNOPSIS</h2>
<pre><code> package DBIx::Class::Widget;
 sub create_a_widget { ... }
 # so you don't depend on ::Candy
 eval {
   require DBIx::Class::Candy::Exports;
   DBIx::Class::Candy::Exports-&gt;import;
   export_methods ['create_a_widget'];
   export_method_aliases {
     widget =&gt; 'create_a_widget'
   };
 }
 1;</code></pre><p>The above will make it such that users of your component who use it with DBIx::Class::Candy will have the methods you designate exported into their namespace.</p><h2>DESCRIPTION</h2>
<p>The whole point of this module is to make sugar a first class citizen in the component world that dominates DBIx::Class. I make enough components and like this sugar idea enough that I want to be able to have both at the same time.</p> <h2>IMPORTED SUBROUTINES</h2> <h3>export_methods</h3>
<pre> export_methods [qw( foo bar baz )];
</pre>
<p>Use this subroutine to define methods that get exported as subroutines of the same name.</p> <h3>export_method_aliases</h3>
<pre> export_method_aliases {
   old_method_name =&gt; 'new_sub_name',
 };
</pre>
<p>Use this subroutine to define methods that get exported as subroutines of a different name.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
