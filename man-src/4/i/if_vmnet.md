---
title: "if_vmnet(4)"
name: "if_vmnet"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_vmnet/"
description: "tap, vmnet – Ethernet tunnel software network interface"
---

<p><code>tap</code>, <code>vmnet</code> – Ethernet tunnel software network interface</p> <h2>SYNOPSIS</h2>
<pre><code>device tuntap</code></pre><h2>DESCRIPTION</h2>
<p>The <code>tap</code> interface is a software loopback mechanism that can be loosely described as the network interface analog of the pty(4), that is, <code>tap</code> does for network interfaces what the pty(4) driver does for terminals.</p>
<p>The <code>tap</code> driver, like the pty(4) driver, provides two interfaces: an interface like the usual facility it is simulating (an Ethernet network interface in the case of <code>tap</code>, or a terminal for pty(4)), and a character-special device “control” interface. A client program transfers Ethernet frames to or from the <code>tap</code> “control” interface. The tun(4) interface provides similar functionality at the network layer: a client will transfer IP (by default) packets to or from a tun(4) “control” interface.</p>
<p>The network interfaces are named “<code>tap0</code>”, “<code>tap1</code>”, etc., one for each control device that has been opened. These Ethernet network interfaces persist until if_tuntap.ko module is unloaded, or until removed with &quot;ifconfig destroy&quot; (see below).</p>
<p><code>tap</code> devices are created using interface cloning. This is done using the “ifconfig tap<b>N</b> create” command. This is the preferred method of creating <code>tap</code> devices. The same method allows removal of interfaces. For this, use the “ifconfig tap<b>N</b> destroy” command.</p>
<p>If the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable <var>net.link.tap.devfs_cloning</var> is non-zero, the <code>tap</code> interface permits opens on the special control device /dev/tap. When this device is opened, <code>tap</code> will return a handle for the lowest unused <code>tap</code> device (use devname(3) to determine which).</p>

<p>Disabling the legacy devfs cloning functionality may break existing applications which use <code>tap</code>, such as VMware and <a href="/docs/linux/man/1-ssh/">ssh</a>(1). It therefore defaults to being enabled until further notice.</p>
<p>Control devices (once successfully opened) persist until if_tuntap.ko is unloaded or the interface is destroyed.</p>
<p>Each interface supports the usual Ethernet network interface <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2)s and thus can be used with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) like any other Ethernet interface. When the system chooses to transmit an Ethernet frame on the network interface, the frame can be read from the control device (it appears as “input” there); writing an Ethernet frame to the control device generates an input frame on the network interface, as if the (non-existent) hardware had just received it.</p>
<p>The Ethernet tunnel device, normally /dev/tap<b>N</b>, is exclusive-open (it cannot be opened if it is already open) and is restricted to the super-user, unless the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable <var>net.link.tap.user_open</var> is non-zero. If the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable <var>net.link.tap.up_on_open</var> is non-zero, the tunnel device will be marked “up” when the control device is opened. A <code>read</code>() call will return an error (<code>EHOSTDOWN</code>) if the interface is not “ready”. Once the interface is ready, <code>read</code>() will return an Ethernet frame if one is available; if not, it will either block until one is or return <code>EWOULDBLOCK</code>, depending on whether non-blocking I/O has been enabled. If the frame is longer than is allowed for in the buffer passed to <code>read</code>(), the extra data will be silently dropped.</p>
<p>A <a href="/docs/linux/man/2-write/">write</a>(2) call passes an Ethernet frame in to be “received” on the pseudo-interface. Each <code>write</code>() call supplies exactly one frame; the frame length is taken from the amount of data provided to <code>write</code>(). Writes will not block; if the frame cannot be accepted for a transient reason (e.g., no buffer space available), it is silently dropped; if the reason is not transient (e.g., frame too large), an error is returned. The following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls are supported (defined in <code>&lt;net/if_tap.h&gt;</code>):</p>
<dl> 
<dt><code>TAPSIFINFO</code></dt> 
<dd>Set network interface information (line speed and MTU). The type must be the same as returned by <code>TAPGIFINFO</code> or set to <code>IFT_ETHER</code> else the <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) call will fail. The argument should be a pointer to a <var>struct tapinfo</var>.</dd> 
<dt><code>TAPGIFINFO</code></dt> 
<dd>Retrieve network interface information (line speed, MTU and type). The argument should be a pointer to a <var>struct tapinfo</var>.</dd> 
<dt><code>TAPSDEBUG</code></dt> 
<dd>The argument should be a pointer to an <var>int</var>; this sets the internal debugging variable to that value. What, if anything, this variable controls is not documented here; see the source code.</dd> 
<dt><code>TAPGDEBUG</code></dt> 
<dd>The argument should be a pointer to an <var>int</var>; this stores the internal debugging variable's value into it.</dd> 
<dt><code>TAPGIFNAME</code></dt> 
<dd>Retrieve network interface name. The argument should be a pointer to a <var>struct ifreq</var>. The interface name will be returned in the <var>ifr_name</var> field.</dd> 
<dt><code>FIONBIO</code></dt> 
<dd>Turn non-blocking I/O for reads off or on, according as the argument <var>int</var>'s value is or is not zero (Writes are always nonblocking).</dd> 
<dt><code>FIOASYNC</code></dt> 
<dd>Turn asynchronous I/O for reads (i.e., generation of <code>SIGIO</code> when data is available to be read) off or on, according as the argument <var>int</var>'s value is or is not zero.</dd> 
<dt><code>FIONREAD</code></dt> 
<dd>If any frames are queued to be read, store the size of the first one into the argument <var>int</var>; otherwise, store zero.</dd> 
<dt><code>TIOCSPGRP</code></dt> 
<dd>Set the process group to receive <code>SIGIO</code> signals, when asynchronous I/O is enabled, to the argument <var>int</var> value.</dd> 
<dt><code>TIOCGPGRP</code></dt> 
<dd>Retrieve the process group value for <code>SIGIO</code> signals into the argument <var>int</var> value.</dd> 
<dt><code>SIOCGIFADDR</code></dt> 
<dd>Retrieve the Media Access Control (<code>MAC</code>) address of the “remote” side. This command is used by the VMware port and expected to be executed on descriptor, associated with control device (usually /dev/vmnet<b>N</b> or /dev/tap<b>N</b>). The <var>buffer</var>, which is passed as the argument, is expected to have enough space to store the <code>MAC</code> address. At the open time both “local” and “remote” <code>MAC</code> addresses are the same, so this command could be used to retrieve the “local” <code>MAC</code> address.</dd> 
<dt><code>SIOCSIFADDR</code></dt> 
<dd>Set the Media Access Control (<code>MAC</code>) address of the “remote” side. This command is used by VMware port and expected to be executed on a descriptor, associated with control device (usually /dev/vmnet<b>N</b>).</dd>
</dl>
<p>The control device also supports <a href="/docs/linux/man/2-select/">select</a>(2) for read; selecting for write is pointless, and always succeeds, since writes are always non-blocking.</p>
<p>On the last close of the data device, the interface is brought down (as if with “ifconfig tap<b>N</b> down”) and has all of its configured addresses deleted unless the device is a <i>VMnet</i> device, or has <code>IFF_LINK0</code> flag set. All queued frames are thrown away. If the interface is up when the data device is not open, output frames are thrown away rather than letting them pile up.</p>
<p>The <code>tap</code> device can also be used with the VMware port as a replacement for the old <i>VMnet</i> device driver. <i>VMnet</i> devices do not <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) themselves down when the control device is closed. Everything else is the same.</p>
<p>In addition to the above mentioned <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls, there is an additional one for the VMware port.</p>
<dl> 
<dt><code>VMIO_SIOCSIFFLAGS</code></dt> 
<dd>VMware <code>SIOCSIFFLAGS</code>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>inet(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), tun(4)</p>
