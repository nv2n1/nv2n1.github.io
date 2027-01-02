---
title: "Mastodon::Listener(3)"
name: "mastodon-listener"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mastodon-listener/"
description: "Mastodon::Listener – Access the streaming API of a Mastodon server"
---

<p>Mastodon::Listener – Access the streaming API of a Mastodon server</p> <h2>SYNOPSIS</h2>
<pre><code>  # From Mastodon::Client
  my $listener = $client-&gt;stream( 'public' );
  # Or use it directly
  my $listener = Mastodon::Listener-&gt;new(
    url =&gt; 'https://mastodon.cloud/api/v1/streaming/public',
    access_token =&gt; $token,
    coerce_entities =&gt; 1,
  )
  $listener-&gt;on( update =&gt; sub {
    my ($listener, $status) = @_;
    printf "%s said: %s\n",
      $status-&gt;account-&gt;display_name,
      $status-&gt;content;
  });
  $listener-&gt;start;</code></pre><h2>DESCRIPTION</h2>
<p>A Mastodon::Listener object is created by calling the <b>stream</b> method from a Mastodon::Client, and it exists for the sole purpose of parsing a stream of events from a Mastodon server.</p>
<p>Mastodon::Listener objects inherit from Role::EventEmitter. Please refer to its documentation for details on how to register callbacks for the different events.</p>
<p>Once callbacks have been registered, the listener can be set in motion by calling its <b>start</b> method, which takes no arguments and never returns. The <b>stop</b> method can be called from within callbacks to disconnect from the stream.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>access_token</b></dt> 
<dd>The OAuth2 access token of your application, if authorization is needed. This is not needed for streaming from public timelines.</dd> 
<dt><b>api_version</b></dt> 
<dd>The API version to use. Defaults to 1.</dd> 
<dt><b>coerce_entities</b></dt> 
<dd>Whether JSON responses should be coerced into Mastodon::Entity objects. Currently defaults to false (but this will likely change in v0.01).</dd> 
<dt><b>instance</b></dt> 
<dd>The instance to use, as a Mastodon::Entity::Instance object. Will be coerced from a URL, and defaults to &quot;mastodon.social&quot;.</dd> 
<dt><b>stream</b></dt> 
<dd>The stream to use. Current valid streams are &quot;public&quot;, &quot;user&quot;, and tag timelines. To access a tag timeline, the argument to this value should begin with a hash character (&quot;#&quot;).</dd> 
<dt><b>url</b></dt> 
<dd>The full streaming URL to use. By default, it is constructed from the values in the <b>instance</b>, <b>api_version</b>, and <b>stream</b> attributes.</dd>
</dl> <h2>EVENTS</h2>
<dl> 
<dt><b>update</b></dt> 
<dd>A new status has appeared. Callback will be called with the listener and the new status.</dd> 
<dt><b>notification</b></dt> 
<dd>A new notification has appeared. Callback will be called with the listener and the new notification.</dd> 
<dt><b>delete</b></dt> 
<dd>A status has been deleted. Callback will be called with the listener and the ID of the deleted status.</dd> 
<dt><b>heartbeat</b></dt> 
<dd>A new &quot;:thump&quot; has been received from the server. This is mostly for debugging purposes.</dd> 
<dt><b>error</b></dt> 
<dd>Inherited from Role::EventEmitter, will be emitted when an error was found. The callback will be called with a fatal flag, an error message, and any relevant data as a single third arghument. <p>If the error event is triggered in response to a 4xx or 5xx error, the data payload will be an array reference with the response and request objects as received from Net::Async::HTTP.</p> </dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>José Joaquín Atria &lt;jjatria@cpan.org&gt;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by José Joaquín Atria.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
