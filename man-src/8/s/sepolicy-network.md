---
title: "sepolicy-network(8)"
name: "sepolicy-network"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sepolicy-network/"
description: "sepolicy-network – Examine the SELinux Policy and generate a network report"
---

<p>sepolicy-network – Examine the SELinux Policy and generate a network report</p>
 <h2>SYNOPSIS</h2>
<pre><code>sepolicy network [-h] (-l | -a application [application ...] | -p PORT [PORT ...] | -t TYPE [TYPE ...] | -d DOMAIN [DOMAIN ...])</code></pre><h2>DESCRIPTION</h2>
<p>Use <b>sepolicy network</b> to examine SELinux Policy and generate network reports.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-a, --application</i></dt> 
<dd>Generate a report listing the ports to which the specified init application is allowed to connect and or bind</dd> 
<dt><i>-d, --domain</i></dt> 
<dd>Generate a report listing the ports to which the specified domain is allowed to connect and or bind</dd> 
<dt><i>-l, --list</i></dt> 
<dd>List all Network Port Types defined in SELinux Policy</dd> 
<dt><i>-h, --help</i></dt> 
<dd>Display help message</dd> 
<dt><i>-t, --type</i></dt> 
<dd>Generate a report listing the port numbers associate with the specified SELinux port type</dd> 
<dt><i>-p, --port</i></dt> 
<dd>Generate a report listing the SELinux port types associate with the specified port number  </dd>
</dl> <h2>EXAMPLES</h2>
<p><b>sepolicy network -p 22</b> <br/> 22: tcp ssh_port_t 22 <br/> 22: udp reserved_port_t 1-511 <br/> 22: tcp reserved_port_t 1-511</p>
<p><b>sepolicy network -a /usr/sbin/sshd</b> <br/> sshd_t: tcp name_connect <br/> 111 (portmap_port_t) <br/> 53 (dns_port_t) <br/> 88, 750, 4444 (kerberos_port_t) <br/> 9080 (ocsp_port_t) <br/> 9180, 9701, 9443-9447 (pki_ca_port_t) <br/> 32768-61000 (ephemeral_port_t) <br/> all ports &lt; 1024 (reserved_port_type) <br/> all ports with out defined types (port_t) <br/> sshd_t: tcp name_bind <br/> 22 (ssh_port_t) <br/> 5900-5983, 5985-5999 (vnc_port_t) <br/> 6000-6020 (xserver_port_t) <br/> 32768-61000 (ephemeral_port_t) <br/> all ports &gt; 500 and &lt; 1024 (rpc_port_type) <br/> all ports with out defined types (port_t) <br/> sshd_t: udp name_bind <br/> 32768-61000 (ephemeral_port_t) <br/> all ports &gt; 500 and &lt; 1024 (rpc_port_type) <br/> all ports with out defined types (port_t)</p>

 <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt;</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-sepolicy/">sepolicy</a>(8), <a href="/docs/linux/man/8-selinux/">selinux</a>(8), <a href="/docs/linux/man/8-semanage/">semanage</a>(8)</p>
