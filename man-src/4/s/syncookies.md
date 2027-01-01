---
title: "syncookies(4)"
name: "syncookies"
section: "4"
letter: "s"
url: "/docs/linux/man/4-syncookies/"
description: "syncache, syncookies – sysctl(8) MIBs for controlling TCP SYN caching"
---

<p><code>syncache</code>, <code>syncookies</code> – <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) MIBs for controlling TCP SYN caching</p> <h2>SYNOPSIS</h2>
<ul> <li> <table> <tr> <td><code>sysctl <code>net.inet.tcp.syncookies</code></code></td> <td></td> </tr> </table> </li> <li> <table> <tr> <td><code>sysctl <code>net.inet.tcp.syncookies_only</code></code></td> <td></td> </tr> </table> </li>
</ul><ul> <li> <table> <tr> <td><code>sysctl <code>net.inet.tcp.syncache.hashsize</code></code></td> <td></td> </tr> </table> </li> <li> <table> <tr> <td><code>sysctl <code>net.inet.tcp.syncache.bucketlimit</code></code></td> <td></td> </tr> </table> </li> <li> <table> <tr> <td><code>sysctl <code>net.inet.tcp.syncache.cachelimit</code></code></td> <td></td> </tr> </table> </li> <li> <table> <tr> <td><code>sysctl <code>net.inet.tcp.syncache.rexmtlimit</code></code></td> <td></td> </tr> </table> </li> <li> <table> <tr> <td><code>sysctl <code>net.inet.tcp.syncache.count</code></code></td> <td></td> </tr> </table> </li>
</ul><h2>DESCRIPTION</h2>
<p>The <code>syncache</code> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) MIB is used to control the TCP SYN caching in the system, which is intended to handle SYN flood Denial of Service attacks.</p>
<p>When a TCP SYN segment is received on a port corresponding to a listen socket, an entry is made in the <code>syncache</code>, and a SYN,ACK segment is returned to the peer. The <code>syncache</code> entry holds the TCP options from the initial SYN, enough state to perform a SYN,ACK retransmission, and takes up less space than a TCP control block endpoint. An incoming segment which contains an ACK for the SYN,ACK and matches a <code>syncache</code> entry will cause the system to create a TCP control block with the options stored in the <code>syncache</code> entry, which is then released.</p>
<p>The <code>syncache</code> protects the system from SYN flood DoS attacks by minimizing the amount of state kept on the server, and by limiting the overall size of the <code>syncache</code>.</p>
<p><code>Syncookies</code> provides a way to virtually expand the size of the <code>syncache</code> by keeping state regarding the initial SYN in the network. Enabling <code>syncookies</code> sends a cryptographic value in the SYN,ACK reply to the client machine, which is then returned in the client's ACK. If the corresponding entry is not found in the <code>syncache</code>, but the value passes specific security checks, the connection will be accepted. This is only used if the <code>syncache</code> is unable to handle the volume of incoming connections, and a prior entry has been evicted from the cache.</p>
<p><code>Syncookies</code> have a certain number of disadvantages that a paranoid administrator may wish to take note of. Since the TCP options from the initial SYN are not saved, they are not applied to the connection, precluding use of features like window scale, timestamps, or exact MSS sizing. As the returning ACK establishes the connection, it may be possible for an attacker to ACK flood a machine in an attempt to create a connection. While steps have been taken to mitigate this risk, this may provide a way to bypass firewalls which filter incoming segments with the SYN bit set.</p>
<p>To disable the <code>syncache</code> and run only with <code>syncookies</code>, set <var>net.inet.tcp.syncookies_only</var> to 1.</p>
<p>The <code>syncache</code> implements a number of variables in the <var>net.inet.tcp.syncache</var> branch of the sysctl(3) MIB. Several of these may be tuned by setting the corresponding variable in the loader(8).</p>
<dl> 
<dt><var>hashsize</var></dt> 
<dd>Size of the <code>syncache</code> hash table, must be a power of 2. Read-only, tunable via loader(8).</dd> 
<dt><var>bucketlimit</var></dt> 
<dd>Limit on the number of entries permitted in each bucket of the hash table. This should be left at a low value to minimize search time. Read-only, tunable via loader(8).</dd> 
<dt><var>cachelimit</var></dt> 
<dd>Limit on the total number of entries in the <code>syncache</code>. Defaults to (<var>hashsize</var> × <var>bucketlimit</var>), may be set lower to minimize memory consumption. Read-only, tunable via loader(8).</dd> 
<dt><var>rexmtlimit</var></dt> 
<dd>Maximum number of times a SYN,ACK is retransmitted before being discarded. The default of 3 retransmits corresponds to a 45 second timeout, this value may be increased depending on the RTT to client machines. Tunable via sysctl(3).</dd> 
<dt><var>count</var></dt> 
<dd>Number of entries present in the <code>syncache</code> (read-only).</dd>
</dl>
<p>Statistics on the performance of the <code>syncache</code> may be obtained via netstat(1), which provides the following counts:</p>
<dl> 
<dt><code>syncache entries added</code></dt> 
<dd>Entries successfully inserted in the <code>syncache</code>.</dd> 
<dt><code>retransmitted</code></dt> 
<dd>SYN,ACK retransmissions due to a timeout expiring.</dd> 
<dt><code>dupsyn</code></dt> 
<dd>Incoming SYN segment matching an existing entry.</dd> 
<dt><code>dropped</code></dt> 
<dd>SYNs dropped because SYN,ACK could not be sent.</dd> 
<dt><code>completed</code></dt> 
<dd>Successfully completed connections.</dd> 
<dt><code>bucket overflow</code></dt> 
<dd>Entries dropped for exceeding per-bucket size.</dd> 
<dt><code>cache overflow</code></dt> 
<dd>Entries dropped for exceeding overall cache size.</dd> 
<dt><code>reset</code></dt> 
<dd>RST segment received.</dd> 
<dt><code>stale</code></dt> 
<dd>Entries dropped due to maximum retransmissions or listen socket disappearance.</dd> 
<dt><code>aborted</code></dt> 
<dd>New socket allocation failures.</dd> 
<dt><code>badack</code></dt> 
<dd>Entries dropped due to bad ACK reply.</dd> 
<dt><code>unreach</code></dt> 
<dd>Entries dropped due to ICMP unreachable messages.</dd> 
<dt><code>zone failures</code></dt> 
<dd>Failures to allocate new <code>syncache</code> entry.</dd> 
<dt><code>cookies received</code></dt> 
<dd>Connections created from segment containing ACK.</dd>
</dl> <h2>SEE ALSO</h2>
<p>netstat(1), tcp(4), loader(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The existing <code>syncache</code> implementation first appeared in FreeBSD 4.5. The original concept of a <code>syncache</code> originally appeared in BSD/OS, and was later modified by NetBSD, then further extended here.</p> <h2>AUTHORS</h2>
<p>The <code>syncache</code> code and manual page were written by Jonathan Lemon &lt;<a href="mailto:jlemon@FreeBSD.org">jlemon@FreeBSD.org</a>&gt;.</p>
