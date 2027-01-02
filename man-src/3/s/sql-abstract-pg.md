---
title: "SQL::Abstract::Pg(3)"
name: "sql-abstract-pg"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-abstract-pg/"
description: "SQL::Abstract::Pg – PostgreSQL features for SQL::Abstract"
---

<p>SQL::Abstract::Pg – PostgreSQL features for SQL::Abstract</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Abstract::Pg;
  my $abstract = SQL::Abstract::Pg-&gt;new;
  say $abstract-&gt;select('some_table');</code></pre><h2>DESCRIPTION</h2>
<p>SQL::Abstract::Pg extends SQL::Abstract with a few PostgreSQL features used by Mojo::Pg.</p> <h3>JSON</h3>
<p>In many places (as supported by SQL::Abstract) you can use the &quot;-json&quot; unary op to encode JSON from Perl data structures.</p>

<pre>  # &quot;UPDATE some_table SET foo = '[1,2,3]' WHERE bar = 23&quot;
  $abstract-&gt;update('some_table', {foo =&gt; {-json =&gt; [1, 2, 3]}}, {bar =&gt; 23});
  # &quot;SELECT * FROM some_table WHERE foo = '[1,2,3]'&quot;
  $abstract-&gt;select('some_table', '*', {foo =&gt; {'=' =&gt; {-json =&gt; [1, 2, 3]}}});
</pre> <h2>INSERT</h2>
<pre>  $abstract-&gt;insert($table, \@values || \%fieldvals, \%options);
</pre> <h3>ON CONFLICT</h3>
<p>The &quot;on_conflict&quot; option can be used to generate &quot;INSERT&quot; queries with &quot;ON CONFLICT&quot; clauses. So far, &quot;undef&quot; to pass &quot;DO NOTHING&quot;, array references to pass &quot;DO UPDATE&quot; with conflict targets and a &quot;SET&quot; expression, scalar references to pass literal SQL and array reference references to pass literal SQL with bind values are supported.</p>

<pre>  # &quot;INSERT INTO t (a) VALUES ('b') ON CONFLICT DO NOTHING&quot;
  $abstract-&gt;insert('t', {a =&gt; 'b'}, {on_conflict =&gt; undef});
  # &quot;INSERT INTO t (a) VALUES ('b') ON CONFLICT DO NOTHING&quot;
  $abstract-&gt;insert('t', {a =&gt; 'b'}, {on_conflict =&gt; \'do nothing'});
</pre>
<p>This includes operations commonly referred to as &quot;upsert&quot;.</p>

<pre>  # &quot;INSERT INTO t (a) VALUES ('b') ON CONFLICT (a) DO UPDATE SET a = 'c'&quot;
  $abstract-&gt;insert('t', {a =&gt; 'b'}, {on_conflict =&gt; [a =&gt; {a =&gt; 'c'}]});
  # &quot;INSERT INTO t (a, b) VALUES ('c', 'd') ON CONFLICT (a, b) DO UPDATE SET a = 'e'&quot;
  $abstract-&gt;insert('t', {a =&gt; 'c', b =&gt; 'd'}, {on_conflict =&gt; [['a', 'b'] =&gt; {a =&gt; 'e'}]});
  # &quot;INSERT INTO t (a) VALUES ('b') ON CONFLICT (a) DO UPDATE SET a = 'c'&quot;
  $abstract-&gt;insert('t', {a =&gt; 'b'}, {on_conflict =&gt; \['(a) do update set a = ?', 'c']});
</pre> <h2>SELECT</h2>
<pre>  $abstract-&gt;select($source, $fields, $where, $order);
  $abstract-&gt;select($source, $fields, $where, \%options);
</pre> <h3>AS</h3>
<p>The $fields argument now also accepts array references containing array references with field names and aliases, as well as array references containing scalar references to pass literal SQL and array reference references to pass literal SQL with bind values.</p>

<pre>  # &quot;SELECT foo AS bar FROM some_table&quot;
  $abstract-&gt;select('some_table', [[foo =&gt; 'bar']]);
  # &quot;SELECT foo, bar AS baz, yada FROM some_table&quot;
  $abstract-&gt;select('some_table', ['foo', [bar =&gt; 'baz'], 'yada']);
  # &quot;SELECT EXTRACT(EPOCH FROM foo) AS foo, bar FROM some_table&quot;
  $abstract-&gt;select('some_table', [\'extract(epoch from foo) AS foo', 'bar']);
  # &quot;SELECT 'test' AS foo, bar FROM some_table&quot;
  $abstract-&gt;select('some_table', [\['? AS foo', 'test'], 'bar']);
</pre> <h3>JOIN</h3>
<p>The $source argument now also accepts array references containing not only table names, but also array references with tables to generate &quot;JOIN&quot; clauses for.</p>

<pre>  # &quot;SELECT * FROM foo JOIN bar ON (bar.foo_id = foo.id)&quot;
  $abstract-&gt;select(['foo', ['bar', foo_id =&gt; 'id']]);
  # &quot;SELECT * FROM foo JOIN bar ON (foo.id = bar.foo_id)&quot;
  $abstract-&gt;select(['foo', ['bar', 'foo.id' =&gt; 'bar.foo_id']]);
  # &quot;SELECT * FROM a JOIN b ON (b.a_id = a.id) JOIN c ON (c.a_id = a.id)&quot;
  $abstract-&gt;select(['a', ['b', a_id =&gt; 'id'], ['c', a_id =&gt; 'id']]);
  # &quot;SELECT * FROM foo LEFT JOIN bar ON (bar.foo_id = foo.id)&quot;
  $abstract-&gt;select(['foo', [-left =&gt; 'bar', foo_id =&gt; 'id']]);
  # &quot;SELECT * FROM a LEFT JOIN b ON (b.a_id = a.id AND b.a_id2 = a.id2)&quot;
  $abstract-&gt;select(['a', [-left =&gt; 'b', a_id =&gt; 'id', a_id2 =&gt; 'id2']]);
</pre> <h3>ORDER BY</h3>
<p>Alternatively to the $order argument accepted by SQL::Abstract you can now also pass a hash reference with various options. This includes &quot;order_by&quot;, which takes the same values as the $order argument.</p>

<pre>  # &quot;SELECT * FROM some_table ORDER BY foo DESC&quot;
  $abstract-&gt;select('some_table', '*', undef, {order_by =&gt; {-desc =&gt; 'foo'}});
</pre> <h3>LIMIT/OFFSET</h3>
<p>The &quot;limit&quot; and &quot;offset&quot; options can be used to generate &quot;SELECT&quot; queries with &quot;LIMIT&quot; and &quot;OFFSET&quot; clauses.</p>

<pre>  # &quot;SELECT * FROM some_table LIMIT 10&quot;
  $abstract-&gt;select('some_table', '*', undef, {limit =&gt; 10});
  # &quot;SELECT * FROM some_table OFFSET 5&quot;
  $abstract-&gt;select('some_table', '*', undef, {offset =&gt; 5});
  # &quot;SELECT * FROM some_table LIMIT 10 OFFSET 5&quot;
  $abstract-&gt;select('some_table', '*', undef, {limit =&gt; 10, offset =&gt; 5});
</pre> <h3>GROUP BY</h3>
<p>The &quot;group_by&quot; option can be used to generate &quot;SELECT&quot; queries with &quot;GROUP BY&quot; clauses. So far, array references to pass a list of fields and scalar references to pass literal SQL are supported.</p>

<pre>  # &quot;SELECT * FROM some_table GROUP BY foo, bar&quot;
  $abstract-&gt;select('some_table', '*', undef, {group_by =&gt; ['foo', 'bar']});
  # &quot;SELECT * FROM some_table GROUP BY foo, bar&quot;
  $abstract-&gt;select('some_table', '*', undef, {group_by =&gt; \'foo, bar'});
</pre> <h3>HAVING</h3>
<p>The &quot;having&quot; option can be used to generate &quot;SELECT&quot; queries with &quot;HAVING&quot; clauses, which takes the same values as the $where argument.</p>

<pre>  # &quot;SELECT * FROM t GROUP BY a HAVING b = 'c'&quot;
  $abstract-&gt;select('t', '*', undef, {group_by =&gt; ['a'], having =&gt; {b =&gt; 'c'}});
</pre> <h3>FOR</h3>
<p>The &quot;for&quot; option can be used to generate &quot;SELECT&quot; queries with &quot;FOR&quot; clauses. So far, the scalar value &quot;update&quot; to pass &quot;UPDATE&quot; and scalar references to pass literal SQL are supported.</p>

<pre>  # &quot;SELECT * FROM some_table FOR UPDATE&quot;
  $abstract-&gt;select('some_table', '*', undef, {for =&gt; 'update'});
  # &quot;SELECT * FROM some_table FOR UPDATE SKIP LOCKED&quot;
  $abstract-&gt;select('some_table', '*', undef, {for =&gt; \'update skip locked'});
</pre> <h2>METHODS</h2>
<p>SQL::Abstract::Pg inherits all methods from SQL::Abstract.</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@cpan.org&quot;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014-2021, Sebastian Riedel and others.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>&lt;https://github.com/mojolicious/sql-abstract-pg&gt;, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
