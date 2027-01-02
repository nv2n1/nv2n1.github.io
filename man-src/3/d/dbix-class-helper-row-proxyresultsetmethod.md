---
title: "DBIx::Class::Helper::Row::ProxyResultSetMethod(3)"
name: "dbix-class-helper-row-proxyresultsetmethod"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-row-proxyresultsetmethod/"
description: "DBIx::Class::Helper::Row::ProxyResultSetMethod – Efficiently reuse ResultSet methods from results with fallback"
---

<p>DBIx::Class::Helper::Row::ProxyResultSetMethod – Efficiently reuse ResultSet methods from results with fallback</p> <h2>SYNOPSIS</h2>
<p>ResultSet:</p><pre><code> package MyApp::Schema::ResultSet::Foo;
 use parent 'DBIx::Class::ResultSet';
 __PACKAGE__-&gt;load_components(qw(
    Helper::ResultSet::CorrelateRelationship
 ));
 ...;
 sub with_friend_count {
    shift-&gt;search(undef, {
       '+columns' =&gt; {
          'friend_count' =&gt; $self-&gt;correlate('friends')-&gt;count_rs-&gt;as_query,
       },
    })
 }</code></pre><p>Result:</p><pre><code> package MyApp::Schema::Result::Foo;
 use parent 'DBIx::Class::Core';
 __PACKAGE__-&gt;load_components(qw( Helper::Row::ProxyResultSetMethod ));
 __PACKAGE__-&gt;proxy_resultset_method('friend_count');</code></pre><p>or with DBIx::Class::Candy:</p><pre><code> package MyApp::Schema::Result::Foo;
 use DBIx::Class::Candy -components =&gt; ['Helper::Row::ProxyResultSetMethod'];
 proxy_resultset_method 'friend_count';</code></pre><p>Elsewhere:</p><pre><code> my $row = $foo_rs-&gt;first;
 say $row-&gt;friend_count . ' friends';</code></pre><h2>DESCRIPTION</h2>
<p>This module makes reusing resultset methods from a result trivially easy. You should be using it.</p> <h2>METHODS</h2> <h3>proxy_resultset_method</h3>
<pre> __PACKAGE__-&gt;proxy_resultset_method( $name =&gt; {
    slot             =&gt; $slot,
    resultset_method =&gt; $rs_method
 });
</pre>
<p>&quot;proxy_resultset_method&quot;'s first argument is the name of the method to generate and is required. The other two arguments, $slot, and $resultset_method are optional. If unspecified $slot will default to $name and $resultset_method will default to &quot;with_$name&quot;. $slot is the column that the data being retrieved is stored as in the ResultSet method being proxied to. $resultset_method is (duh) the ResultSet method being proxied to.</p>
<p>If you did not call the &quot;with_*&quot; method on your ResultSet, and call the proxy method, it will transparently <b>fallback</b> and do the call and fetch the needed data. E.g.:</p>

<pre> my $foo = $schema-&gt;resultset('Foo')-&gt;first; ## did not call with_friend_count
 print $foo-&gt;friend_count; ## will produce desired result magically
</pre> <h2>CANDY EXPORTS</h2>
<p>If used in conjunction with DBIx::Class::Candy this component will export:</p>
<dl> 
<dt>proxy_resultset_method</dt> 

</dl> <h2>DEDICATION</h2>
<p>This module is dedicated to Ray Bradbury, who wrote Something Wicked This Way Comes, Dandelion Wine, and numerous short stories, plays, etc etc. Read this author's books.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
