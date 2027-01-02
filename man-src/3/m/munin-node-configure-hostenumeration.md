---
title: "Munin::Node::Configure::HostEnumeration(3)"
name: "munin-node-configure-hostenumeration"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-node-configure-hostenumeration/"
description: "Munin::Node::Configure::HostEnumeration – Takes a list of hosts, and returns the corresponding IPs in dotted-quad form."
---

<p>Munin::Node::Configure::HostEnumeration – Takes a list of hosts, and returns the corresponding IPs in dotted-quad form.</p> <h2>SYNOPSIS</h2>
<pre><code>  @hosts = ('switch1', 'host1/24', '10.0.0.60/30');
  foreach my $host (expand_hosts(@hosts)) {
      # ...
  }</code></pre><h2>SUBROUTINES</h2>
<dl> 
<dt><b>expand_hosts</b></dt> 
<dd> <pre>  @expanded = expand_hosts(@list);
    </pre> <p>Takes a list of hosts, and returns the corresponding IPs in dotted-quad form.</p> <p>Items can be specified as a hostname or dotted-quad IP, either with or without a netmask.</p> <p>Currently only IPv4 addresses are supported.</p> </dd>
</dl>
