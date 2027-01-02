---
title: "Rex::Resource::firewall(3)"
name: "rex-resource-firewall"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-resource-firewall/"
description: "Rex::Resource::firewall – Firewall functions"
---

<p>Rex::Resource::firewall – Firewall functions</p> <h2>DESCRIPTION</h2>
<p>With this module it is easy to manage different firewall systems.</p> <h2>SYNOPSIS</h2>
<pre><code> # Configure a particular rule
 task "configure_firewall", "server01", sub {
   firewall "some-name",
     ensure      =&gt; "present",
     proto       =&gt; "tcp",
     action      =&gt; "accept",
     source      =&gt; "192.168.178.0/24",
     destination =&gt; "192.168.1.0/24",
     sport       =&gt; 80,
     sapp        =&gt; 'www',    # source application, if provider supports it
     port        =&gt; 80,       # same as dport
     dport       =&gt; 80,
     app         =&gt; 'www',    # same as dapp, destination application, if provider supports it
     dapp        =&gt; 'www',    # destination application, if provider supports it
     tcp_flags   =&gt; ["FIN", "SYN", "RST"],
     chain       =&gt; "INPUT",
     table       =&gt; "nat",
     jump        =&gt; "LOG",
     iniface     =&gt; "eth0",
     outiface    =&gt; "eth1",
     reject_with =&gt; "icmp-host-prohibited",
     log         =&gt; "new|all",  # if provider supports it
     log_level   =&gt; "",         # if provider supports it
     log_prefix  =&gt; "FW:",      # if provider supports it
     state       =&gt; "NEW",
     ip_version  =&gt; -4;         # for iptables provider. valid options -4 and -6
 };
 # Add overall logging (if provider supports)
 firewall "some-name",
   provider =&gt; 'ufw',
   logging  =&gt; "medium";</code></pre><h2>EXPORTED RESOURCES</h2>
<dl> 
<dt>firewall($name, %params)</dt> 

</dl>
