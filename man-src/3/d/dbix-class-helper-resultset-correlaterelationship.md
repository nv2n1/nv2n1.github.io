---
title: "DBIx::Class::Helper::ResultSet::CorrelateRelationship(3)"
name: "dbix-class-helper-resultset-correlaterelationship"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-correlaterelationship/"
description: "DBIx::Class::Helper::ResultSet::CorrelateRelationship – Easily correlate your ResultSets"
---

<p>DBIx::Class::Helper::ResultSet::CorrelateRelationship – Easily correlate your ResultSets</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema::ResultSet::Author;
 use parent 'DBIx::Class::ResultSet';
 __PACKAGE__-&gt;load_components(qw(Helper::ResultSet::CorrelateRelationship));
 sub with_book_count {
   my $self = shift;
   $self-&gt;search(undef, {
     '+columns' =&gt; {
       book_count =&gt; $self-&gt;correlate('books')-&gt;count_rs-&gt;as_query
     }
   });
 }
 1;</code></pre><p>And then elsewhere, like in a controller:</p><pre><code> my $rows = $schema-&gt;resultset('Author')-&gt;with_book_count-&gt;all;</code></pre><h2>DESCRIPTION</h2>
<p>Correlated queries are one of the coolest things I've learned about for SQL since my initial learning of SQL. Unfortunately they are somewhat confusing. DBIx::Class has supported doing them for a long time, but generally people don't think of them because they are so rare. I won't go through all the details of how they work and cool things you can do with them, but here are a couple high level things you can use them for to save you time or effort.</p>
<p>If you want to select a list of authors and counts of books for each author, you <b>could</b> use &quot;group_by&quot; and something like COUNT(book.id), but then you'd need to make your select list match your &quot;group_by&quot; and it would just be a hassle forever after that. The &quot;SYNOPSIS&quot; is a perfect example of how to implement this.</p>
<p>If you want to select a list of authors and two separate kinds of counts of books for each author, as far as I know, you <b>must</b> use a correlated subquery in DBIx::Class. Here is an example of how you might do that:</p>

<pre> package MyApp::Schema::ResultSet::Author;
 use parent 'DBIx::Class::ResultSet';
 __PACKAGE__-&gt;load_components(qw(Helper::ResultSet::CorrelateRelationship));
 sub with_good_book_count {
   my $self = shift;
   $self-&gt;search(undef, {
     '+columns' =&gt; {
       good_book_count =&gt; $self-&gt;correlate('books')-&gt;good-&gt;count_rs-&gt;as_query
     }
   });
 }
 sub with_bad_book_count {
   my $self = shift;
   $self-&gt;search(undef, {
     '+columns' =&gt; {
       bad_book_count =&gt; $self-&gt;correlate('books')-&gt;bad-&gt;count_rs-&gt;as_query
     }
   });
 }
 1;
</pre>
<p>And then elsewhere, like in a controller:</p>

<pre> my $rows = $schema-&gt;resultset('Author')
   -&gt;with_bad_book_count
   -&gt;with_good_book_count
   -&gt;all;
</pre>
<p>This assumes that the Book resultset has &quot;good&quot; and &quot;bad&quot; methods.</p>
<p>See &quot;NOTE&quot; in DBIx::Class::Helper::ResultSet for a nice way to apply it to your entire schema.</p> <h2>METHODS</h2> <h3>correlate</h3>
<pre> $rs-&gt;correlate($relationship_name)
</pre>
<p>Correlate takes a single argument, a relationship for the invocant, and returns a resultset that can be used in the selector list.</p> <h2>EXAMPLES</h2> <h3>counting CD's and Tracks of Artists</h3>
<p>If you had an Artist ResultSet and you wanted to count the tracks and CD's per Artist, here is a recipe that will work:</p>

<pre> sub with_track_count {
   my $self = shift;
   $self-&gt;search(undef, {
     '+columns' =&gt; {
       track_count =&gt; $self-&gt;correlate('cds')
         -&gt;related_resultset('tracks')
         -&gt;count_rs
         -&gt;as_query
     }
   });
 }
 sub with_cd_count {
   my $self = shift;
   $self-&gt;search(undef, {
     '+columns' =&gt; {
       cd_count =&gt; $self-&gt;correlate('cds')
         -&gt;count_rs
         -&gt;as_query
     }
   });
 }
 # elsewhere
 my @artists = $artists-&gt;with_cd_count-&gt;with_track_count-&gt;all;
</pre>
<p>Note that the following will <b>not</b> work:</p>

<pre> sub BUSTED_with_track_count {
   my $self = shift;
   $self-&gt;search(undef, {
     '+columns' =&gt; {
       track_count =&gt; $self-&gt;related_resultset('cds')
         -&gt;correlate('tracks')
         -&gt;count_rs
         -&gt;as_query
     }
   });
 }
</pre>
<p>The above is broken because &quot;correlate&quot; returns a fresh resultset that will only work as a subquery to the ResultSet it was chained off of. The upshot of that is that the above &quot;tracks&quot; relationship is on the &quot;cds&quot; ResultSet, whereas the query is for the Artist ResultSet, so the correlation will be &quot;broken&quot; by effectively &quot;joining&quot; to columns that are not in the current scope.</p>
<p>For the same reason, the following will also not work:</p>

<pre> sub BUSTED2_with_track_count {
   my $self = shift;
   $self-&gt;search(undef, {
     '+columns' =&gt; {
       track_count =&gt; $self-&gt;correlate('cds')
         -&gt;correlate('tracks')
         -&gt;count_rs
         -&gt;as_query
     }
   });
 }
</pre> <h2>SEE ALSO</h2>
<ul> <li>Introducing DBIx::Class::Helper::ResultSet::CorrelateRelationship &lt;https://blog.afoolishmanifesto.com/posts/introducing-dbix-class-helper-resultset-correlaterelationship/&gt;</li> <li>Set-based DBIx::Class Advent Article &lt;http://www.perladvent.org/2012/2012-12-21.html&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
