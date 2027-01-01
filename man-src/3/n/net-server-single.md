---
title: "Net::Server::Single(3)"
name: "net-server-single"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-single/"
description: "Net::Server::Single – Net::Server personality"
---

<p>Net::Server::Single – Net::Server personality</p> <h2>SYNOPSIS</h2>
<pre><code>    use base qw(Net::Server::Single);
    sub process_request {
        #...code...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module offers no functionality beyond the Net::Server base class. This modules only purpose is to provide parallelism for the MultiType personality.</p>
<p>See Net::Server</p>
