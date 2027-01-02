---
title: "DBIx::Class::Helper::Row::SubClass(3)"
name: "dbix-class-helper-row-subclass"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-row-subclass/"
description: "DBIx::Class::Helper::Row::SubClass – Convenient subclassing with DBIx::Class"
---

<p>DBIx::Class::Helper::Row::SubClass – Convenient subclassing with DBIx::Class</p> <h2>SYNOPSIS</h2>
<pre><code> # define parent class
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
 __PACKAGE__-&gt;load_components(qw{Helper::Row::SubClass Core});
 __PACKAGE__-&gt;subclass;</code></pre><p>or with DBIx::Class::Candy:</p><pre><code> # define subclass
 package MySchema::Result::Bar;
 use DBIx::Class::Candy
    -base =&gt; 'ParentSchema::Result::Bar',
    -components =&gt; ['Helper::Row::SubClass'];
 subclass;</code></pre><h2>DESCRIPTION</h2>
<p>This component is to allow simple subclassing of DBIx::Class Result classes.</p> <h2>METHODS</h2> <h3>subclass</h3>
<p>This is probably the method you want. You call this in your child class and it imports the definitions from the parent into itself.</p> <h3>generate_relationships</h3>
<p>This is where the cool stuff happens. This assumes that the namespace is laid out in the recommended &quot;MyApp::Schema::Result::Foo&quot; format. If the parent has &quot;Parent::Schema::Result::Foo&quot; related to &quot;Parent::Schema::Result::Bar&quot;, and you inherit from &quot;Parent::Schema::Result::Foo&quot; in &quot;MyApp::Schema::Result::Foo&quot;, you will automatically get the relationship to &quot;MyApp::Schema::Result::Bar&quot;.</p> <h3>set_table</h3>
<p>This is a super basic method that just sets the current classes' table to the parent classes' table.</p> <h2>CANDY EXPORTS</h2>
<p>If used in conjunction with DBIx::Class::Candy this component will export:</p>
<dl> 
<dt>join_table</dt> 
 
<dt>subclass</dt> 
 
<dt>generate_relationships</dt> 
 
<dt>set_table</dt> 

</dl> <h2>NOTE</h2>
<p>This Component is mostly aimed at those who want to subclass parts of a schema, maybe for sharing a login system in a few different projects. Do not confuse it with DBIx::Class::DynamicSubclass, which solves an entirely different problem. DBIx::Class::DynamicSubclass is for when you want to store a few very similar classes in the same table (Employee, Person, Boss, etc) whereas this component is merely for reusing an existing schema.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
