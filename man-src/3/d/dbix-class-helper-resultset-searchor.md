---
title: "DBIx::Class::Helper::ResultSet::SearchOr(3)"
name: "dbix-class-helper-resultset-searchor"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-searchor/"
description: "DBIx::Class::Helper::ResultSet::SearchOr – Combine ResultSet searches with OR's"
---

<p>DBIx::Class::Helper::ResultSet::SearchOr – Combine ResultSet searches with OR's</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema::ResultSet::Tests;
 use parent 'DBIx::Class::ResultSet';
 __PACKAGE__-&gt;load_components(qw(Helper::ResultSet::IgnoreWantarray Helper::ResultSet::SearchOr));
 sub failed {
   my $self = shift;
   my $me = $self-&gt;current_source_alias;
   $self-&gt;search({ "$me.passed" =&gt; '0' });
 }
 sub untested {
   my $self = shift;
   my $me = $self-&gt;current_source_alias;
   $self-&gt;search({ "$me.passed" =&gt; undef });
 }
 sub not_passed {
   my $self = shift;
   my $me = $self-&gt;current_source_alias;
   $self-&gt;search_or([$self-&gt;failed, $self-&gt;untested]);
 }
 1;</code></pre><h2>DESCRIPTION</h2>
<p>I would argue that the most important feature of DBIx::Class is the fact that you can &quot;chain&quot; ResultSet searches. Unfortunately this can cause problems when you need to reuse multiple ResultSet methods as... well as or's. In the past I got around this by doing:</p>

<pre> $rs-&gt;foo-&gt;union([ $rs-&gt;bar]);
</pre>
<p>While this works, it can generate some hairy SQL pretty fast. This Helper is supposed to basically be a lightweight union. Note that it therefor has a number of &quot;LIMITATIONS&quot;. The thing that makes this module special is that the ResultSet that is doing the &quot;search_or&quot; ing still limits everything correctly. To be clear, the following only returns $user's friends that match either of the following criteria:</p>

<pre> my $friend_rs = $schema-&gt;resultset('Friend');
 my @internet_friends = $user-&gt;friends-&gt;search_or([
   $friend_rs-&gt;on_facebook,
   $friend_rs-&gt;on_twitter,
 ])-&gt;all;
</pre>
<p>With a union, you'd have to implement it like this:</p>

<pre> $user-&gt;friends-&gt;on_facebook-&gt;union([ $user-&gt;friends-&gt;on_twitter ]);
</pre>
<p>The union will work, but it will generate more complex SQL that may have lower performance on your database.</p>
<p>See &quot;NOTE&quot; in DBIx::Class::Helper::ResultSet for a nice way to apply it to your entire schema.</p> <h2>METHODS</h2> <h3>search_or</h3>
<pre> my $new_rs = $rs-&gt;search_or([ $rs-&gt;foo, $rs-&gt;bar ]);
</pre>
<p>&quot;search_or&quot; takes a single arrayref of ResultSets. The ResultSets <b>must</b> point to the same source or you will get an error message. Additionally, no check is made to ensure that more than one ResultSet is in the ArrayRef, but only passing one ResultSet would not make any sense.</p> <h2>LIMITATIONS</h2>
<p>Because this module us basically an expression union and not a true union, &quot;JOIN&quot;'s won't Just Work. If you have a ResultSet method that uses a &quot;JOIN&quot; and you want to &quot;OR&quot; it with another method, you'll need to do something like this:</p>

<pre> my @authors = $authors-&gt;search(undef, { join =&gt; 'books' })-&gt;search_or([
    $authors-&gt;wrote_good_books,
    $authors-&gt;wrote_bestselling_books,
 ])-&gt;all;
</pre>
<p>Furthermore, if you want to &quot;OR&quot; two methods that &quot;JOIN&quot; in the same relationship via alternate paths you <b>must</b> use union.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
