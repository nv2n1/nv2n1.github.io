---
title: "GraphQL::Plugin::Convert::Test(3)"
name: "graphql-plugin-convert-test"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-plugin-convert-test/"
description: "GraphQL::Plugin::Convert::Test – GraphQL plugin test class"
---

<p>GraphQL::Plugin::Convert::Test – GraphQL plugin test class</p> <h2>SYNOPSIS</h2>
<pre><code>  package main;
  use GraphQL::Plugin::Convert::Test;
  use GraphQL::Execution qw(execute);
  my $converted = GraphQL::Plugin::Convert::Test-&gt;to_graphql;
  print execute(
    $converted-&gt;{schema}, '{helloWorld}', $converted-&gt;{root_value}
  )-&gt;{data}{helloWorld}, "\n";
  # show schema from shell
  perl -Maliased=GraphQL::Plugin::Convert::Test -e 'print Test-&gt;to_graphql-&gt;{schema}-&gt;to_doc'</code></pre><h2>DESCRIPTION</h2>
<p>Example class to allow testing of convert plugin consumers.</p> <h2>METHODS</h2>
<p>Produces a schema and root value that defines the top-level query field &quot;helloWorld&quot;. That will return the string &quot;Hello, world!&quot;.</p>
<p>Also has a mutation, &quot;echo&quot;, that takes a String &quot;s&quot;, and returns it.</p> <h3>to_graphql(@values)</h3>
<p>If the first value is true, it is a &quot;subscribe_resolver&quot;, enabling subscriptions in the generated schema. It will be returned as the relevant key in the hash-ref, suitable for being passed as the relevant arg to &quot;subscribe&quot; in GraphQL::Subscription. The schema will have a subscription field &quot;timedEcho&quot; that takes a String &quot;s&quot;, and should return it periodically, in a way determined by the subscription function.</p>
