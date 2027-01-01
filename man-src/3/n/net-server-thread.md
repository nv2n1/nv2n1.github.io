---
title: "Net::Server::Thread(3)"
name: "net-server-thread"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-thread/"
description: "Net::Server::Thread – Net::Server personality"
---

<p>Net::Server::Thread – Net::Server personality</p> <h2>SYNOPSIS</h2>
<pre><code>    use base qw(Net::Server::Thread);
    sub process_request {
        #...code...
    }
    __PACKAGE__-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>Please read the pod on Net::Server first. This module is a personality, or extension, or sub class, of the Net::Server module.</p>
<p>This personality binds to one or more ports and then waits for a client connection. When a connection is received, the server spawns a new thread. The thread handles the request and then closes.</p>
<p>Because this Net::Server flavor spawns and destroys a thread for each request, it really should only be used where the processing of each request may be lengthy or involved. If short and light request are used, perl may not voluntarily give back the used memory. This is highly system dependent.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>check_for_dead</dt> 
<dd>Number of seconds to wait before looking for dead children. This only takes place if the maximum number of child processes (max_servers) has been reached. Default is 60 seconds.</dd> 
<dt>max_servers</dt> 
<dd>The maximum number of children to fork. The server will not accept connections until there are free children. Default is 256 children.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>See Net::Server.</p> <h2>PROCESS FLOW</h2>
<p>Process flow follows Net::Server until the post_accept phase. At this point a child is forked. The parent is immediately able to wait for another request. The child handles the request and then exits.</p> <h2>HOOKS</h2>
<p>The Fork server has the following hooks in addition to the hooks provided by the Net::Server base class. See Net::Server</p>
<dl> 
<dt>&quot;$self-&gt;pre_accept_hook()&quot;</dt> 
<dd>This hook occurs just before the accept is called.</dd> 
<dt>&quot;$self-&gt;pre_thread_hook()&quot;</dt> 
<dd>This hook occurs just after accept but before the fork.</dd> 
<dt>&quot;$self-&gt;post_accept_hook()&quot;</dt> 
<dd>This hook occurs in the child after the accept and fork.</dd>
</dl> <h2>TO DO</h2>
<p>See Net::Server</p> <h2>AUTHOR</h2>
<p>Paul Seamons &lt;paul@seamons.com&gt;</p> <h2>SEE ALSO</h2>
<p>Please see also Net::Server::INET, Net::Server::Fork, Net::Server::PreFork, Net::Server::PreForkSimple, Net::Server::MultiType, Net::Server::SIG Net::Server::Single</p>
