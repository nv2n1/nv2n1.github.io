---
title: "GraphQL::Debug(3)"
name: "graphql-debug"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-debug/"
description: "GraphQL::Debug – debug GraphQL"
---

<p>GraphQL::Debug – debug GraphQL</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Debug qw(_debug);
  use constant DEBUG =&gt; $ENV{GRAPHQL_DEBUG};
  DEBUG and _debug('current_function', $value1, $value2);</code></pre><h2>DESCRIPTION</h2>
<p>Creates debugging output when called. Intended to have its calls optimised out when debugging not sought, using the construct shown above. The values given will be passed through &quot;Dumper&quot; in Data::Dumper.</p>
