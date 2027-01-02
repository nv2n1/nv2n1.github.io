---
title: "GraphQL::Plugin::Type::DateTime(3)"
name: "graphql-plugin-type-datetime"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-plugin-type-datetime/"
description: "GraphQL::Plugin::Type::DateTime – GraphQL DateTime scalar type"
---

<p>GraphQL::Plugin::Type::DateTime – GraphQL DateTime scalar type</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Schema;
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
<p>Implements a non-standard GraphQL scalar type that represents a point in time, canonically represented in ISO 8601 format, e.g. &quot;20171114T07:41:10&quot;.</p>
