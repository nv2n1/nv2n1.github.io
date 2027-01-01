---
title: "Mojo::Transaction::HTTP(3)"
name: "mojo-transaction-http"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-transaction-http/"
description: "Mojo::Transaction::HTTP – HTTP transaction"
---

<p>Mojo::Transaction::HTTP – HTTP transaction</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Transaction::HTTP;
  # Client
  my $tx = Mojo::Transaction::HTTP-&gt;new;
  $tx-&gt;req-&gt;method('GET');
  $tx-&gt;req-&gt;url-&gt;parse('http://example.com');
  $tx-&gt;req-&gt;headers-&gt;accept('application/json');
  say $tx-&gt;res-&gt;code;
  say $tx-&gt;res-&gt;headers-&gt;content_type;
  say $tx-&gt;res-&gt;body;
  say $tx-&gt;remote_address;
  # Server
  my $tx = Mojo::Transaction::HTTP-&gt;new;
  say $tx-&gt;req-&gt;method;
  say $tx-&gt;req-&gt;url-&gt;to_abs;
  say $tx-&gt;req-&gt;headers-&gt;accept;
  say $tx-&gt;remote_address;
  $tx-&gt;res-&gt;code(200);
  $tx-&gt;res-&gt;headers-&gt;content_type('text/plain');
  $tx-&gt;res-&gt;body('Hello World!');</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Transaction::HTTP is a container for HTTP transactions, based on RFC 7230 &lt;https://tools.ietf.org/html/rfc7230&gt; and RFC 7231 &lt;https://tools.ietf.org/html/rfc7231&gt;.</p> <h2>EVENTS</h2>
<p>Mojo::Transaction::HTTP inherits all events from Mojo::Transaction and can emit the following new ones.</p> <h3>request</h3>
<pre>  $tx-&gt;on(request =&gt; sub ($tx) {...});
</pre>
<p>Emitted when a request is ready and needs to be handled.</p>

<pre>  $tx-&gt;on(request =&gt; sub ($tx) { $tx-&gt;res-&gt;headers-&gt;header('X-Bender' =&gt; 'Bite my shiny metal ass!') });
</pre> <h3>resume</h3>
<pre>  $tx-&gt;on(resume =&gt; sub ($tx) {...});
</pre>
<p>Emitted when transaction is resumed.</p> <h3>unexpected</h3>
<pre>  $tx-&gt;on(unexpected =&gt; sub ($tx, $res) {...});
</pre>
<p>Emitted for unexpected &quot;1xx&quot; responses that will be ignored.</p>

<pre>  $tx-&gt;on(unexpected =&gt; sub ($tx) { $tx-&gt;res-&gt;on(finish =&gt; sub { say 'Follow-up response is finished.' }) });
</pre> <h2>ATTRIBUTES</h2>
<p>Mojo::Transaction::HTTP inherits all attributes from Mojo::Transaction and implements the following new ones.</p> <h3>previous</h3>
<pre>  my $previous = $tx-&gt;previous;
  $tx          = $tx-&gt;previous(Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>Previous transaction that triggered this follow-up transaction, usually a Mojo::Transaction::HTTP object.</p>

<pre>  # Paths of previous requests
  say $tx-&gt;previous-&gt;previous-&gt;req-&gt;url-&gt;path;
  say $tx-&gt;previous-&gt;req-&gt;url-&gt;path;
</pre> <h2>METHODS</h2>
<p>Mojo::Transaction::HTTP inherits all methods from Mojo::Transaction and implements the following new ones.</p> <h3>client_read</h3>
<pre>  $tx-&gt;client_read($bytes);
</pre>
<p>Read data client-side, used to implement user agents such as Mojo::UserAgent.</p> <h3>client_write</h3>
<pre>  my $bytes = $tx-&gt;client_write;
</pre>
<p>Write data client-side, used to implement user agents such as Mojo::UserAgent.</p> <h3>is_empty</h3>
<pre>  my $bool = $tx-&gt;is_empty;
</pre>
<p>Check transaction for &quot;HEAD&quot; request and &quot;1xx&quot;, 204 or 304 response.</p> <h3>keep_alive</h3>
<pre>  my $bool = $tx-&gt;keep_alive;
</pre>
<p>Check if connection can be kept alive.</p> <h3>redirects</h3>
<pre>  my $redirects = $tx-&gt;redirects;
</pre>
<p>Return an array reference with all previous transactions that preceded this follow-up transaction.</p>

<pre>  # Paths of all previous requests
  say $_-&gt;req-&gt;url-&gt;path for @{$tx-&gt;redirects};
</pre> <h3>resume</h3>
<pre>  $tx = $tx-&gt;resume;
</pre>
<p>Resume transaction.</p> <h3>server_read</h3>
<pre>  $tx-&gt;server_read($bytes);
</pre>
<p>Read data server-side, used to implement web servers such as Mojo::Server::Daemon.</p> <h3>server_write</h3>
<pre>  my $bytes = $tx-&gt;server_write;
</pre>
<p>Write data server-side, used to implement web servers such as Mojo::Server::Daemon.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
