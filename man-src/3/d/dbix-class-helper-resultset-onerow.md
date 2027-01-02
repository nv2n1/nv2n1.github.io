---
title: "DBIx::Class::Helper::ResultSet::OneRow(3)"
name: "dbix-class-helper-resultset-onerow"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-onerow/"
description: "DBIx::Class::Helper::ResultSet::OneRow – The first you always wanted"
---

<p>DBIx::Class::Helper::ResultSet::OneRow – The first you always wanted</p> <h2>SYNOPSIS</h2>
<pre><code> # note that this is normally a component for a ResultSet
 package MySchema::ResultSet::Person;
 use strict;
 use warnings;
 use parent 'DBIx::Class::ResultSet';
 __PACKAGE__-&gt;load_components('Helper::ResultSet::OneRow');
 sub person_named {
    $_[0]-&gt;search({ name =&gt; $_[1] })-&gt;one_row
 }</code></pre><h2>DESCRIPTION</h2>
<p>This component codifies an alternate version of &quot;first&quot; in DBIx::Class::ResultSet. In practical use, &quot;first&quot; allows a user to do something like the following:</p>

<pre> my $rs = $schema-&gt;resultset('Foo')-&gt;search({ name =&gt; 'bar' });
 my $first = $rs-&gt;first;
 my @rest;
 while (my $row = $rs-&gt;next) {
    push @rest, $row
 }
</pre>
<p>Problematically, if you call &quot;first&quot; without the while loop afterwards <b>and</b> you got back more than one row, you are leaving a cursor open. Depending on your database this could increase memory usage or cause errors with later queries.</p>
<p>Fundamentally the difference is that when you use &quot;one_row&quot; you are guaranteed to exhaust the underlying cursor.</p>
<p>Generally speaking, unless you are doing something unusual, &quot;one_row&quot; is a good default.</p> <h2>METHODS</h2> <h3>one_row($cond?)</h3>
<p>Limits the ResultSet to a single row, and then returns the matching result object. In case no rows match, &quot;undef&quot; is returned as normal.</p>
<p>The optional $cond argument can be used like in search().</p> <h2>THANKS</h2>
<p>Thanks to Aran Clary Deltac (BLUEFEET) for initially writing this module, and thanks to ZipRecruiter &lt;https://www.ziprecruiter.com&gt; for sponsoring that initial development.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
