---
title: "DBIx::Class::Helper::ResultSet::Me(3)"
name: "dbix-class-helper-resultset-me"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-me/"
description: "DBIx::Class::Helper::ResultSet::Me – Define predefined searches more nicely"
---

<p>DBIx::Class::Helper::ResultSet::Me – Define predefined searches more nicely</p> <h2>SYNOPSIS</h2>
<pre><code> # note that this is normally a component for a ResultSet
 package MySchema::ResultSet::Bar;
 use strict;
 use warnings;
 use parent 'DBIx::Class::ResultSet';
 use constant CANDY =&gt; 1;
 __PACKAGE__-&gt;load_components('Helper::ResultSet::Me');
 sub candy {
    $_[0]-&gt;search({ $_[0]-&gt;me.'type' =&gt; CANDY })
 }
 sub cake {
    $_[0]-&gt;search({ $_[0]-&gt;me('type') =&gt; CAKE })
 }
 # in code using resultset:
 my $candy_bars = $schema-&gt;resultset('Bar')-&gt;candy;
 my $cake_bars  = $schema-&gt;resultset('Bar')-&gt;cake;</code></pre><h2>DESCRIPTION</h2>
<p>This component allows slightly nicer predefined search definition. See &quot;NOTE&quot; in DBIx::Class::Helper::ResultSet for a nice way to apply it to your entire schema.</p>
<p>It defines a single method that is shorter and (to most) clearer than &quot;current_source_alias&quot; in DBIx::Class::ResultSet, which is what it uses for the &quot;me&quot; method.</p> <h2>METHODS</h2> <h3>me</h3>
<p>Merely returns the SQL namespace for the current search with a &quot;.&quot; at the end, allowing internal resultset methods to be defined with &quot;$self-&gt;me&quot; instead of &quot;$self-&gt;current_source_alias . q(.)&quot;. Also, if you pass it a single argument it will append that to the returned string.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
