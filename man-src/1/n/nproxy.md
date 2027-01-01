---
title: "nproxy(1)"
name: "nproxy"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nproxy/"
description: "nproxy – DNS notification proxy"
---

<p>nproxy – DNS notification proxy</p> <h2>SYNOPSIS</h2>
<pre><code>nproxy --powerdns-address ADDRESS [OPTION]... ADDRESS...</code></pre><h2>DESCRIPTION</h2>
<p><b>nproxy</b> is a simple daemon that reads DNS NOTIFY queries on one address and forwards them to an 'inner' nameserver that will process the notification.</p>
<p>Its usecase is e.g. a private authoritative server inside a NAT or firewalled LAN where <b>nproxy</b> is deployed in the DMZ.</p>
<p>The PowerDNS Authoritative Server has the trusted-notification-proxy option that should be set to the address set with <i>--origin-address</i> to accept these proxied notifications.</p>
<p><b>nproxy</b> also has a health-check option built in. A query for 'pdns.nproxy.' with QType 'TXT' will be responded to with an answer of &quot;OK&quot; (inside the TXT record. When the query is for an A-record, '1.2.3.4.' is returned.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--powerdns-address</b><i> &lt;ADDRESS&gt;</i></dt> 
<dd>IP address of the PowerDNS server to forward the notifications to.</dd> 
<dt><b>--chroot</b><i> &lt;PATH&gt;</i></dt> 
<dd>chroot to <i>PATH</i> for additional security.</dd> 
<dt><b>--setuid</b><i> &lt;UID&gt;</i></dt> 
<dd>setuid to this numerical <i>UID</i>.</dd> 
<dt><b>--setgid</b><i> &lt;GID&gt;</i></dt> 
<dd>setgid to this numerical <i>GID</i>.</dd> 
<dt><b>--origin-address</b><i> &lt;ADDRESS&gt;</i></dt> 
<dd>Set the source of the notifications sent to PowerDNS to <i>ADDRESS</i>. By default, the best matching address (kernel's choice) is used.</dd> 
<dt><b>--listen-address</b><i> &lt;ADDRESS&gt;</i></dt> 
<dd>IP addresses to listen on.</dd> 
<dt><b>--listen-port</b><i> &lt;PORT&gt;</i></dt> 
<dd>Source port to listen on, 53 by default.</dd> 
<dt><b>-d<i>,</i><b></b></b><i><b>--daemon</b></i><b><b> &lt;ARG&gt;</b></b></dt> 
<dd>Set <i>ARG</i> to 0 to disable running in the background.</dd> 
<dt><b>-v<i>,</i><b> --verbose</b></b></dt> 
<dd>Be verbose</dd>
</dl><h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
