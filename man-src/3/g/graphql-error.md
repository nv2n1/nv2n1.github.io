---
title: "GraphQL::Error(3)"
name: "graphql-error"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-error/"
description: "GraphQL::Error – GraphQL error object"
---

<p>GraphQL::Error – GraphQL error object</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Error;
  die GraphQL::Error-&gt;new(message =&gt; 'Something is not right...');</code></pre><h2>DESCRIPTION</h2>
<p>Class implementing GraphQL error object.</p> <h2>ATTRIBUTES</h2> <h3>message</h3> <h3>original_error</h3>
<p>If there is an original error to be preserved.</p> <h3>locations</h3>
<p>Array-ref of &quot;DocumentLocation&quot; in GraphQL::Type::Librarys.</p> <h3>path</h3>
<p>Array-ref of &quot;StrNameValid&quot; in GraphQL::Type::Librarys or &quot;Int&quot;s describing the path from the top operation (being either fields, or a List offset).</p> <h3>extensions</h3>
<p>Hash-ref of &quot;JSONable&quot; in GraphQL::Type::Librarys providing additional information.</p> <h2>METHODS</h2> <h3>is</h3>
<p>Is the supplied scalar an error object?</p> <h3>coerce</h3>
<p>If supplied scalar is an error object, return. If not, return one with it as message. If an object, message will be stringified version of that, it will be preserved as &quot;original_error&quot;.</p> <h3>but</h3>
<p>Returns a copy of the error object, but with the given properties (as with a &quot;new&quot; method, not coincidentally) overriding the existing ones.</p> <h3>to_string</h3>
<p>Converts to string.</p> <h3>to_json</h3>
<p>Converts to a JSON-able hash, in the format to send back as a member of the &quot;errors&quot; array in the results.</p>
