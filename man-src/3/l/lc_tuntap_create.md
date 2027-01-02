---
title: "lc_tuntap_create(3)"
name: "lc_tuntap_create"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_tuntap_create/"
description: "lc_tuntap_create – create TUN/TAP devices"
---

<p>lc_tuntap_create – create TUN/TAP devices</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/if.h&gt;
int lc_tuntap_create(char *ifname, int flags);</code></pre><p>Compile and link with -llibrecast.</p><p>The flags argument may contain the following flags. One of IFF_TUN or IFF_TAP is required.</p><dl> 
<dt><b>IFF_TUN</b></dt> 
<dd>create TUN device (no Ethernet headers)</dd> 
<dt><b>IFF_TAP</b></dt> 
<dd>create TAP device</dd> 
<dt><b>IFF_NO_PI</b></dt> 
<dd>Do not provide packet information.</dd> 
<dt><b>IFF_MULTI_QUEUE</b></dt> 
<dd>Create a queue of multiqueue device.</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>lc_tuntap_create</b>() creates a new TUN/TAP device</p> <h2>RETURN VALUE</h2>
<p><b>lc_socket_new</b>() On success, a file descriptor for the new socket is returned. On error, -1 is returned, and errno is set appropriately.</p>
