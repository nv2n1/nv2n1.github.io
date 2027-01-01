---
title: "Net::Server::INET(3)"
name: "net-server-inet"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-inet/"
description: "Net::Server::INET – Net::Server personality"
---

<p>Net::Server::INET – Net::Server personality</p> <h2>SYNOPSIS</h2>
<pre><code>    use base qw(Net::Server::INET);
    sub process_request {
        #...code...
    }
    Net::Server::INET-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>Please read the pod on Net::Server first. This module is a personality, or extension, or sub class, of the Net::Server module.</p>
<p>This personality is intended for use with inetd. It offers no methods beyond the Net::Server base class. This module operates by overriding the pre_bind, bind, accept, and post_accept methods to let all socket processing to be done by inetd.</p> <h2>CONFIGURATION FILE</h2>
<p>See Net::Server.</p> <h2>PROCESS FLOW</h2>
<p>See Net::Server</p> <h2>HOOKS</h2>
<p>There are no additional hooks in Net::Server::INET.</p> <h2>TO DO</h2>
<p>See Net::Server</p> <h2>AUTHOR</h2>
<p>Paul T. Seamons paul@seamons.com</p> <h2>SEE ALSO</h2>
<p>Please see also Net::Server::Fork, Net::Server::INET, Net::Server::PreFork, Net::Server::MultiType, Net::Server::Single</p>
