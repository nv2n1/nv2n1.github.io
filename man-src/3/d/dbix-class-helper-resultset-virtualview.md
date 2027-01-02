---
title: "DBIx::Class::Helper::ResultSet::VirtualView(3)"
name: "dbix-class-helper-resultset-virtualview"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-virtualview/"
description: "DBIx::Class::Helper::ResultSet::VirtualView – Clean up your SQL namespace (DEPRECATED)"
---

<p>DBIx::Class::Helper::ResultSet::VirtualView – Clean up your SQL namespace (DEPRECATED)</p> <h2>SYNOPSIS</h2>
<pre><code> # note that this is normally a component for a ResultSet
 package MySchema::ResultSet::Bar;
 use strict;
 use warnings;
 use parent 'DBIx::Class::ResultSet';
 __PACKAGE__-&gt;load_components('Helper::ResultSet::VirtualView');
 # and then in code that uses the ResultSet Join with relation x
 my $rs = $schema-&gt;resultset('Bar')-&gt;search({'x.name' =&gt; 'abc'},{ join =&gt; 'x' });
 # 'x' now pollutes the query namespace
 # So the following works as expected
 my $ok_rs = $rs-&gt;search({'x.other' =&gt; 1});
 # But this doesn't: instead of finding a 'Bar' related to two x rows (abc and
 # def) we look for one row with contradictory terms and join in another table
 # (aliased 'x_2') which we never use
 my $broken_rs = $rs-&gt;search({'x.name' =&gt; 'def'});
 my $rs2 = $rs-&gt;as_virtual_view;
 # doesn't work - 'x' is no longer accessible in $rs2, having been sealed away
 my $not_joined_rs = $rs2-&gt;search({'x.other' =&gt; 1});
 # works as expected: finds a 'table' row related to two x rows (abc and def)
 my $correctly_joined_rs = $rs2-&gt;search({'x.name' =&gt; 'def'});</code></pre><h2>DESCRIPTION</h2>
<p>This component is will allow you to clean up your SQL namespace. See &quot;NOTE&quot; in DBIx::Class::Helper::ResultSet for a nice way to apply it to your entire schema.</p> <h2>DEPRECATED</h2>
<p>This component has been suplanted by DBIx::Class::ResultSet::as_subselect_rs. In the next major version (3) we will begin issuing a warning on it's use. In the major version after that (4) we will remove it entirely.</p> <h2>METHODS</h2> <h3>as_virtual_view</h3>
<p>Act as a barrier to SQL symbols. The resultset provided will be made into a &quot;virtual view&quot; by including it as a subquery within the from clause. From this point on, any joined tables are inaccessible to -&gt;search on the resultset (as if it were simply where-filtered without joins). See &quot;SYNOPSIS&quot; for example.</p> <h2>NOTE</h2>
<p>You don't <i>have</i> to use this as a Component. If you prefer you can use it in the following manner:</p>

<pre> # in code using ResultSet:
 use DBIx::Class:Helper::VirtualView;
 my $new_rs = DBIx::Class::Helper::VirtualView::as_virtual_view($rs);
</pre> <h2>THANKS</h2>
<p>Thanks to ijw from #dbix-class for the idea for this helper (originally called seal), most of the code, and most of the documentation.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
