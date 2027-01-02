---
title: "Net::Libdnet::Eth(3)"
name: "net-libdnet-eth"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-libdnet-eth/"
description: "Net::Libdnet::Eth – high level API to access libdnet eth_* functions"
---

<p>Net::Libdnet::Eth – high level API to access libdnet eth_* functions</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Libdnet::Eth;
   my $h = Net::Libdnet::Eth-&gt;new(device =&gt; 'eth0');</code></pre><h2>DESCRIPTION</h2>
<p>This modules is a higher level abstraction for libdnet eth_* functions.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b> (device =&gt; scalar)</dt> 
<dd>Returns an object to eth layer on success, undef otherwise. You MUST give a network interface to use for sending.</dd> 
<dt><b>get</b> ()</dt> 
<dd>Returns the hardware address associated with used network interface. Returns undef on error.</dd> 
<dt><b>set</b> (scalar)</dt> 
<dd>Sets the hardware address specified by scalar of used network interface. Returns undef on error.</dd> 
<dt><b>send</b> (scalar)</dt> 
<dd>Sends the raw data specified by scalar to the network interface. Returns the number of bytes sent on success, undef on error.</dd>
</dl> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>You may distribute this module under the terms of the BSD license. See LICENSE file in the source distribution archive.</p>
<p>Copyright (c) 2008-2024, Patrice &lt;GomoR&gt; Auffret</p>
