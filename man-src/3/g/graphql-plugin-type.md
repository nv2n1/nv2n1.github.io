---
title: "GraphQL::Plugin::Type(3)"
name: "graphql-plugin-type"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-plugin-type/"
description: "GraphQL::Plugin::Type – GraphQL plugins implementing types"
---

<p>GraphQL::Plugin::Type – GraphQL plugins implementing types</p> <h2>SYNOPSIS</h2>
<pre><code>  package GraphQL::Plugin::Type::DateTime;
  use Moo;
  extends qw(GraphQL::Plugin::Type);
  my $iso8601 = DateTime::Format::ISO8601-&gt;new;
  GraphQL::Plugin::Type-&gt;register(
    GraphQL::Type::Scalar-&gt;new(
      name =&gt; 'DateTime',
      serialize =&gt; sub { return if !defined $_[0]; $_[0].'' },
      parse_value =&gt; sub { return if !defined $_[0]; $iso8601-&gt;parse_datetime(@_); },
    )
  );
  1;
  package main;
  use GraphQL::Schema;
  use GraphQL::Plugin::Type::DateTime;
  use GraphQL::Execution qw(execute);
  my $schema = GraphQL::Schema-&gt;from_doc(&lt;&lt;'EOF');
  type Query { dateTimeNow: DateTime }
  EOF
  post '/graphql' =&gt; sub {
    send_as JSON =&gt; execute(
      $schema,
      body_parameters-&gt;{query},
      { dateTimeNow =&gt; sub { DateTime-&gt;now } },
      undef,
      body_parameters-&gt;{variables},
      body_parameters-&gt;{operationName},
      undef,
    );
  };</code></pre><h2>DESCRIPTION</h2>
<p>Class implementing the scheme by which additional GraphQL type classes can be implemented.</p>
<p>The author considers this is only worth doing for scalars, and indeed this scheme is (now) how the non-standard &quot;DateTime&quot; is implemented in graphql-perl. If one wants to create other types (GraphQL::Type::Object, GraphQL::Type::InputObject, etc), then the Schema Definition Language is already available. However, any type can be registered with the &quot;register&quot; method, and will be automatically available to GraphQL::Schema objects with no additional code.</p> <h2>METHODS</h2> <h3>register($graphql_type)</h3>
<p>When called with a GraphQL::Type subclass, will register it, otherwise dies.</p> <h3>registered</h3>
<p>Returns a list of registered classes.</p>
