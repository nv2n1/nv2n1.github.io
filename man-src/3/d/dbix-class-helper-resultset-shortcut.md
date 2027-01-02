---
title: "DBIx::Class::Helper::ResultSet::Shortcut(3)"
name: "dbix-class-helper-resultset-shortcut"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-shortcut/"
description: "DBIx::Class::Helper::ResultSet::Shortcut – Shortcuts to common searches (->order_by, etc)"
---

<p>DBIx::Class::Helper::ResultSet::Shortcut – Shortcuts to common searches (-&gt;order_by, etc)</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema::ResultSet::Foo;
 __PACKAGE__-&gt;load_components(qw{Helper::ResultSet::Shortcut});
 ...
 1;</code></pre><p>And then elsewhere:</p><pre><code> # let's say you grab a resultset from somewhere else
 my $foo_rs = get_common_rs()
 # but I'd like it sorted!
   -&gt;order_by({ -desc =&gt; 'power_level' })
 # and without those other dumb columns
   -&gt;columns([qw/cromulence_ratio has_jimmies_rustled/])
 # but get rid of those duplicates
   -&gt;distinct
 # and put those straight into hashrefs, please
   -&gt;hri
 # but only give me the first 3
   -&gt;rows(3);</code></pre><h2>DESCRIPTION</h2>
<p>This helper provides convenience methods for resultset modifications.</p>
<p>See &quot;NOTE&quot; in DBIx::Class::Helper::ResultSet for a nice way to apply it to your entire schema.</p> <h2>SEE ALSO</h2>
<p>This component is actually a number of other components put together. It will get more components added to it over time. If you are worried about all the extra methods you won't use or something, using the individual shortcuts is a simple solution. All the documentation will remain here, but the individual components are:</p>
<ul> <li>DBIx::Class::Helper::ResultSet::Shortcut::HRI</li> <li>DBIx::Class::Helper::ResultSet::Shortcut::OrderBy</li> <li>DBIx::Class::Helper::ResultSet::Shortcut::OrderByMagic <p>(adds the &quot;magic string&quot; functionality to &quot;DBIx::Class::Helper::ResultSet::Shortcut::OrderBy&quot;))</p> </li> <li>DBIx::Class::Helper::ResultSet::Shortcut::GroupBy</li> <li>DBIx::Class::Helper::ResultSet::Shortcut::Distinct</li> <li>DBIx::Class::Helper::ResultSet::Shortcut::Rows</li> <li>DBIx::Class::Helper::ResultSet::Shortcut::Limit <p>(inherits from &quot;DBIx::Class::Helper::ResultSet::Shortcut::Rows&quot;)</p> </li> <li>DBIx::Class::Helper::ResultSet::Shortcut::HasRows <p>(inherits from &quot;DBIx::Class::Helper::ResultSet::Shortcut::Rows&quot;)</p> </li> <li>DBIx::Class::Helper::ResultSet::Shortcut::Columns</li> <li>DBIx::Class::Helper::ResultSet::Shortcut::AddColumns</li> <li>DBIx::Class::Helper::ResultSet::Shortcut::Page</li> <li>DBIx::Class::Helper::ResultSet::Shortcut::LimitedPage <p>(inherits from &quot;DBIx::Class::Helper::ResultSet::Shortcut::Page&quot; and DBIx::Class::Helper::ResultSet::Shortcut::Rows)</p> </li> <li>DBIx::Class::Helper::ResultSet::Shortcut::ResultsExist</li>
</ul> <h2>METHODS</h2> <h3>distinct</h3>
<pre> $foo_rs-&gt;distinct
 # equivalent to...
 $foo_rs-&gt;search(undef, { distinct =&gt; 1 });
</pre> <h3>group_by</h3>
<pre> $foo_rs-&gt;group_by([ qw/ some column names /])
 # equivalent to...
 $foo_rs-&gt;search(undef, { group_by =&gt; [ qw/ some column names /] });
</pre> <h3>order_by</h3>
<pre> $foo_rs-&gt;order_by({ -desc =&gt; 'col1' });
 # equivalent to...
 $foo_rs-&gt;search(undef, { order_by =&gt; { -desc =&gt; 'col1' } });
</pre>
<p>You can also specify the order as a &quot;magic string&quot;, e.g.:</p>

<pre> $foo_rs-&gt;order_by('!col1')       # -&gt;order_by({ -desc =&gt; 'col1' })
 $foo_rs-&gt;order_by('col1,col2')   # -&gt;order_by([qw(col1 col2)])
 $foo_rs-&gt;order_by('col1,!col2')  # -&gt;order_by([{ -asc =&gt; 'col1' }, { -desc =&gt; 'col2' }])
 $foo_rs-&gt;order_by(qw(col1 col2)) # -&gt;order_by([qw(col1 col2)])
</pre>
<p>Can mix it all up as well:</p>

<pre> $foo_rs-&gt;order_by(qw(col1 col2 col3), 'col4,!col5')
</pre> <h3>hri</h3>
<pre> $foo_rs-&gt;hri;
 # equivalent to...
 $foo_rs-&gt;search(undef, {
    result_class =&gt; 'DBIx::Class::ResultClass::HashRefInflator'
 });
</pre> <h3>rows</h3>
<pre> $foo_rs-&gt;rows(10);
 # equivalent to...
 $foo_rs-&gt;search(undef, { rows =&gt; 10 })
</pre> <h3>limit</h3>
<p>This is an alias for &quot;rows&quot;.</p>

<pre>  $foo_rs-&gt;limit(10);
  # equivalent to...
  $foo_rs-&gt;rows(10);
</pre> <h3>has_rows</h3>
<p>A lighter way to check the resultset contains any data rather than calling &quot;$rs-&gt;count&quot;.</p> <h3>page</h3>
<pre> $foo_rs-&gt;page(2);
 # equivalent to...
 $foo_rs-&gt;search(undef, { page =&gt; 2 })
</pre> <h3>limited_page</h3>
<pre> $foo_rs-&gt;limited_page(2, 3);
 # equivalent to...
 $foo_rs-&gt;search(undef, { page =&gt; 2, rows =&gt; 3 })
</pre> <h3>columns</h3>
<pre> $foo_rs-&gt;columns([qw/ some column names /]);
 # equivalent to...
 $foo_rs-&gt;search(undef, { columns =&gt; [qw/ some column names /] });
</pre> <h3>add_columns</h3>
<pre> $foo_rs-&gt;add_columns([qw/ some column names /]);
 # equivalent to...
 $foo_rs-&gt;search(undef, { '+columns' =&gt; [qw/ some column names /] });
</pre> <h3>remove_columns</h3>
<pre> $foo_rs-&gt;remove_columns([qw/ some column names /]);
 # equivalent to...
 $foo_rs-&gt;search(undef, { remove_columns =&gt; [qw/ some column names /] });
</pre> <h3>prefetch</h3>
<pre> $foo_rs-&gt;prefetch('bar');
 # equivalent to...
 $foo_rs-&gt;search(undef, { prefetch =&gt; 'bar' });
</pre> <h3>results_exist($cond?)</h3>
<pre> my $results_exist = $schema-&gt;resultset('Bar')-&gt;search({...})-&gt;results_exist;
 # there is no easily expressable equivalent, so this is not exactly a
 # shortcut. Nevertheless kept in this class for historical reasons
</pre>
<p>Uses &quot;EXISTS&quot; SQL function to check if the query would return anything. Usually much less resource intensive the more common &quot;foo() if $rs-&gt;count&quot; idiom.</p>
<p>The optional $cond argument can be used like in search().</p> <h3>results_exist_as_query($cond?)</h3>
<pre> ...-&gt;search(
    {},
    { '+columns' =&gt; {
       subquery_has_members =&gt; $some_correlated_rs-&gt;results_exist_as_query
    }},
 );
 # there is no easily expressable equivalent, so this is not exactly a
 # shortcut. Nevertheless kept in this class for historical reasons
</pre>
<p>The query generator behind &quot;results_exist&quot;. Can be used standalone in complex queries returning a boolean result within a larger query context.</p> <h3>null(@columns || \@columns)</h3>
<pre> $rs-&gt;null('status');
 $rs-&gt;null(['status', 'title']);
</pre> <h3>not_null(@columns || \@columns)</h3>
<pre> $rs-&gt;not_null('status');
 $rs-&gt;not_null(['status', 'title']);
</pre> <h3>like($column || \@columns, $cond)</h3>
<pre> $rs-&gt;like('lyrics', '%zebra%');
 $rs-&gt;like(['lyrics', 'title'], '%zebra%');
</pre> <h3>not_like($column || \@columns, $cond)</h3>
<pre> $rs-&gt;not_like('lyrics', '%zebra%');
 $rs-&gt;not_like(['lyrics', 'title'], '%zebra%');
</pre> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
