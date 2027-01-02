---
title: "DBIx::Class::Helper::ResultSet::Random(3)"
name: "dbix-class-helper-resultset-random"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-random/"
description: "DBIx::Class::Helper::ResultSet::Random – Get random rows from a ResultSet"
---

<p>DBIx::Class::Helper::ResultSet::Random – Get random rows from a ResultSet</p> <h2>SYNOPSIS</h2>
<pre><code> # note that this is normally a component for a ResultSet
 package MySchema::ResultSet::Bar;
 use strict;
 use warnings;
 use parent 'DBIx::Class::ResultSet';
 __PACKAGE__-&gt;load_components('Helper::ResultSet::Random');
 # in code using resultset:
 my $random_row  = $schema-&gt;resultset('Bar')-&gt;rand-&gt;single;</code></pre><h2>DESCRIPTION</h2>
<p>This component allows convenient selection of random rows. See &quot;NOTE&quot; in DBIx::Class::Helper::ResultSet for a nice way to apply it to your entire schema.</p>
<p>Currently this works by doing something akin to</p>

<pre> SELECT TOP($x) from $table ORDER BY RANDOM()
</pre>
<p>Lots of people think this is slow. My own benchmarks show that doing the above, for 10 rows in a table with just over 8 million rows, is nearly instant. Although that was with SQL Server, and different databases will handle that differently.</p>
<p>So please, if you have performance issues and want this to work with your database, get in touch and I will do what I can to get it to work quickly enough to suite your needs.</p> <h2>METHODS</h2> <h3>rand</h3>
<p>This method takes a single argument, being the size of the random ResultSet to return. It defaults to 1. This Component will throw exceptions if the argument is not an integer or not greater than zero.</p> <h3>_rand_order_by</h3>
<p>This module currently does an &quot;ORDER BY&quot; on some db specific function. If for some reason it guesses incorrectly for your database the easiest way to fix that in the short-term (ie without patching upstream) is to override this method. So for example, if your db uses RAND() instead of RANDOM() and it's not in the predefined list of dbs you could just do the following in your ResultSet class:</p>

<pre> sub _rand_order_by { 'RAND()' }
</pre> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
