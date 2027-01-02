---
title: "walldns-conf(8)"
name: "walldns-conf"
section: "8"
letter: "w"
url: "/docs/linux/man/8-walldns-conf/"
description: "walldns-conf – sets up a DNS wall service."
---

<p>walldns-conf – sets up a DNS wall service.</p>
 <h2>SYNOPSIS</h2>
<pre><code>walldns-conf acct logacct D ip</code></pre><h2>DESCRIPTION</h2>
<p><b>walldns-conf</b> creates a service directory <i>D</i> that runs <b><a href="/docs/linux/man/8-walldns/">walldns</a></b>(8). The name <i>D</i> must start with a slash and must not contain any special characters. Normally <i>D</i> is <i>/etc/walldns</i>.</p>
<p>You can run the service under <b>svscan</b>(8) by using the <b>update-service</b>(8) program on Debian GNU/Linux</p>
<p>update-service --add <i>D</i></p>
<p>or by creating a symbolic link in the <b>svscan</b>(8) directory (normally /service or /etc/service), e.g.:</p>
<p>ln -s <i>D</i> /service</p>
<p>The service will start within five seconds, and will be restarted upon reboot. You can use <b>svc</b>(8) to control the service.</p>
<p><b>walldns-conf</b> arranges for <i>walldns</i> to chroot to <i>D</i>/root and to run under the uid and gid of <i>acct</i>. The name <i>acct</i> must not contain any special characters.</p>
<p><b>walldns-conf</b> arranges for <b><a href="/docs/linux/man/8-walldns/">walldns</a></b>(8) to listen for UDP packets on port 53 of <i>ip</i>, and to send outgoing packets from <i>ip</i>.</p>
<p><b>walldns-conf</b> creates an automatically rotated log directory in <i>D</i>/log/main. The logs are owned by <i>logacct</i>. The corresponding <b>multilog</b>(8) processes run under the uid and gid of <i>logacct</i>. The name <i>logacct</i> must not contain any special characters.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-walldns/">walldns</a>(8), svscan(8), svc(8), multilog(8), axfrdns-conf(8), rbldns-conf(8), tinydns-conf(8), dnscache-conf(8), update-service(8)</p>
<p>http://cr.yp.to/djbdns.html</p>
