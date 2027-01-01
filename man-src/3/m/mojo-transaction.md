---
title: "Mojo::Transaction(3)"
name: "mojo-transaction"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-transaction/"
description: "Mojo::Transaction – Transaction base class"
---

<p>Mojo::Transaction – Transaction base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package Mojo::Transaction::MyTransaction;
  use Mojo::Base 'Mojo::Transaction';
  sub client_read  {...}
  sub client_write {...}
  sub server_read  {...}
  sub server_write {...}</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Transaction is an abstract base class for transactions, like Mojo::Transaction::HTTP and Mojo::Transaction::WebSocket.</p> <h2>EVENTS</h2>
<p>Mojo::Transaction inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>connection</h3>
<pre>  $tx-&gt;on(connection =&gt; sub ($tx, $connection) {...});
</pre>
<p>Emitted when a connection has been assigned to transaction.</p> <h3>finish</h3>
<pre>  $tx-&gt;on(finish =&gt; sub ($tx) {...});
</pre>
<p>Emitted when transaction is finished.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Transaction implements the following attributes.</p> <h3>kept_alive</h3>
<pre>  my $bool = $tx-&gt;kept_alive;
  $tx      = $tx-&gt;kept_alive($bool);
</pre>
<p>Connection has been kept alive.</p> <h3>local_address</h3>
<pre>  my $address = $tx-&gt;local_address;
  $tx         = $tx-&gt;local_address('127.0.0.1');
</pre>
<p>Local interface address.</p> <h3>local_port</h3>
<pre>  my $port = $tx-&gt;local_port;
  $tx      = $tx-&gt;local_port(8080);
</pre>
<p>Local interface port.</p> <h3>original_remote_address</h3>
<pre>  my $address = $tx-&gt;original_remote_address;
  $tx         = $tx-&gt;original_remote_address('127.0.0.1');
</pre>
<p>Remote interface address.</p> <h3>remote_port</h3>
<pre>  my $port = $tx-&gt;remote_port;
  $tx      = $tx-&gt;remote_port(8081);
</pre>
<p>Remote interface port.</p> <h3>req</h3>
<pre>  my $req = $tx-&gt;req;
  $tx     = $tx-&gt;req(Mojo::Message::Request-&gt;new);
</pre>
<p>HTTP request, defaults to a Mojo::Message::Request object.</p>

<pre>  # Access request information
  my $method = $tx-&gt;req-&gt;method;
  my $url    = $tx-&gt;req-&gt;url-&gt;to_abs;
  my $info   = $tx-&gt;req-&gt;url-&gt;to_abs-&gt;userinfo;
  my $host   = $tx-&gt;req-&gt;url-&gt;to_abs-&gt;host;
  my $agent  = $tx-&gt;req-&gt;headers-&gt;user_agent;
  my $custom = $tx-&gt;req-&gt;headers-&gt;header('Custom-Header');
  my $bytes  = $tx-&gt;req-&gt;body;
  my $str    = $tx-&gt;req-&gt;text;
  my $hash   = $tx-&gt;req-&gt;params-&gt;to_hash;
  my $all    = $tx-&gt;req-&gt;uploads;
  my $value  = $tx-&gt;req-&gt;json;
  my $foo    = $tx-&gt;req-&gt;json('/23/foo');
  my $dom    = $tx-&gt;req-&gt;dom;
  my $bar    = $tx-&gt;req-&gt;dom('div.bar')-&gt;first-&gt;text;
</pre> <h3>res</h3>
<pre>  my $res = $tx-&gt;res;
  $tx     = $tx-&gt;res(Mojo::Message::Response-&gt;new);
</pre>
<p>HTTP response, defaults to a Mojo::Message::Response object.</p>

<pre>  # Access response information
  my $code    = $tx-&gt;res-&gt;code;
  my $message = $tx-&gt;res-&gt;message;
  my $server  = $tx-&gt;res-&gt;headers-&gt;server;
  my $custom  = $tx-&gt;res-&gt;headers-&gt;header('Custom-Header');
  my $bytes   = $tx-&gt;res-&gt;body;
  my $str     = $tx-&gt;res-&gt;text;
  my $value   = $tx-&gt;res-&gt;json;
  my $foo     = $tx-&gt;res-&gt;json('/23/foo');
  my $dom     = $tx-&gt;res-&gt;dom;
  my $bar     = $tx-&gt;res-&gt;dom('div.bar')-&gt;first-&gt;text;
</pre> <h2>METHODS</h2>
<p>Mojo::Transaction inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>client_read</h3>
<pre>  $tx-&gt;client_read($bytes);
</pre>
<p>Read data client-side, used to implement user agents such as Mojo::UserAgent. Meant to be overloaded in a subclass.</p> <h3>client_write</h3>
<pre>  my $bytes = $tx-&gt;client_write;
</pre>
<p>Write data client-side, used to implement user agents such as Mojo::UserAgent. Meant to be overloaded in a subclass.</p> <h3>closed</h3>
<pre>  $tx = $tx-&gt;closed;
</pre>
<p>Same as &quot;completed&quot;, but also indicates that all transaction data has been sent.</p> <h3>completed</h3>
<pre>  $tx = $tx-&gt;completed;
</pre>
<p>Low-level method to finalize transaction.</p> <h3>connection</h3>
<pre>  my $id = $tx-&gt;connection;
  $tx    = $tx-&gt;connection($id);
</pre>
<p>Connection identifier.</p> <h3>error</h3>
<pre>  my $err = $tx-&gt;error;
</pre>
<p>Get request or response error and return &quot;undef&quot; if there is no error.</p>

<pre>  # Longer version
  my $err = $tx-&gt;req-&gt;error || $tx-&gt;res-&gt;error;
  # Check for 4xx/5xx response and connection errors
  if (my $err = $tx-&gt;error) {
    die &quot;$err-&gt;{code} response: $err-&gt;{message}&quot; if $err-&gt;{code};
    die &quot;Connection error: $err-&gt;{message}&quot;;
  }
</pre> <h3>is_finished</h3>
<pre>  my $bool = $tx-&gt;is_finished;
</pre>
<p>Check if transaction is finished.</p> <h3>is_websocket</h3>
<pre>  my $bool = $tx-&gt;is_websocket;
</pre>
<p>False, this is not a Mojo::Transaction::WebSocket object.</p> <h3>remote_address</h3>
<pre>  my $address = $tx-&gt;remote_address;
  $tx         = $tx-&gt;remote_address('127.0.0.1');
</pre>
<p>Same as &quot;original_remote_address&quot; unless &quot;req&quot; has been performed via a &quot;reverse_proxy&quot; in Mojo::Message::Request. If so then the last value of &quot;X-Forwarded-For&quot; header is returned. Additionally if &quot;trusted_proxies&quot; in Mojo::Message::Request are also provided then the original address must be trusted and any &quot;X-Forwarded-For&quot; entries that are trusted are ignored, returning the last untrusted address or the first address if all are trusted.</p> <h3>result</h3>
<pre>  my $res = $tx-&gt;result;
</pre>
<p>Returns the Mojo::Message::Response object from &quot;res&quot; or dies if a connection error has occurred.</p>

<pre>  # Fine grained response handling (dies on connection errors)
  my $res = $tx-&gt;result;
  if    ($res-&gt;is_success)  { say $res-&gt;body }
  elsif ($res-&gt;is_error)    { say $res-&gt;message }
  elsif ($res-&gt;code == 301) { say $res-&gt;headers-&gt;location }
  else                      { say 'Whatever...' }
</pre> <h3>server_read</h3>
<pre>  $tx-&gt;server_read($bytes);
</pre>
<p>Read data server-side, used to implement web servers such as Mojo::Server::Daemon. Meant to be overloaded in a subclass.</p> <h3>server_write</h3>
<pre>  my $bytes = $tx-&gt;server_write;
</pre>
<p>Write data server-side, used to implement web servers such as Mojo::Server::Daemon. Meant to be overloaded in a subclass.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
