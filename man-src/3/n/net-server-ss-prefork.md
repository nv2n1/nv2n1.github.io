---
title: "Net::Server::SS::PreFork(3)"
name: "net-server-ss-prefork"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-ss-prefork/"
description: "Net::Server::SS::PreFork – a hot-deployable variant of Net::Server::PreFork"
---

<p>Net::Server::SS::PreFork – a hot-deployable variant of Net::Server::PreFork</p> <h2>SYNOPSIS</h2>
<pre><code>  # from command line
  % start_server --port=80 my_server.pl
  # in my_server.pl
  use base qw(Net::Server::SS::PreFork);
  sub process_request {
      #...code...
  }
  __PACKAGE__-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>Net::Server::SS::PreFork is Net::Server personality, extending Net::Server::PreFork, that can be run by the start_server script of Server::Starter.</p> <h2>AUTHOR</h2>
<p>Kazuho Oku &lt;kazuhooku@gmail.com&gt; Copyright (C) 2009 Cybozu Labs, Inc.</p> <h2>SEE ALSO</h2>
<p>Net::Server Server::Starter</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
