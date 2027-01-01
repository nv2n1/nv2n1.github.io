---
title: "ng_ether(4)"
name: "ng_ether"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_ether/"
description: "ng_ether – Ethernet netgraph node type"
---

<p><code>ng_ether</code> – Ethernet netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_ether.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ether</code> netgraph node type allows Ethernet interfaces to interact with the netgraph(4) networking subsystem. Once the <code>ng_ether</code> module is loaded into the kernel, a node is automatically created for each Ethernet interface in the system. Each node will attempt to name itself with the same name as the associated interface.</p>
<p>Three hooks are supported: <var>lower</var>, <var>upper</var>, and <var>orphans</var>. The hook name <var>divert</var> may be used as an alias for <var>lower</var>, and is provided for backward compatibility. In reality, the two names represent the same hook.</p>
<p>The <var>lower</var> hook is a connection to the raw Ethernet device. When connected, all incoming packets are forwarded to this hook, instead of being passed to the kernel for upper layer processing. Writing to this hook results in a raw Ethernet frame being transmitted by the device. Normal outgoing packets are not affected by <var>lower</var> being connected.</p>
<p>The <var>upper</var> hook is a connection to the upper protocol layers. When connected, all outgoing packets are forwarded to this hook, instead of being transmitted by the device. Writing to this hook results in a raw Ethernet frame being received by the kernel just as if it had come in over the wire. Normal incoming packets are not affected by <var>upper</var> being connected.</p>
<p>The <var>orphans</var> hook is equivalent to <var>lower</var>, except that only unrecognized packets (that would otherwise be discarded) are written to the hook, while other normal incoming traffic is unaffected. Unrecognized packets written to <var>upper</var> will be forwarded back out to <var>orphans</var> if connected.</p>
<p>In all cases, frames are raw Ethernet frames with the standard 14 byte Ethernet header (but no checksum).</p>
<p>When no hooks are connected, <var>upper</var> and <var>lower</var> are in effect connected together, so that packets flow normally upwards and downwards.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>lower</var></dt> 
<dd>Connection to the lower device link layer.</dd> 
<dt><var>upper</var></dt> 
<dd>Connection to the upper protocol layers.</dd> 
<dt><var>orphans</var></dt> 
<dd>Like <var>lower</var>, but only receives unrecognized packets.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_ETHER_GET_IFNAME</code> (<code>getifname</code>)</dt> 
<dd>Returns the name of the associated interface as a <code>NUL</code>-terminated ASCII string. Normally this is the same as the name of the node.</dd> 
<dt><code>NGM_ETHER_GET_IFINDEX</code> (<code>getifindex</code>)</dt> 
<dd>Returns the global index of the associated interface as a 32 bit integer.</dd> 
<dt><code>NGM_ETHER_GET_ENADDR</code> (<code>getenaddr</code>)</dt> 
<dd>Returns the device's unique six byte Ethernet address.</dd> 
<dt><code>NGM_ETHER_SET_ENADDR</code> (<code>setenaddr</code>)</dt> 
<dd>Sets the device's unique six byte Ethernet address. This control message is equivalent to using the <code>SIOCSIFLLADDR</code> <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) system call.</dd> 
<dt><code>NGM_ETHER_SET_PROMISC</code> (<code>setpromisc</code>)</dt> 
<dd>Enable or disable promiscuous mode. This message includes a single 32 bit integer flag that enables or disables promiscuous mode on the interface. Any non-zero value enables promiscuous mode.</dd> 
<dt><code>NGM_ETHER_GET_PROMISC</code> (<code>getpromisc</code>)</dt> 
<dd>Get the current value of the node's promiscuous flag. The returned value is always either one or zero. Note that this flag reflects the node's own promiscuous setting and does not necessarily reflect the promiscuous state of the actual interface, which can be affected by other means (e.g., bpf(4)).</dd> 
<dt><code>NGM_ETHER_SET_AUTOSRC</code> (<code>setautosrc</code>)</dt> 
<dd>Sets the automatic source address override flag. This message includes a single 32 bit integer flag that causes all outgoing packets to have their source Ethernet address field overwritten with the device's unique Ethernet address. If this flag is set to zero, the source address in outgoing packets is not modified. The default setting for this flag is disabled.</dd> 
<dt><code>NGM_ETHER_GET_AUTOSRC</code> (<code>getautosrc</code>)</dt> 
<dd>Get the current value of the node's source address override flag. The returned value is always either one or zero.</dd> 
<dt><code>NGM_ETHER_ADD_MULTI</code> (<code>addmulti</code>)</dt> 
<dd>Join Ethernet multicast group. This control message is equivalent to using the <code>SIOCADDMULTI</code> <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) system call.</dd> 
<dt><code>NGM_ETHER_DEL_MULTI</code> (<code>delmulti</code>)</dt> 
<dd>Leave Ethernet multicast group. This control message is equivalent to using the <code>SIOCDELMULTI</code> <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) system call.</dd> 
<dt><code>NGM_ETHER_DETACH</code> (<code>detach</code>)</dt> 
<dd>Detach from underlying Ethernet interface and shut down node.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>Upon receipt of the <code>NGM_SHUTDOWN</code> control message, all hooks are disconnected, promiscuous mode is disabled, but the node is not removed. Node can be shut down only using <code>NGM_ETHER_DETACH</code> control message. If the interface itself is detached (e.g., because of PC Card removal), the node disappears as well.</p> <h2>EXAMPLES</h2>
<p>This command dumps all unrecognized packets received by the “<code>fxp0</code>” interface to standard output decoded in hex and ASCII:</p>

<p><code>nghook -a fxp0: orphans</code></p>
<p>This command sends the contents of sample.pkt out the interface “<code>fxp0</code>”:</p>

<p><code>cat sample.pkt | nghook fxp0: orphans</code></p>
<p>These commands insert an ng_tee(4) node between the <var>lower</var> and <var>upper</var> protocol layers, which can be used for tracing packet flow, statistics, etc.:</p> <pre>ngctl mkpeer fxp0: tee lower right
ngctl connect fxp0: lower upper left</pre> <h2>SEE ALSO</h2>
<p>arp(4), netgraph(4), netintro(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), ngctl(8), nghook(8)</p> <h2>AUTHORS</h2>
<p>Julian Elischer &lt;<a href="mailto:julian@FreeBSD.org">julian@FreeBSD.org</a>&gt; <br/> Archie Cobbs &lt;<a href="mailto:archie@FreeBSD.org">archie@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>The automatic KLD module loading mechanism that works for most other Netgraph node types does not work for the <code>ether</code> node type, because <code>ether</code> nodes are not created on demand; instead, they are created when Ethernet interfaces are attached or when the KLD is first loaded. Therefore, if the KLD is not statically compiled into the kernel, it is necessary to load the KLD manually in order to bring the <code>ether</code> nodes into existence.</p>
