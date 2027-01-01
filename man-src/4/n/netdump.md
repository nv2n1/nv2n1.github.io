---
title: "netdump(4)"
name: "netdump"
section: "4"
letter: "n"
url: "/docs/linux/man/4-netdump/"
description: "netdump – protocol for transmitting kernel dumps to a remote server"
---

<p><code>netdump</code> – protocol for transmitting kernel dumps to a remote server</p> <h2>SYNOPSIS</h2>
<p>To compile netdump client support into the kernel, place the following line in your kernel configuration file:</p><p>options NETDUMP</p><h2>DESCRIPTION</h2>
<p>netdump is a UDP-based protocol for transmitting kernel dumps to a remote host. A netdump client is a panicking kernel, and a netdump server is a host running the <code>netdump</code> daemon, available in ports as ports/ftp/netdumpd. <code>netdump</code> clients are configured using the dumpon(8) utility.</p>
<p><code>netdump</code> client messages consist of a fixed-size header followed by a variable-sized payload. The header contains the message type, a sequence number, the offset of the payload data in the kernel dump, and the length of the payload data (not including the header). The message types are <code>HERALD</code>, <code>FINISHED</code>, <code>KDH</code>, <code>VMCORE</code>, and <code>EKCD_KEY</code>. <code>netdump</code> server messages have a fixed size and contain only the sequence number of the client message. These messages indicate that the server has successfully processed the client message with the corresponding sequence number. All client messages are acknowledged this way. Server messages are always sent to port 20024 of the client.</p>
<p>To initiate a <code>netdump</code>, the client sends a <code>HERALD</code> message to the server at port 20023. The client may include a relative path in its payload, in which case the <code>netdump</code> server should attempt to save the dump at that path relative to its configured dump directory. The server will acknowledge the <code>HERALD</code> using a random source port, and the client must send all subsequent messages to that port.</p>
<p>The <code>KDH</code>, <code>VMCORE</code>, and <code>EKCD_KEY</code> message payloads contain the kernel dump header, dump contents, and dump encryption key respectively. The offset in the message header should be treated as a seek offset in the corresponding file. There are no ordering requirements for these messages.</p>
<p>A <code>netdump</code> is completed by sending the <code>FINISHED</code> message to the server.</p>
<p>The following network drivers support netdump: alc(4), bge(4), bnxt(4), bxe(4), cxgb(4), em(4), igb(4), ix(4), ixl(4), mlx4en(4), mlx5en(4), re(4), vtnet(4).</p> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) variables:</p>
<dl> 
<dt><var>net.netdump.debug</var></dt> 
<dd>Control debug message verbosity. Debug messages are disabled by default, but are useful when troubleshooting or when developing driver support.</dd> 
<dt><var>net.netdump.path</var></dt> 
<dd>Specify a path relative to the server's dump directory in which to store the dump. For example, if the <code>netdump</code> server is configured to store dumps in /var/crash, a path of “foo” will cause the server to attempt to store dumps from the client in /var/crash/foo. The server will not automatically create the relative directory.</dd> 
<dt><var>net.netdump.polls</var></dt> 
<dd>The client will poll the configured network interface while waiting for acknowledgements. This parameter controls the maximum number of poll attempts before giving up, which typically results in a re-transmit. Each poll attempt takes 0.5ms.</dd> 
<dt><var>net.netdump.retries</var></dt> 
<dd>The number of times the client will re-transmit a packet before aborting a dump due to a lack of acknowledgement. The default may be too small in environments with lots of packet loss.</dd> 
<dt><var>net.netdump.arp_retries</var></dt> 
<dd>The number of times the client will attempt to learn the MAC address of the configured gateway or server before giving up and aborting the dump.</dd>
</dl> <h2>SEE ALSO</h2>
<p>decryptcore(8), dumpon(8), savecore(8)</p> <h2>HISTORY</h2>
<p><code>netdump</code> client support first appeared in FreeBSD 12.0.</p> <h2>BUGS</h2>
<p>Only IPv4 is supported.</p>
<p><code>netdump</code> may only be used after the kernel has panicked.</p>
