---
title: "DBIx::Class::Helpers(3)"
name: "dbix-class-helpers"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helpers/"
description: "DBIx::Class::Helpers – Simplify the common case stuff for DBIx::Class."
---

<p>DBIx::Class::Helpers – Simplify the common case stuff for DBIx::Class.</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema::Result::Foo_Bar;
 __PACKAGE__-&gt;load_components(qw{Helper::JoinTable Core});
 __PACKAGE__-&gt;join_table({
    left_class   =&gt; 'Foo',
    left_method  =&gt; 'foo',
    right_class  =&gt; 'Bar',
    right_method =&gt; 'bar',
 });
 # define parent class
 package ParentSchema::Result::Bar;
 use strict;
 use warnings;
 use parent 'DBIx::Class';
 __PACKAGE__-&gt;load_components('Core');
 __PACKAGE__-&gt;table('Bar');
 __PACKAGE__-&gt;add_columns(qw/ id foo_id /);
 __PACKAGE__-&gt;set_primary_key('id');
 __PACKAGE__-&gt;belongs_to( foo =&gt; 'ParentSchema::Result::Foo', 'foo_id' );
 # define subclass
 package MySchema::Result::Bar;
 use strict;
 use warnings;
 use parent 'ParentSchema::Result::Bar';
 __PACKAGE__-&gt;load_components(qw{Helper::SubClass Core});
 __PACKAGE__-&gt;subclass;</code></pre><h2>SEE ALSO</h2>
<p>DBIx::Class::Helper::Row::JoinTable, DBIx::Class::Helper::Row::SubClass, DBIx::Class::Helpers::Util</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
