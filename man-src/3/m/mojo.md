---
title: "Mojo(3)"
name: "mojo"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo/"
description: "Mojo – Web development toolkit"
---

<p>Mojo – Web development toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>  # HTTP/WebSocket user agent
  use Mojo::UserAgent;
  my $ua = Mojo::UserAgent-&gt;new;
  say $ua-&gt;get('www.mojolicious.org')-&gt;result-&gt;headers-&gt;server;
  # HTML/XML DOM parser with CSS selectors
  use Mojo::DOM;
  my $dom = Mojo::DOM-&gt;new('&lt;div&gt;&lt;b&gt;Hello Mojo!&lt;/b&gt;&lt;/div&gt;');
  say $dom-&gt;at('div &gt; b')-&gt;text;
  # Perl-ish templates
  use Mojo::Template;
  my $mt = Mojo::Template-&gt;new(vars =&gt; 1);
  say $mt-&gt;render('Hello &lt;%= $what %&gt;!', {what =&gt; 'Mojo'});
  # HTTP/WebSocket server
  use Mojo::Server::Daemon;
  my $daemon = Mojo::Server::Daemon-&gt;new(listen =&gt; ['http://*:8080']);
  $daemon-&gt;unsubscribe('request')-&gt;on(request =&gt; sub ($daemon, $tx) {
    $tx-&gt;res-&gt;code(200);
    $tx-&gt;res-&gt;body('Hello Mojo!');
    $tx-&gt;resume;
  });
  $daemon-&gt;run;
  # Event loop
  use Mojo::IOLoop;
  for my $seconds (1 .. 5) {
    Mojo::IOLoop-&gt;timer($seconds =&gt; sub { say $seconds });
  }
  Mojo::IOLoop-&gt;start;</code></pre><h2>DESCRIPTION</h2>
<p>A powerful web development toolkit, with all the basic tools and helpers needed to write simple web applications and higher level web frameworks, such as Mojolicious. Some of the most commonly used tools are Mojo::UserAgent, Mojo::DOM, Mojo::JSON, Mojo::Server::Daemon, Mojo::Server::Prefork, Mojo::IOLoop and Mojo::Template.</p>
<p>See Mojolicious::Guides for more!</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
