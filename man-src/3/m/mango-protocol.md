---
title: "Mango::Protocol(3)"
name: "mango-protocol"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango-protocol/"
description: "Mango::Protocol – The MongoDB wire protocol"
---

<p>Mango::Protocol – The MongoDB wire protocol</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango::Protocol;
  my $protocol = Mango::Protocol-&gt;new;
  my $bytes    = $protocol-&gt;query(1, 'foo', {}, 0, 10, {}, {});</code></pre><h2>DESCRIPTION</h2>
<p>Mango::Protocol is a minimalistic implementation of the MongoDB wire protocol.</p> <h2>METHODS</h2>
<p>Mango::Protocol inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>build_get_more</h3>
<pre>  my $bytes = $protocol-&gt;build_get_more($id, $name, $return, $cursor);
</pre>
<p>Build message for &quot;GET_MORE&quot; operation.</p> <h3>build_kill_cursors</h3>
<pre>  my $bytes = $protocol-&gt;build_kill_cursors($id, @ids);
</pre>
<p>Build message for &quot;KILL_CURSORS&quot; operation.</p> <h3>build_query</h3>
<pre>  my $bytes = $protocol-&gt;build_query($id, $name, $flags, $skip, $return,
    $query, $fields);
</pre>
<p>Build message for &quot;QUERY&quot; operation.</p> <h3>command_error</h3>
<pre>  my $err = $protocol-&gt;command_error($doc);
</pre>
<p>Check document for command error.</p> <h3>next_id</h3>
<pre>  my $id = $protocol-&gt;next_id(23);
</pre>
<p>Generate next id.</p> <h3>parse_reply</h3>
<pre>  my $reply = $protocol-&gt;parse_reply(\$str);
</pre>
<p>Extract and parse &quot;reply&quot; message.</p> <h3>query_failure</h3>
<pre>  my $err = $protocol-&gt;query_failure($reply);
</pre>
<p>Check reply for query failure.</p> <h3>write_error</h3>
<pre>  my $err = $protocol-&gt;write_error($doc);
</pre>
<p>Check document for write error.</p> <h2>SEE ALSO</h2>
<p>Mango, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
