---
title: "Gearman::Server(3)"
name: "gearman-server"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman-server/"
description: "Gearman::Server – function call \"router\" and load balancer"
---

<p>Gearman::Server – function call &quot;router&quot; and load balancer</p> <h2>DESCRIPTION</h2>
<p>You run a Gearman server (or more likely, many of them for both high-availability and load balancing), then have workers (using Gearman::Worker from the Gearman module, or libraries for other languages) register their ability to do certain functions to all of them, and then clients (using Gearman::Client, Gearman::Client::Async, etc) request work to be done from one of the Gearman servers.</p>
<p>The servers connect them, routing function call requests to the appropriate workers, multiplexing responses to duplicate requests as requested, etc.</p>
<p>More than likely, you want to use the provided &quot;gearmand-perl&quot; in bin wrapper script, and not use Gearman::Server directly.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  $server_object = Gearman::Server-&gt;new( %options )
</pre>
<p>Creates and returns a new Gearman::Server object, which attaches itself to the Danga::Socket event loop. The server will begin operating when the Danga::Socket runloop is started. This means you need to start up the runloop before anything will happen.</p>
<p>Options:</p>
<dl> 
<dt>port</dt> 
<dd>Specify a port which you would like the Gearman::Server to listen on for TCP connections (not necessary, but useful)</dd>
</dl> <h3>create_listening_sock</h3>
<pre>  $server_object-&gt;create_listening_sock( $portnum, \%options )
</pre>
<p>Add a TCP port listener for incoming Gearman worker and client connections. Options:</p>
<dl> 
<dt>accept_per_loop</dt> 
 
<dt>local_addr</dt> 
<dd>Bind socket to only this address.</dd>
</dl> <h3>start_worker</h3>
<pre>  $pid = $server_object-&gt;start_worker( $prog )
  ($pid, $client) = $server_object-&gt;start_worker( $prog )
</pre>
<p>Fork and start a worker process named by $prog and returns the pid (or pid and client object).</p> <h2>SEE ALSO</h2>
<p>&quot;gearmand-perl&quot; in bin</p>
