---
title: "Mojo::UserAgent::Server(3)"
name: "mojo-useragent-server"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-useragent-server/"
description: "Mojo::UserAgent::Server – Application server"
---

<p>Mojo::UserAgent::Server – Application server</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::UserAgent::Server;
  my $server = Mojo::UserAgent::Server-&gt;new;
  say $server-&gt;url;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::UserAgent::Server is an embedded web server based on Mojo::Server::Daemon that processes requests for Mojo::UserAgent.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::UserAgent::Server implements the following attributes.</p> <h3>ioloop</h3>
<pre>  my $loop = $server-&gt;ioloop;
  $server  = $server-&gt;ioloop(Mojo::IOLoop-&gt;new);
</pre>
<p>Event loop object to use for I/O operations, defaults to the global Mojo::IOLoop singleton.</p> <h2>METHODS</h2>
<p>Mojo::UserAgent::Server inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>app</h3>
<pre>  my $app = Mojo::UserAgent::Server-&gt;app;
            Mojo::UserAgent::Server-&gt;app(Mojolicious-&gt;new);
  my $app = $server-&gt;app;
  $server = $server-&gt;app(Mojolicious-&gt;new);
</pre>
<p>Application this server handles, instance specific applications override the global default.</p>

<pre>  # Change application behavior
  $server-&gt;app-&gt;defaults(testing =&gt; 'oh yea!');
</pre> <h3>nb_url</h3>
<pre>  my $url = $server-&gt;nb_url;
  my $url = $server-&gt;nb_url('http');
  my $url = $server-&gt;nb_url('https');
</pre>
<p>Get absolute Mojo::URL object for server processing non-blocking requests with &quot;app&quot; and switch protocol if necessary.</p> <h3>restart</h3>
<pre>  $server-&gt;restart;
</pre>
<p>Restart server with new port.</p> <h3>url</h3>
<pre>  my $url = $server-&gt;url;
  my $url = $server-&gt;url('http');
  my $url = $server-&gt;url('https');
</pre>
<p>Get absolute Mojo::URL object for server processing blocking requests with &quot;app&quot; and switch protocol if necessary.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
