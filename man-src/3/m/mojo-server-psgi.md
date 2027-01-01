---
title: "Mojo::Server::PSGI(3)"
name: "mojo-server-psgi"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-server-psgi/"
description: "Mojo::Server::PSGI – PSGI server"
---

<p>Mojo::Server::PSGI – PSGI server</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Server::PSGI;
  my $psgi = Mojo::Server::PSGI-&gt;new;
  $psgi-&gt;unsubscribe('request')-&gt;on(request =&gt; sub ($psgi, $tx) {
    # Request
    my $method = $tx-&gt;req-&gt;method;
    my $path   = $tx-&gt;req-&gt;url-&gt;path;
    # Response
    $tx-&gt;res-&gt;code(200);
    $tx-&gt;res-&gt;headers-&gt;content_type('text/plain');
    $tx-&gt;res-&gt;body("$method request for $path!");
    # Resume transaction
    $tx-&gt;resume;
  });
  my $app = $psgi-&gt;to_psgi_app;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Server::PSGI allows Mojolicious applications to run on all PSGI compatible servers.</p>
<p>See &quot;DEPLOYMENT&quot; in Mojolicious::Guides::Cookbook for more.</p> <h2>EVENTS</h2>
<p>Mojo::Server::PSGI inherits all events from Mojo::Server.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Server::PSGI inherits all attributes from Mojo::Server.</p> <h2>METHODS</h2>
<p>Mojo::Server::PSGI inherits all methods from Mojo::Server and implements the following new ones.</p> <h3>run</h3>
<pre>  my $res = $psgi-&gt;run($env);
</pre>
<p>Run PSGI.</p> <h3>to_psgi_app</h3>
<pre>  my $app = $psgi-&gt;to_psgi_app;
</pre>
<p>Turn Mojolicious application into PSGI application.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
