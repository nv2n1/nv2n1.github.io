---
title: "GraphQL::AsyncIterator(3)"
name: "graphql-asynciterator"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-asynciterator/"
description: "GraphQL::AsyncIterator – iterator objects that return promise to next result"
---

<p>GraphQL::AsyncIterator – iterator objects that return promise to next result</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::AsyncIterator;
  my $i = GraphQL::AsyncIterator-&gt;new(
    promise_code =&gt; $pc,
  );
  # also works when publish happens before next_p called
  my $promised_value = $i-&gt;next_p;
  $i-&gt;publish('hi'); # now $promised_value will be fulfilled
  $i-&gt;close_tap; # now next_p will return undef</code></pre><h2>DESCRIPTION</h2>
<p>Encapsulates the asynchronous event-handling needed for the publish/subscribe behaviour needed by GraphQL::Subscription.</p> <h2>ATTRIBUTES</h2> <h3>promise_code</h3>
<p>A hash-ref matching &quot;PromiseCode&quot; in GraphQL::Type::Library, which must provide the &quot;new&quot; key.</p> <h2>METHODS</h2> <h3>publish(@values)</h3>
<p>Resolves the relevant promise with @values.</p> <h3>error(@values)</h3>
<p>Rejects the relevant promise with @values.</p> <h3>next_p</h3>
<p>Returns either a &quot;Promise&quot; in GraphQL::Type::Library of the next value, or &quot;undef&quot; when closed off. Do not call this if a previous promised next value has not been settled, as a queue is not maintained.</p>
<p>The promise will have each of the sets of handlers added by &quot;map_then&quot; appended.</p> <h3>close_tap</h3>
<p>Switch to being closed off. &quot;next_p&quot; will return &quot;undef&quot; as soon as it runs out of &quot;publish&quot;ed values. &quot;publish&quot; will throw an exception. <b>NB</b> This will not cause the settling of any outstanding promise returned by &quot;next_p&quot;.</p> <h3>map_then($then, $catch)</h3>
<p>Adds the handlers to this object's list of handlers, which will be attached to promises returned by &quot;next_p&quot;. Returns self.</p>
