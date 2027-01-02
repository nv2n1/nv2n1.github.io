---
title: "GraphQL::PubSub(3)"
name: "graphql-pubsub"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-pubsub/"
description: "GraphQL::PubSub – publish/subscribe"
---

<p>GraphQL::PubSub – publish/subscribe</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::PubSub;
  my $pubsub = GraphQL::PubSub-&gt;new;
  $pubsub-&gt;subscribe('channel1', \&amp;callback);
  $pubsub-&gt;publish('channel1', 1);
  $pubsub-&gt;unsubscribe('channel1', \&amp;callback);</code></pre><h2>DESCRIPTION</h2>
<p>Encapsulates the publish/subscribe logic needed by GraphQL::Subscription.</p> <h2>METHODS</h2> <h3>subscribe($channel, \&amp;callback[, \&amp;error_callback])</h3>
<p>Registers the given callback on the given channel.</p>
<p>The optional second &quot;error&quot; callback is called as a method on the object when an exception is thrown by the first callback. If not given, the default is for the subscription to be cancelled with &quot;unsubscribe&quot;. The error callback will be called with values of the channel, the original callback (to enable unsubscribing), the exception thrown, then the values passed to the original callback. Any exceptions will be ignored.</p> <h3>unsubscribe($channel, \&amp;callback)</h3>
<p>Removes the given callback from the given channel.</p> <h3>publish($channel, @values)</h3>
<p>Calls each callback registered on the given channel, with the given values.</p>
