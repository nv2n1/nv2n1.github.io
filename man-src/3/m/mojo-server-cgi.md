---
title: "Mojo::Server::CGI(3)"
name: "mojo-server-cgi"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-server-cgi/"
description: "Mojo::Server::CGI – CGI server"
---

<p>Mojo::Server::CGI – CGI server</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Server::CGI;
  my $cgi = Mojo::Server::CGI-&gt;new;
  $cgi-&gt;unsubscribe('request')-&gt;on(request =&gt; sub ($cgi, $tx) {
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
  $cgi-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Server::CGI is a simple and portable implementation of RFC 3875 &lt;https://tools.ietf.org/html/rfc3875&gt;.</p>
<p>See &quot;DEPLOYMENT&quot; in Mojolicious::Guides::Cookbook for more.</p> <h2>EVENTS</h2>
<p>Mojo::Server::CGI inherits all events from Mojo::Server.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Server::CGI inherits all attributes from Mojo::Server and implements the following new ones.</p> <h3>nph</h3>
<pre>  my $bool = $cgi-&gt;nph;
  $cgi     = $cgi-&gt;nph($bool);
</pre>
<p>Activate non-parsed header mode.</p> <h2>METHODS</h2>
<p>Mojo::Server::CGI inherits all methods from Mojo::Server and implements the following new ones.</p> <h3>run</h3>
<pre>  my $status = $cgi-&gt;run;
</pre>
<p>Run CGI.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
