---
title: "Server::Starter(3)"
name: "server-starter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-server-starter/"
description: "Server::Starter – a superdaemon for hot-deploying server programs"
---

<p>Server::Starter – a superdaemon for hot-deploying server programs</p> <h2>SYNOPSIS</h2>
<pre><code>  # from command line
  % start_server --port=80 my_httpd
  # in my_httpd
  use Server::Starter qw(server_ports);
  my $listen_sock = IO::Socket::INET-&gt;new(
      Proto =&gt; 'tcp',
  );
  $listen_sock-&gt;fdopen((values %{server_ports()})[0], 'w')
      or die "failed to bind to listening socket:$!";
  while (1) {
      if (my $conn = $listen_sock-&gt;accept) {
          ....
      }
  }</code></pre><h2>DESCRIPTION</h2>
<p>It is often a pain to write a server program that supports graceful restarts, with no resource leaks. Server::Starter solves the problem by splitting the task into two. One is start_server, a script provided as a part of the module, which works as a superdaemon that binds to zero or more TCP ports or unix sockets, and repeatedly spawns the server program that actually handles the necessary tasks (for example, responding to incoming connections). The spawned server programs under Server::Starter call <b><a href="/docs/linux/man/2-accept/">accept</a></b>(2) and handle the requests.</p>
<p>To gracefully restart the server program, send SIGHUP to the superdaemon. The superdaemon spawns a new server program, and if (and only if) it starts up successfully, sends SIGTERM to the old server program.</p>
<p>By using Server::Starter it is much easier to write a hot-deployable server. Following are the only requirements a server program to be run under Server::Starter should conform to:</p>
<ul> <li>receive file descriptors to listen to through an environment variable</li> <li>perform a graceful shutdown when receiving SIGTERM</li>
</ul>
<p>A Net::Server personality that can be run under Server::Starter exists under the name Net::Server::SS::PreFork.</p> <h2>METHODS</h2>
<dl> 
<dt>server_ports</dt> 
<dd>Returns zero or more file descriptors on which the server program should call <b><a href="/docs/linux/man/2-accept/">accept</a></b>(2) in a hashref. Each element of the hashref is: (host:port|port|path_of_unix_socket) =&gt; file_descriptor.</dd> 
<dt>start_server</dt> 
<dd>Starts the superdaemon. Used by the &quot;start_server&quot; script.</dd>
</dl> <h2>AUTHOR</h2>
<p>Kazuho Oku</p> <h2>SEE ALSO</h2>
<p>Net::Server::SS::PreFork</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
