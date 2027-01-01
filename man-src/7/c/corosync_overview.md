---
title: "corosync_overview(7)"
name: "corosync_overview"
section: "7"
letter: "c"
url: "/docs/linux/man/7-corosync_overview/"
description: "corosync_overview – Corosync overview"
---

<p>corosync_overview – Corosync overview</p> <h2>OVERVIEW</h2>
<p>The corosync project's purpose is to implement and support a production quality Revised BSD licensed implementation of a high performance low overhead high availability development toolkit.</p>
<p>Faults occur for various reasons:</p>
<p>* Application Faults</p>
<p>* Middleware Faults</p>
<p>* Operating System Faults</p>
<p>* Hardware Faults</p>
<p>The major focus of high availability in the past has been to mask hardware faults. Faults in other components of the system have gone unsolved until Corosync. Corosync is designed for applications to replicate their state to multiple processors, with the actual limit determined by factors such as CPU performance, network latency, and network bandwidth. The processors all contain a replica of the application state.</p>
<p>The corosync project provides a group message API called CPG. The project developers recommend CPG be used for most applications. The CPG service implements a closed group messaging model presenting extended virtual synchrony guarantees.</p>
<p>To manage conditions where the process executing the CPG application exchange fails, we provide the Simple Availability Manager (sam) to provide simple application restart.</p>
 <h2>QUICKSTART</h2>
<p>The corosync executive must be configured. In the directory conf in the source distribution are several files that must be copied to the /etc/corosync directory. If corosync is packaged by a distro, this may be complete.</p>
<p>The directory contains the file corosync.conf. Please read the <a href="/docs/linux/man/5-corosync-conf/">corosync.conf</a>(5) man page for details on the configuration options. The corosync project will work out of the box with the default configuration options, although the administrator may desire different options.</p>
<p>The corosync executive uses cryptographic techniques to ensure authenticity and privacy of the messages. In order for corosync to be secure and operate, a private key must be generated and shared to all processors.</p>
<p>First generate the key on one of the nodes:</p>

<pre>unix# corosync-keygen
Corosync Cluster Engine Authentication key generator.
Gathering 2048 bits for key from /dev/urandom.
Writing corosync key to /etc/corosync/authkey.</pre>
<p>After this operation, a private key will be in the file /etc/corosync/authkey. This private key must be copied to every processor in the cluster. If the private key isn't the same for every node, those nodes with nonmatching private keys will not be able to join the same configuration.</p>
<p>Copy the key to some security transportable storage or use ssh to transmit the key from node to node. Then install the key with the command:</p>
<p>unix#: install -D --group=0 --owner=0 --mode=0400 /path_to_authkey/authkey /etc/corosync/authkey</p>
<p>If a message &quot;Invalid digest&quot; appears from the corosync executive, the keys are not consistent between processors.</p>
<p>Finally run the corosync executive. If corosync is packaged from a distro, it may be set to start on system start. It may also be turned off by default in which case the init script for corosync must be enabled.</p>
 <h2>USING LIBRARIES</h2>
<p>The corosync libraries have header files which must be included in the developer's application. Once the header file is included, the developer can reference the corosync interfaces.</p>
<p>The corosync project recommends that distros place include files in /usr/include/corosync.</p>
 <h2>IPv6</h2>
<p>The corosync project supports both IPv4 and IPv6 network addresses. When using knet as the transport each link should have the same IP family, but different links can have different families (eg link 0 could be all IPv4, and link 1 all IPv6). When using UDP/UDPU the single link should use the same family on all nodes.</p>
<p>To configure a host for IPv6, use the ifconfig program to add interfaces: box20: ifconfig eth0 add fec0::1:a800:4ff:fe00:20/64 box30: ifconfig eth0 add fec0::1:a800:4ff:fe00:30/64</p>
<p>If the /64 is not specified, a route for the IPv6 network will not be configured which will cause significant problems. Make sure a route is available for IPv6 traffic.</p>
 <h2>ARCHITECTURE</h2>
<p>The corosync libraries are a thin IPC interface to the corosync executive. The corosync executive implements the functionality of the corosync APIs for distributed computing.</p>
<p>The corosync executive uses the Totem extended virtual synchrony protocol. The advantage to the end user is excellent performance characteristics and a proven protocol with excellent reliability. This protocol connects the processors in a configuration together so they may communicate.</p>
 <h2>SECURITY</h2>
<p>The corosync executive optionally encrypts and signs all messages sent over the network. For more details see <b>crypto_model,</b> <b>crypto_hash</b> and <b>crypto_cipher</b> options in the <b><a href="/docs/linux/man/5-corosync-conf/">corosync.conf</a></b>(5).</p>
<p>If membership messages can be captured by intruders, it is possible to execute a denial of service attack on the cluster. In this scenario, the cluster is likely already compromised and a DoS attack is the least of the administration's worries.</p>
<p>The security in corosync does not offer perfect forward secrecy because the keys are reused. It may be possible for an intruder to determine the shared key by capturing packets in an automated fashion. No such automated attack has been published as of yet. In this scenario, the cluster is likely already compromised to allow the long-term capture of transmitted data.</p>
<p>For security reasons, the corosync executive binary should NEVER be setuid or setgid in the filesystem.</p>
 <h2>BUGS</h2>
<p>None that are known.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-corosync-conf/">corosync.conf</a></b>(5), <b><a href="/docs/linux/man/8-corosync-keygen/">corosync-keygen</a></b>(8), <b>corosync_quorumtool</b>(8), <b>corosync_cfgtool</b>(8), <b>corosync_cpgtool</b>(8), <b>corosync_cmaptool</b>(8), <b><a href="/docs/linux/man/3-cpg_overview/">cpg_overview</a></b>(3), <b>sam_overview</b>(3)</p>
