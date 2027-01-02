---
title: "axfrdns-conf(8)"
name: "axfrdns-conf"
section: "8"
letter: "a"
url: "/docs/linux/man/8-axfrdns-conf/"
description: "axfrdns-conf – sets up a DNS zone-transfer service."
---

<p>axfrdns-conf – sets up a DNS zone-transfer service.</p>
 <h2>SYNOPSIS</h2>
<pre><code>axfrdns-conf acct logacct D tiny ip</code></pre><h2>DESCRIPTION</h2>
<p><b>axfrdns-conf</b> creates a service directory <i>D</i> that runs <b><a href="/docs/linux/man/8-axfrdns/">axfrdns</a></b>(8) under <b><a href="/docs/linux/man/1-tcpserver/">tcpserver</a></b>(1). The name <i>D</i> must start with a slash and must not contain any special characters. Normally <i>D</i> is <i>/etc/axfrdns</i>.</p>
<p>You can run the service under <b>svscan</b>(8) by using the <b>update-service</b>(8) program on Debian GNU/Linux</p>
<p>update-service --add <i>D</i></p>
<p>or by creating a symbolic link in the <b>svscan</b>(8) directory (normally /service or /etc/service), e.g.:</p>
<p>ln -s <i>D</i> /service</p>
<p>The service will start within five seconds, and will be restarted upon reboot. You can use <b>svc</b>(8) to control the service.</p>
<p><b>axfrdns-conf</b> arranges for <b><a href="/docs/linux/man/1-tcpserver/">tcpserver</a></b>(1) to listen for TCP connections on port 53 of <i>ip</i>. It sets up <i>D</i>/tcp in <b><a href="/docs/linux/man/1-tcprules/">tcprules</a></b>(1) format to control access to <b><a href="/docs/linux/man/8-axfrdns/">axfrdns</a></b>(8); initially all access is denied. It also sets up <i>D</i>/Makefile to compile <i>tcp</i> into <i>tcp.cdb</i> for <b><a href="/docs/linux/man/1-tcpserver/">tcpserver</a></b>(1).</p>
<p><b>axfrdns-conf</b> arranges for <b><a href="/docs/linux/man/8-axfrdns/">axfrdns</a></b>(8) to chroot to <i>tiny</i>/root and to run under the uid and gid of <i>acct</i>. The name <i>tiny</i> must start with a slash and must not contain any special characters; normally it is <i>/etc/tinydns</i>. The name <i>acct</i> must not contain any special characters.</p>
<p><b>axfrdns-conf</b> creates an automatically rotated log directory in <i>D</i>/log/main. The logs are owned by <i>logacct</i>. The corresponding <b>multilog</b>(8) processes run under the uid and gid of <i>logacct</i>. The name <i>logacct</i> must not contain any special characters.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-axfrdns/">axfrdns</a>(8), svscan(8), svc(8), multilog(8), dnscache-conf(8), rbldns-conf(8), tinydns-conf(8), walldns-conf(8), update-service(8)</p>
<p>http://cr.yp.to/djbdns.html</p>
