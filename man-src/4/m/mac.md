---
title: "mac(4)"
name: "mac"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mac/"
description: "mac – Mandatory Access Control"
---

<p><code>mac</code> – Mandatory Access Control</p> <h2>SYNOPSIS</h2>
<pre><code>options MAC</code></pre><h2>DESCRIPTION</h2> <h3>Introduction</h3>
<p>The Mandatory Access Control, or MAC, framework allows administrators to finely control system security by providing for a loadable security policy architecture. It is important to note that due to its nature, MAC security policies may only restrict access relative to one another and the base system policy; they cannot override traditional UNIX security provisions such as file permissions and superuser checks.</p>
<p>Currently, the following MAC policy modules are shipped with FreeBSD:</p>
<table> <tr> <td><b>Name</b></td> <td><b>Description</b></td> <td><b>Labeling</b></td> <td><b>Load time</b></td> </tr> <tr> <td>mac_biba(4)</td> <td>Biba integrity policy</td> <td>yes</td> <td>boot only</td> </tr> <tr> <td>mac_bsdextended(4)</td> <td>File system firewall</td> <td>no</td> <td>any time</td> </tr> <tr> <td>mac_ifoff(4)</td> <td>Interface silencing</td> <td>no</td> <td>any time</td> </tr> <tr> <td>mac_lomac(4)</td> <td>Low-Watermark MAC policy</td> <td>yes</td> <td>boot only</td> </tr> <tr> <td>mac_mls(4)</td> <td>Confidentiality policy</td> <td>yes</td> <td>boot only</td> </tr> <tr> <td>mac_none(4)</td> <td>Sample no-op policy</td> <td>no</td> <td>any time</td> </tr> <tr> <td>mac_partition(4)</td> <td>Process partition policy</td> <td>yes</td> <td>any time</td> </tr> <tr> <td>mac_portacl(4)</td> <td>Port <a href="/docs/linux/man/2-bind/">bind</a>(2) access control</td> <td>no</td> <td>any time</td> </tr> <tr> <td>mac_seeotheruids(4)</td> <td>See-other-UIDs policy</td> <td>no</td> <td>any time</td> </tr> <tr> <td>mac_test(4)</td> <td>MAC testing policy</td> <td>no</td> <td>any time</td> </tr>
</table> <h3>MAC Labels</h3>
<p>Each system subject (processes, sockets, etc.) and each system object (file system objects, sockets, etc.) can carry with it a MAC label. MAC labels contain data in an arbitrary format taken into consideration in making access control decisions for a given operation. Most MAC labels on system subjects and objects can be modified directly or indirectly by the system administrator. The format for a given policy's label may vary depending on the type of object or subject being labeled. More information on the format for MAC labels can be found in the maclabel(7) man page.</p> <h3>MAC Support for UFS2 File Systems</h3>
<p>By default, file system enforcement of labeled MAC policies relies on a single file system label (see MAC Labels) in order to make access control decisions for all the files in a particular file system. With some policies, this configuration may not allow administrators to take full advantage of features. In order to enable support for labeling files on an individual basis for a particular file system, the “multilabel” flag must be enabled on the file system. To set the “multilabel” flag, drop to single-user mode and unmount the file system, then execute the following command:</p>

<p><code>tunefs -l enable <var>filesystem</var></code></p>
<p>where <var>filesystem</var> is either the mount point (in <a href="/docs/linux/man/5-fstab/">fstab</a>(5)) or the special file (in /dev) corresponding to the file system on which to enable multilabel support.</p> <h3>Policy Enforcement</h3>
<p>Policy enforcement is divided into the following areas of the system:</p>
<dl> 
<dt><b>File System</b></dt> 
<dd>File system mounts, modifying directories, modifying files, etc.</dd> 
<dt><b>KLD</b></dt> 
<dd>Loading, unloading, and retrieving statistics on loaded kernel modules</dd> 
<dt><b>Network</b></dt> 
<dd>Network interfaces, bpf(4), packet delivery and transmission, interface configuration (<a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8))</dd> 
<dt><b>Pipes</b></dt> 
<dd>Creation of and operation on <a href="/docs/linux/man/2-pipe/">pipe</a>(2) objects</dd> 
<dt><b>Processes</b></dt> 
<dd>Debugging (e.g. <a href="/docs/linux/man/2-ktrace/">ktrace</a>(2)), process visibility (<a href="/docs/linux/man/1-ps/">ps</a>(1)), process execution (<a href="/docs/linux/man/2-execve/">execve</a>(2)), signalling (<a href="/docs/linux/man/2-kill/">kill</a>(2))</dd> 
<dt><b>Sockets</b></dt> 
<dd>Creation of and operation on <a href="/docs/linux/man/2-socket/">socket</a>(2) objects</dd> 
<dt><b>System</b></dt> 
<dd>Kernel environment (kenv(1)), system accounting (<a href="/docs/linux/man/2-acct/">acct</a>(2)), <a href="/docs/linux/man/2-reboot/">reboot</a>(2), <a href="/docs/linux/man/2-settimeofday/">settimeofday</a>(2), <a href="/docs/linux/man/2-swapon/">swapon</a>(2), sysctl(3), <a href="/docs/linux/man/8-nfsd/">nfsd</a>(8)-related operations</dd> 
<dt><b>VM</b></dt> 
<dd><a href="/docs/linux/man/2-mmap/">mmap</a>(2)-ed files</dd>
</dl> <h3>Setting MAC Labels</h3>
<p>From the command line, each type of system object has its own means for setting and modifying its MAC policy label.</p>
<table> <tr> <td><b>Subject/Object</b></td> <td><b>Utility</b></td> </tr> <tr> <td>File system object</td> <td>setfmac(8), setfsmac(8)</td> </tr> <tr> <td>Network interface</td> <td><a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</td> </tr> <tr> <td>TTY (by login class)</td> <td>login.conf(5)</td> </tr> <tr> <td>User (by login class)</td> <td>login.conf(5)</td> </tr>
</table>
<p>Additionally, the <a href="/docs/linux/man/1-su/">su</a>(1) and setpmac(8) utilities can be used to run a command with a different process label than the shell's current label.</p> <h3>Programming With MAC</h3>
<p>MAC security enforcement itself is transparent to application programs, with the exception that some programs may need to be aware of additional <a href="/docs/linux/man/2-errno/">errno</a>(2) returns from various system calls.</p>
<p>The interface for retrieving, handling, and setting policy labels is documented in the mac(3) man page.</p> <h2>SEE ALSO</h2>
<p>mac(3), mac_biba(4), mac_bsdextended(4), mac_ifoff(4), mac_lomac(4), mac_mls(4), mac_none(4), mac_partition(4), mac_portacl(4), mac_seeotheruids(4), mac_test(4), login.conf(5), maclabel(7), getfmac(8), getpmac(8), setfmac(8), setpmac(8), mac(9)</p>
<p><cite>Mandatory Access Control, <i>The FreeBSD Handbook</i>, <a href="https://www.FreeBSD.org/doc/en_US.ISO8859-1/books/handbook/mac.html">https://www.FreeBSD.org/doc/en_US.ISO8859-1/books/handbook/mac.html</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>mac</code> implementation first appeared in FreeBSD 5.0 and was developed by the TrustedBSD Project.</p> <h2>AUTHORS</h2>
<p>This software was contributed to the FreeBSD Project by Network Associates Labs, the Security Research Division of Network Associates Inc. under DARPA/SPAWAR contract N66001-01-C-8035 (“CBOSS”), as part of the DARPA CHATS research program.</p> <h2>BUGS</h2>
<p>While the MAC Framework design is intended to support the containment of the root user, not all attack channels are currently protected by entry point checks. As such, MAC Framework policies should not be relied on, in isolation, to protect against a malicious privileged user.</p>
