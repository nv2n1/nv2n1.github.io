---
title: "pdns_notify(1)"
name: "pdns_notify"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdns_notify/"
description: "pdns_notify – A simple DNS NOTIFY sender"
---

<p>pdns_notify – A simple DNS NOTIFY sender</p> <h2>SYNOPSIS</h2>
<pre><code>pdns_notify IP_ADDRESS/HOSTNAME[:PORT] DOMAIN</code></pre><h2>DESCRIPTION</h2>
<p><b>pdns_notify</b> sends a DNS NOTIFY message to <i>IP_ADDRESS</i> or <i>HOSTNAME</i>, by default on port 53, for <i>DOMAIN</i> and prints the remote nameserver's response. If <i>HOSTNAME</i> resolves to multiple IP addresses, each one is notified.</p> <h2>OPTIONS</h2>
<p>None</p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
