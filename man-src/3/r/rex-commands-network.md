---
title: "Rex::Commands::Network(3)"
name: "rex-commands-network"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-network/"
description: "Rex::Commands::Network – Network Module"
---

<p>Rex::Commands::Network – Network Module</p> <h2>DESCRIPTION</h2>
<p>With this module you can get information of the routing table, current network connections, open ports, ...</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::Network;
 my @routes = route;
 print Dumper(\@routes);
 my $default_gw = default_gateway;
 default_gateway "192.168.2.1";
 my @netstat = netstat;
 my @tcp_connections = grep { $_-&gt;{"proto"} eq "tcp" } netstat;</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>route</h3>
<p>Get routing information</p> <h3>default_gateway([$default_gw])</h3>
<p>Get or set the default gateway.</p> <h3>netstat</h3>
<p>Get network connection information</p>
