---
title: "Mojo::IOLoop::TLS(3)"
name: "mojo-ioloop-tls"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-ioloop-tls/"
description: "Mojo::IOLoop::TLS – Non-blocking TLS handshake"
---

<p>Mojo::IOLoop::TLS – Non-blocking TLS handshake</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::IOLoop::TLS;
  # Negotiate TLS
  my $tls = Mojo::IOLoop::TLS-&gt;new($old_handle);
  $tls-&gt;on(upgrade =&gt; sub ($tls, $new_handle) {...});
  $tls-&gt;on(error =&gt; sub ($tls, $err) {...});
  $tls-&gt;negotiate(server =&gt; 1, tls_version =&gt; 'TLSv1_2');
  # Start reactor if necessary
  $tls-&gt;reactor-&gt;start unless $tls-&gt;reactor-&gt;is_running;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::IOLoop::TLS negotiates TLS for Mojo::IOLoop.</p> <h2>EVENTS</h2>
<p>Mojo::IOLoop::TLS inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>upgrade</h3>
<pre>  $tls-&gt;on(upgrade =&gt; sub ($tls, $handle) {...});
</pre>
<p>Emitted once TLS has been negotiated.</p> <h3>error</h3>
<pre>  $tls-&gt;on(error =&gt; sub ($tls, $err) {...});
</pre>
<p>Emitted if an error occurs during negotiation, fatal if unhandled.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::IOLoop::TLS implements the following attributes.</p> <h3>reactor</h3>
<pre>  my $reactor = $tls-&gt;reactor;
  $tls        = $tls-&gt;reactor(Mojo::Reactor::Poll-&gt;new);
</pre>
<p>Low-level event reactor, defaults to the &quot;reactor&quot; attribute value of the global Mojo::IOLoop singleton. Note that this attribute is weakened.</p> <h2>METHODS</h2>
<p>Mojo::IOLoop::TLS inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>can_tls</h3>
<pre>  my $bool = Mojo::IOLoop::TLS-&gt;can_tls;
</pre>
<p>True if IO::Socket::SSL 2.009+ is installed and TLS support enabled.</p> <h3>negotiate</h3>
<pre>  $tls-&gt;negotiate(server =&gt; 1, tls_version =&gt; 'TLSv1_2');
  $tls-&gt;negotiate({server =&gt; 1, tls_version =&gt; 'TLSv1_2'});
</pre>
<p>Negotiate TLS.</p>
<p>These options are currently available:</p>
<dl> 
<dt>server</dt> 
<dd> <pre>  server =&gt; 1
    </pre> <p>Negotiate TLS from the server-side, defaults to the client-side.</p> </dd> 
<dt>tls_ca</dt> 
<dd> <pre>  tls_ca =&gt; '/etc/tls/ca.crt'
    </pre> <p>Path to TLS certificate authority file.</p> </dd> 
<dt>tls_cert</dt> 
<dd> <pre>  tls_cert =&gt; '/etc/tls/server.crt'
  tls_cert =&gt; {'mojolicious.org' =&gt; '/etc/tls/mojo.crt'}
    </pre> <p>Path to the TLS cert file, defaults to a built-in test certificate on the server-side.</p> </dd> 
<dt>tls_key</dt> 
<dd> <pre>  tls_key =&gt; '/etc/tls/server.key'
  tls_key =&gt; {'mojolicious.org' =&gt; '/etc/tls/mojo.key'}
    </pre> <p>Path to the TLS key file, defaults to a built-in test key on the server-side.</p> </dd> 
<dt>tls_options</dt> 
<dd> <pre>  tls_options =&gt; {SSL_alpn_protocols =&gt; ['foo', 'bar'], SSL_verify_mode =&gt; 0x00, SSL_version =&gt; 'TLSv1_2'}
    </pre> <p>Additional options for IO::Socket::SSL.</p> </dd>
</dl> <h3>new</h3>
<pre>  my $tls = Mojo::IOLoop::TLS-&gt;new($handle);
</pre>
<p>Construct a new Mojo::IOLoop::Stream object.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
