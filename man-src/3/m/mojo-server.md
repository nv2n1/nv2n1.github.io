---
title: "Mojo::Server(3)"
name: "mojo-server"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-server/"
description: "Mojo::Server – HTTP/WebSocket server base class"
---

<p>Mojo::Server – HTTP/WebSocket server base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package Mojo::Server::MyServer;
  use Mojo::Base 'Mojo::Server', -signatures;
  sub run ($self) {
    # Get a transaction
    my $tx = $self-&gt;build_tx;
    # Emit "request" event
    $self-&gt;emit(request =&gt; $tx);
  }</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Server is an abstract base class for HTTP/WebSocket servers and server interfaces, like Mojo::Server::CGI, Mojo::Server::Daemon, Mojo::Server::Hypnotoad, Mojo::Server::Morbo, Mojo::Server::Prefork and Mojo::Server::PSGI.</p> <h2>EVENTS</h2>
<p>Mojo::Server inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>request</h3>
<pre>  $server-&gt;on(request =&gt; sub ($server, $tx) {...});
</pre>
<p>Emitted when a request is ready and needs to be handled.</p>

<pre>  $server-&gt;on(request =&gt; sub ($server, $tx) {
    $tx-&gt;res-&gt;code(200);
    $tx-&gt;res-&gt;headers-&gt;content_type('text/plain');
    $tx-&gt;res-&gt;body('Hello World!');
    $tx-&gt;resume;
  });
</pre> <h2>ATTRIBUTES</h2>
<p>Mojo::Server implements the following attributes.</p> <h3>app</h3>
<pre>  my $app = $server-&gt;app;
  $server = $server-&gt;app(MojoSubclass-&gt;new);
</pre>
<p>Application this server handles, defaults to a Mojo::HelloWorld object.</p> <h3>reverse_proxy</h3>
<pre>  my $bool = $server-&gt;reverse_proxy;
  $server  = $server-&gt;reverse_proxy($bool);
</pre>
<p>This server operates behind a reverse proxy, defaults to the value of the &quot;MOJO_REVERSE_PROXY&quot; environment variable or true if &quot;trusted_proxies&quot; is not empty.</p> <h3>trusted_proxies</h3>
<pre>  my $proxies = $server-&gt;trusted_proxies;
  $server     = $server-&gt;trusted_proxies(['10.0.0.0/8', '127.0.0.1', '172.16.0.0/12', '192.168.0.0/16', 'fc00::/7']);
</pre>
<p>This server expects requests from trusted reverse proxies, defaults to the value of the &quot;MOJO_TRUSTED_PROXIES&quot; environment variable split on commas with optional whitespace. These proxies should be addresses or networks in CIDR form.</p> <h2>METHODS</h2>
<p>Mojo::Server inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>build_app</h3>
<pre>  my $app = $server-&gt;build_app('MyApp');
  my $app = $server-&gt;build_app('MyApp', log =&gt; Mojo::Log-&gt;new);
  my $app = $server-&gt;build_app('MyApp', {log =&gt; Mojo::Log-&gt;new});
</pre>
<p>Build application from class and assign it to &quot;app&quot;.</p> <h3>build_tx</h3>
<pre>  my $tx = $server-&gt;build_tx;
</pre>
<p>Let application build a transaction.</p> <h3>daemonize</h3>
<pre>  $server-&gt;daemonize;
</pre>
<p>Daemonize server process.</p> <h3>load_app</h3>
<pre>  my $app = $server-&gt;load_app('/home/sri/myapp.pl');
  my $app = $server-&gt;load_app('/home/sri/myapp.pl', log =&gt; Mojo::Log-&gt;new);
  my $app = $server-&gt;load_app('/home/sri/myapp.pl', {log =&gt; Mojo::Log-&gt;new});
</pre>
<p>Load application from script and assign it to &quot;app&quot;.</p>

<pre>  say Mojo::Server-&gt;new-&gt;load_app('./myapp.pl')-&gt;home;
</pre> <h3>new</h3>
<pre>  my $server = Mojo::Server-&gt;new;
  my $server = Mojo::Server-&gt;new(reverse_proxy =&gt; 1);
  my $server = Mojo::Server-&gt;new({reverse_proxy =&gt; 1});
</pre>
<p>Construct a new Mojo::Server object and subscribe to &quot;request&quot; event with default request handling.</p> <h3>run</h3>
<pre>  $server-&gt;run;
</pre>
<p>Run server. Meant to be overloaded in a subclass.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
