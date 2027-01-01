---
title: "if_tun(4)"
name: "if_tun"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_tun/"
description: "tun – tunnel software network interface"
---

<p><code>tun</code> – tunnel software network interface</p> <h2>SYNOPSIS</h2>
<pre><code>device tuntap</code></pre><h2>DESCRIPTION</h2>
<p>The <code>tun</code> interface is a software loopback mechanism that can be loosely described as the network interface analog of the pty(4), that is, <code>tun</code> does for network interfaces what the pty(4) driver does for terminals.</p>
<p>The <code>tun</code> driver, like the pty(4) driver, provides two interfaces: an interface like the usual facility it is simulating (a network interface in the case of <code>tun</code>, or a terminal for pty(4)), and a character-special device “control” interface. A client program transfers IP (by default) packets to or from the <code>tun</code> “control” interface. The tap(4) interface provides similar functionality at the Ethernet layer: a client will transfer Ethernet frames to or from a tap(4) “control” interface.</p>
<p>The network interfaces are named “<code>tun0</code>”, “<code>tun1</code>”, etc., one for each control device that has been opened. These network interfaces persist until the if_tuntap.ko module is unloaded, or until removed with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) command.</p>
<p><code>tun</code> devices are created using interface cloning. This is done using the “ifconfig tun<b>N</b> create” command. This is the preferred method of creating <code>tun</code> devices. The same method allows removal of interfaces. For this, use the “ifconfig tun<b>N</b> destroy” command.</p>
<p>If the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable <var>net.link.tun.devfs_cloning</var> is non-zero, the <code>tun</code> interface permits opens on the special control device /dev/tun. When this device is opened, <code>tun</code> will return a handle for the lowest unused <code>tun</code> device (use devname(3) to determine which).</p>

<p>Disabling the legacy devfs cloning functionality may break existing applications which use <code>tun</code>, such as ppp(8) and <a href="/docs/linux/man/1-ssh/">ssh</a>(1). It therefore defaults to being enabled until further notice.</p>
<p>Control devices (once successfully opened) persist until if_tuntap.ko is unloaded in the same way that network interfaces persist (see above).</p>
<p>Each interface supports the usual network-interface <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2)s, such as <code>SIOCAIFADDR</code> and thus can be used with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) like any other interface. At boot time, they are <code>POINTOPOINT</code> interfaces, but this can be changed; see the description of the control device, below. When the system chooses to transmit a packet on the network interface, the packet can be read from the control device (it appears as “input” there); writing a packet to the control device generates an input packet on the network interface, as if the (non-existent) hardware had just received it.</p>
<p>The tunnel device (/dev/tun<var>N</var>) is exclusive-open (it cannot be opened if it is already open). A <a href="/docs/linux/man/2-read/">read</a>(2) call will return an error (<code>EHOSTDOWN</code>) if the interface is not “ready” (which means that the control device is open and the interface's address has been set).</p>
<p>Once the interface is ready, <a href="/docs/linux/man/2-read/">read</a>(2) will return a packet if one is available; if not, it will either block until one is or return <code>EWOULDBLOCK</code>, depending on whether non-blocking I/O has been enabled. If the packet is longer than is allowed for in the buffer passed to <a href="/docs/linux/man/2-read/">read</a>(2), the extra data will be silently dropped.</p>
<p>If the <code>TUNSLMODE</code> ioctl has been set, packets read from the control device will be prepended with the destination address as presented to the network interface output routine, <code>tunoutput</code>(). The destination address is in <var>struct sockaddr</var> format. The actual length of the prepended address is in the member <var>sa_len</var>. If the <code>TUNSIFHEAD</code> ioctl has been set, packets will be prepended with a four byte address family in network byte order. <code>TUNSLMODE</code> and <code>TUNSIFHEAD</code> are mutually exclusive. In any case, the packet data follows immediately.</p>
<p>A <a href="/docs/linux/man/2-write/">write</a>(2) call passes a packet in to be “received” on the pseudo-interface. If the <code>TUNSIFHEAD</code> ioctl has been set, the address family must be prepended, otherwise the packet is assumed to be of type <code>AF_INET</code>. Each <a href="/docs/linux/man/2-write/">write</a>(2) call supplies exactly one packet; the packet length is taken from the amount of data provided to <a href="/docs/linux/man/2-write/">write</a>(2) (minus any supplied address family). Writes will not block; if the packet cannot be accepted for a transient reason (e.g., no buffer space available), it is silently dropped; if the reason is not transient (e.g., packet too large), an error is returned.</p>
<p>The following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls are supported (defined in <code>&lt;net/if_tun.h&gt;</code>):</p>
<dl> 
<dt><code>TUNSDEBUG</code></dt> 
<dd>The argument should be a pointer to an <var>int</var>; this sets the internal debugging variable to that value. What, if anything, this variable controls is not documented here; see the source code.</dd> 
<dt><code>TUNGDEBUG</code></dt> 
<dd>The argument should be a pointer to an <var>int</var>; this stores the internal debugging variable's value into it.</dd> 
<dt><code>TUNSIFINFO</code></dt> 
<dd>The argument should be a pointer to an <var>struct tuninfo</var> and allows setting the MTU and the baudrate of the tunnel device. The type must be the same as returned by <code>TUNGIFINFO</code> or set to <code>IFT_PPP</code> else the <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) call will fail. The <var>struct tuninfo</var> is declared in <code>&lt;net/if_tun.h&gt;</code>. <p>The use of this ioctl is restricted to the super-user.</p> </dd> 
<dt><code>TUNGIFINFO</code></dt> 
<dd>The argument should be a pointer to an <var>struct tuninfo</var>, where the current MTU, type, and baudrate will be stored.</dd> 
<dt><code>TUNSIFMODE</code></dt> 
<dd>The argument should be a pointer to an <var>int</var>; its value must be either <code>IFF_POINTOPOINT</code> or <code>IFF_BROADCAST</code> and should have <code>IFF_MULTICAST</code> OR'd into the value if multicast support is required. The type of the corresponding “<code>tun</code><var>N</var>” interface is set to the supplied type. If the value is outside the above range, an <code>EINVAL</code> error is returned. The interface must be down at the time; if it is up, an <code>EBUSY</code> error is returned.</dd> 
<dt><code>TUNSLMODE</code></dt> 
<dd>The argument should be a pointer to an <var>int</var>; a non-zero value turns off “multi-af” mode and turns on “link-layer” mode, causing packets read from the tunnel device to be prepended with the network destination address (see above).</dd> 
<dt><code>TUNSIFPID</code></dt> 
<dd>Will set the pid owning the tunnel device to the current process's pid.</dd> 
<dt><code>TUNSIFHEAD</code></dt> 
<dd>The argument should be a pointer to an <var>int</var>; a non-zero value turns off “link-layer” mode, and enables “multi-af” mode, where every packet is preceded with a four byte address family.</dd> 
<dt><code>TUNGIFHEAD</code></dt> 
<dd>The argument should be a pointer to an <var>int</var>; the ioctl sets the value to one if the device is in “multi-af” mode, and zero otherwise.</dd> 
<dt><code>FIONBIO</code></dt> 
<dd>Turn non-blocking I/O for reads off or on, according as the argument <var>int</var>'s value is or is not zero. (Writes are always non-blocking.)</dd> 
<dt><code>FIOASYNC</code></dt> 
<dd>Turn asynchronous I/O for reads (i.e., generation of <code>SIGIO</code> when data is available to be read) off or on, according as the argument <var>int</var>'s value is or is not zero.</dd> 
<dt><code>FIONREAD</code></dt> 
<dd>If any packets are queued to be read, store the size of the first one into the argument <var>int</var>; otherwise, store zero.</dd> 
<dt><code>TIOCSPGRP</code></dt> 
<dd>Set the process group to receive <code>SIGIO</code> signals, when asynchronous I/O is enabled, to the argument <var>int</var> value.</dd> 
<dt><code>TIOCGPGRP</code></dt> 
<dd>Retrieve the process group value for <code>SIGIO</code> signals into the argument <var>int</var> value.</dd>
</dl>
<p>The control device also supports <a href="/docs/linux/man/2-select/">select</a>(2) for read; selecting for write is pointless, and always succeeds, since writes are always non-blocking.</p>
<p>On the last close of the data device, by default, the interface is brought down (as if with <code>ifconfig</code> <var>tunN</var> <code>down</code>). All queued packets are thrown away. If the interface is up when the data device is not open output packets are always thrown away rather than letting them pile up.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-select/">select</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), devname(3), inet(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), pty(4), tap(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>AUTHORS</h2>
<p>This manual page was originally obtained from NetBSD.</p>
