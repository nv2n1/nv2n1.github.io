---
title: "GraphQL::Plugin::Convert(3)"
name: "graphql-plugin-convert"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-plugin-convert/"
description: "GraphQL::Plugin::Convert – GraphQL plugin API abstract class"
---

<p>GraphQL::Plugin::Convert – GraphQL plugin API abstract class</p> <h2>SYNOPSIS</h2>
<pre><code>  package GraphQL::Plugin::Convert::DBIC;
  use Moo;
  extends qw(GraphQL::Plugin::Convert);
  # ...
  package main;
  use Mojolicious::Lite;
  use Schema;
  use GraphQL::Plugin::Convert::DBIC;
  helper db =&gt; sub { Schema-&gt;connect('dbi:SQLite:test.db') };
  my $converted = GraphQL::Plugin::Convert::DBIC-&gt;to_graphql(sub { app-&gt;db });
  plugin GraphQL =&gt; {
    map { $_ =&gt; $converted-&gt;{$_} }
      qw(schema resolver root_value subscribe_resolver)
  };
  # OR, for knowledgeable consumers of GraphQL::Plugin::Convert APIs:
  package main;
  use Mojolicious::Lite;
  use Schema;
  helper db =&gt; sub { Schema-&gt;connect('dbi:SQLite:test.db') };
  plugin GraphQL =&gt; { convert =&gt; [ 'DBIC', sub { app-&gt;db } ] };</code></pre><h2>DESCRIPTION</h2>
<p>Abstract class for other GraphQL type classes to inherit from and implement.</p> <h2>METHODS</h2> <h3>to_graphql(@values)</h3>
<p>When called with suitable values (as defined by the implementing class), will return a hash-ref with these keys:</p>
<dl> 
<dt>schema</dt> 
<dd>A GraphQL::Schema.</dd> 
<dt>resolver</dt> 
<dd>A code-ref suitable for using as a resolver by &quot;execute&quot; in GraphQL::Execution. Optional.</dd> 
<dt>root_value</dt> 
<dd>A hash-ref suitable for using as a $root_value by &quot;execute&quot; in GraphQL::Execution. Optional.</dd> 
<dt>subscribe_resolver</dt> 
<dd>A code-ref suitable for using as a $subscribe_resolver by &quot;subscribe&quot; in GraphQL::Subscription. Optional.</dd>
</dl> <h3>from_graphql</h3>
<p>When called with a hash-ref shaped as above, with at least a &quot;schema&quot; key with a GraphQL::Schema, returns some value(s). Optional to implement. If the plugin does implement this, allows conversion from a GraphQL schema to that plugin's domain.</p>
