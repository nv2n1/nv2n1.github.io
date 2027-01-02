---
title: "Munin::Master::Node(3)"
name: "munin-master-node"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-master-node/"
description: "Munin::Master::Node – Provides easy access to the munin node"
---

<p>Munin::Master::Node – Provides easy access to the munin node</p> <h2>SYNOPSIS</h2>
<pre><code> use Munin::Master::Node;
 my $node = Munin::Master::Node-&gt;new('localhost', '4949', 'foo');
 $node-&gt;do_in_session(sub{
     ... # Call misc. methods on $node
 });</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>FIX</dd> 
<dt><b>do_in_session</b></dt> 
<dd>FIX</dd> 
<dt><b>negotiate_capabilities</b></dt> 
<dd>FIX</dd> 
<dt><b>list_services</b></dt> 
<dd>FIX</dd> 
<dt><b>fetch_service_config</b></dt> 
<dd>FIX</dd> 
<dt><b>fetch_service_data</b></dt> 
<dd>FIX</dd>
</dl>
