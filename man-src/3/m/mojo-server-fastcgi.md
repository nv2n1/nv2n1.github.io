---
title: "Mojo::Server::FastCGI(3)"
name: "mojo-server-fastcgi"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-server-fastcgi/"
description: "Mojo::Server::FastCGI – FastCGI Server"
---

<p>Mojo::Server::FastCGI – FastCGI Server</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Server::FastCGI;
  my $fcgi = Mojo::Server::FastCGI-&gt;new;
  $fcgi-&gt;on_request(sub {
    my ($self, $tx) = @_;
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
  $fcgi-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Server::FastCGI is a portable pure-Perl FastCGI implementation as described in the &quot;FastCGI Specification&quot;.</p>
<p>See Mojolicious::Guides::Cookbook for deployment recipes.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Server::FastCGI inherits all attributes from Mojo::Server.</p> <h2>METHODS</h2>
<p>Mojo::Server::FastCGI inherits all methods from Mojo::Server and implements the following new ones.</p> <h3>&quot;accept_connection&quot;</h3>
<pre>  my $c = $fcgi-&gt;accept_connection;
</pre>
<p>Accept FastCGI connection.</p> <h3>&quot;read_record&quot;</h3>
<pre>  my ($type, $id, $body) = $fcgi-&gt;read_record($c);
</pre>
<p>Parse FastCGI record.</p> <h3>&quot;read_request&quot;</h3>
<pre>  my $tx = $fcgi-&gt;read_request($c);
</pre>
<p>Parse FastCGI request.</p> <h3>&quot;role_name&quot;</h3>
<pre>  my $name = $fcgi-&gt;role_name(3);
</pre>
<p>FastCGI role name.</p> <h3>&quot;role_number&quot;</h3>
<pre>  my $number = $fcgi-&gt;role_number('FILTER');
</pre>
<p>FastCGI role number.</p> <h3>&quot;run&quot;</h3>
<pre>  $fcgi-&gt;run;
</pre>
<p>Start FastCGI.</p> <h3>&quot;type_name&quot;</h3>
<pre>  my $name = $fcgi-&gt;type_name(5);
</pre>
<p>FastCGI type name.</p> <h3>&quot;type_number&quot;</h3>
<pre>  my $number = $fcgi-&gt;type_number('STDIN');
</pre>
<p>FastCGI type number.</p> <h3>&quot;write_records&quot;</h3>
<pre>  $fcgi-&gt;write_record($c, 'STDOUT', $id, 'HTTP/1.1 200 OK');
</pre>
<p>Write FastCGI record.</p> <h3>&quot;write_response&quot;</h3>
<pre>  $fcgi-&gt;write_response($tx);
</pre>
<p>Write FastCGI response.</p> <h2>DEBUGGING</h2>
<p>You can set the &quot;MOJO_FASTCGI_DEBUG&quot; environment variable to get some advanced diagnostics information sent to the Mojo logger as &quot;debug&quot; messages.</p>

<pre>  MOJO_FASTCGI_DEBUG=1
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
