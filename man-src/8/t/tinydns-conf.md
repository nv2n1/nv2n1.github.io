---
title: "tinydns-conf(8)"
name: "tinydns-conf"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tinydns-conf/"
description: "tinydns-conf – sets up a DNS publication service."
---

<p>tinydns-conf – sets up a DNS publication service.</p>
 <h2>SYNOPSIS</h2>
<pre><code>tinydns-conf acct logacct D ip</code></pre><h2>DESCRIPTION</h2>
<p>This is a reference page. For tutorial information, see the instructions for <br/> <b>running a DNS server</b> (http://cr.yp.to/djbdns/run-server.html).</p>
<p><b>tinydns-conf</b> creates a service directory <i>D</i> that runs <b><a href="/docs/linux/man/8-tinydns/">tinydns</a></b>(8). The name <i>D</i> must start with a slash and must not contain any special characters. Normally <i>D</i> is <i>/etc/tinydns</i>.</p>
<p>You can run the service under <b>svscan</b>(8) by using the <b>update-service</b>(8) program on Debian GNU/Linux</p>
<p>update-service --add <i>D</i></p>
<p>or by creating a symbolic link in the <b>svscan</b>(8) directory (normally /service or /etc/service), e.g.:</p>
<p>ln -s <i>D</i> /service</p>
<p>The service will start within five seconds, and will be restarted upon reboot. You can use <b>svc</b>(8) to control the service.</p>
<p><b>tinydns-conf</b> arranges for <b><a href="/docs/linux/man/8-tinydns/">tinydns</a></b>(8) to chroot to <i>D</i>/root and to run under the uid and gid of <i>acct</i>. The name <i>acct</i> must not contain any special characters.</p>
<p><b>tinydns-conf</b> creates <i>D</i>/root/Makefile to run <b><a href="/docs/linux/man/8-tinydns-data/">tinydns-data</a></b>(8) upon request.</p>
<p><b>tinydns-conf</b> arranges for <b><a href="/docs/linux/man/8-tinydns/">tinydns</a></b>(8) to listen for UDP packets on port 53 of <i>ip</i>, and to send outgoing packets from <i>ip</i>.</p>
<p><b>tinydns-conf</b> creates an automatically rotated log directory in <i>D</i>/log/main. The logs are owned by <i>logacct</i>. The corresponding <i>multilog</i>(8) processes run under the uid and gid of <i>logacct</i>. The name <i>logacct</i> must not contain any special characters.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-tinydns/">tinydns</a>(8), svscan(8), svc(8), multilog(8), axfrdns-conf(8), rbldns-conf(8), dnscache-conf(8), walldns-conf(8), update-service(8)</p>
<p>http://cr.yp.to/djbdns.html</p>
