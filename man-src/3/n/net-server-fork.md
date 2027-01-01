---
title: "Net::Server::Fork(3)"
name: "net-server-fork"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-fork/"
description: "Net::Server::Fork – Net::Server personality"
---

<p>Net::Server::Fork – Net::Server personality</p> <h2>SYNOPSIS</h2>
<pre><code>    use base qw(Net::Server::Fork);
    sub process_request {
        #...code...
    }
    __PACKAGE__-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>Please read the pod on Net::Server first. This module is a personality, or extension, or sub class, of the Net::Server module.</p>
<p>This personality binds to one or more ports and then waits for a client connection. When a connection is received, the server forks a child. The child handles the request and then closes.</p>
<p>With the exception of parent/child signaling, this module will work (with basic functionality) on Win32 systems.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>check_for_dead</dt> 
<dd>Number of seconds to wait before looking for dead children. This only takes place if the maximum number of child processes (max_servers) has been reached. Default is 60 seconds.</dd> 
<dt>max_servers</dt> 
<dd>The maximum number of children to fork. The server will not accept connections until there are free children. Default is 256 children.</dd> 
<dt>max_dequeue</dt> 
<dd>The maximum number of dequeue processes to start. If a value of zero or undef is given, no dequeue processes will be started. The number of running dequeue processes will be checked by the check_for_dead variable.</dd> 
<dt>check_for_dequeue</dt> 
<dd>Seconds to wait before forking off a dequeue process. It is intended to use the dequeue process to take care of items such as mail queues. If a value of undef is given, no dequeue processes will be started.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>See Net::Server.</p> <h2>PROCESS FLOW</h2>
<p>Process flow follows Net::Server until the post_accept phase. At this point a child is forked. The parent is immediately able to wait for another request. The child handles the request and then exits.</p> <h2>HOOKS</h2>
<p>The Fork server has the following hooks in addition to the hooks provided by the Net::Server base class. See Net::Server</p>
<dl> 
<dt>&quot;$self-&gt;pre_accept_hook()&quot;</dt> 
<dd>This hook occurs just before the accept is called.</dd> 
<dt>&quot;$self-&gt;post_accept_hook()&quot;</dt> 
<dd>This hook occurs in the child after the accept and fork.</dd> 
<dt>&quot;$self-&gt;run_dequeue()&quot;</dt> 
<dd>This hook only gets called in conjunction with the check_for_dequeue setting.</dd>
</dl> <h2>HOT DEPLOY</h2>
<p>Since version 2.000, the Fork server has accepted the TTIN and TTOU signals. When a TTIN is received, the max_servers is increased by 1. If a TTOU signal is received the max_servers is decreased by 1. This allows for adjusting the number of handling processes without having to restart the server.</p> <h2>AUTHOR</h2>
<p>Paul Seamons &lt;paul@seamons.com&gt;</p>
<p>Rob Brown &lt;bbb@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Please see also Net::Server::INET, Net::Server::PreFork, Net::Server::MultiType, Net::Server::SIG Net::Server::Single</p>
