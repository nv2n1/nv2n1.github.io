---
title: "Net::Stomp::Frame(3)"
name: "net-stomp-frame"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-stomp-frame/"
description: "Net::Stomp::Frame – A STOMP Frame"
---

<p>Net::Stomp::Frame – A STOMP Frame</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Stomp::Frame;
  my $frame = Net::Stomp::Frame-&gt;new( {
    command =&gt; $command,
    headers =&gt; $headers,
    body    =&gt; $body,
  } );
  my $frame  = Net::Stomp::Frame-&gt;parse($string);
  my $string = $frame-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>This module encapulates a Stomp frame.</p>
<p>A Stomp frame consists of a command, a series of headers and a body.</p>
<p>For details on the protocol see &lt;https://stomp.github.io/&gt;.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new Net::Stomp::Frame object:</p>

<pre>  my $frame = Net::Stomp::Frame-&gt;new( {
    command =&gt; $command,
    headers =&gt; $headers,
    body    =&gt; $body,
  } );
</pre> <h3>parse</h3>
<p>Create a new Net::Somp::Frame given a string containing the serialised frame:</p>

<pre>  my $frame  = Net::Stomp::Frame-&gt;parse($string);
</pre> <h3>as_string</h3>
<p>Create a string containing the serialised frame representing the frame:</p>

<pre>  my $string = $frame-&gt;as_string;
</pre> <h3>command</h3>
<p>Get or set the frame command.</p> <h3>body</h3>
<p>Get or set the frame body.</p> <h3>headers</h3>
<p>Get or set the frame headers, as a hashref. All following methods are just shortcuts into this hashref.</p> <h3>destination</h3>
<p>Get or set the &quot;destination&quot; header.</p> <h3>content_type</h3>
<p>Get or set the &quot;content-type&quot; header.</p> <h3>content_length</h3>
<p>Get or set the &quot;content-length&quot; header.</p> <h3>exchange</h3>
<p>Get or set the &quot;exchange&quot; header.</p> <h3>message_id</h3>
<p>Get or set the &quot;message-id&quot; header.</p> <h3>reply_to</h3>
<p>Get or set the &quot;reply-to&quot; header.</p> <h2>SEE ALSO</h2>
<p>Net::Stomp.</p> <h2>AUTHOR</h2>
<p>Leon Brocard &lt;acme@astray.com&gt;.</p> <h2>CONTRIBUTORS</h2>
<p>Gianni Ceccarelli &lt;dakkar@thenautilus.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, Leon Brocard</p>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
