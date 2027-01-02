---
title: "dnscache-conf(8)"
name: "dnscache-conf"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnscache-conf/"
description: "dnscache-conf – sets up a DNS cache service."
---

<p>dnscache-conf – sets up a DNS cache service.</p>
 <h2>SYNOPSIS</h2>
<pre><code>dnscache-conf acct logacct D [ ip ]</code></pre><h2>DESCRIPTION</h2>
<p>This is a reference page. For tutorial information, see the instructions for <br/> <b>workstations</b> (http://cr.yp.to/djbdns/run-cache.html), <br/> <b>home computers</b> (http://cr.yp.to/djbdns/run-cache-home.html), <br/> <b>external caches</b> (http://cr.yp.to/djbdns/run-cache-x.html), or <br/> <b>upgrading from BIND</b> (http://cr.yp.to/djbdns/run-cache-bind-1.html).</p>
<p><b>dnscache-conf</b> creates a service directory <i>D</i> that runs <b><a href="/docs/linux/man/8-dnscache/">dnscache</a></b>(8). The name <i>D</i> must start with a slash and must not contain any special characters. Normally <i>D</i> is <i>/etc/dnscache</i>.</p>
<p>You can run the service under <b>svscan</b>(8) by using the <b>update-service</b>(8) program on Debian GNU/Linux</p>
<p>update-service --add <i>D</i></p>
<p>or by creating a symbolic link in the <b>svscan</b>(8) directory (normally /service or /etc/service), e.g.:</p>
<p>ln -s <i>D</i> /service</p>
<p>The service will start within five seconds, and will be restarted upon reboot. You can use <b>svc</b>(8) to control the service.</p>
<p><b>dnscache-conf</b> arranges for <b><a href="/docs/linux/man/8-dnscache/">dnscache</a></b>(8) to chroot to <i>D</i>/root and to run under the uid and gid of <i>acct</i>. The name <i>acct</i> must not contain any special characters.</p>
<p><b>dnscache-conf</b> arranges for <b><a href="/docs/linux/man/8-dnscache/">dnscache</a></b>(8) to listen for UDP packets and TCP connections on port 53 of <i>ip</i>.</p>
<p><i>ip</i> is optional; if it is not supplied, <b>dnscache-conf</b> arranges for <b><a href="/docs/linux/man/8-dnscache/">dnscache</a></b>(8) to listen on 127.0.0.1.</p>
<p><b>dnscache-conf</b> creates <i>D</i>/root/ip/127.0.0.1 so that <b><a href="/docs/linux/man/8-dnscache/">dnscache</a></b>(8) will accept queries from 127.0.0.1.</p>
<p><b>dnscache-conf</b> puts 128 bytes of not-particularly-secret data into <i>D</i>/seed and arranges for <b><a href="/docs/linux/man/8-dnscache/">dnscache</a></b>(8) to pass <i>D</i>/seed to <b>dns_random_init</b>(3). If your system has a good source of random data, you can replace <i>D</i>/seed with 128 bytes of data from that source.</p>
<p><b>dnscache-conf</b> creates an automatically rotated log directory in <i>D</i>/log/main. The logs are owned by <i>logacct</i>. The corresponding <b>multilog</b>(8) processes run under the uid and gid of <i>logacct</i>. The name <i>logacct</i> must not contain any special characters.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dnscache/">dnscache</a>(8), svscan(8), svc(8), multilog(8), axfrdns-conf(8), rbldns-conf(8), tinydns-conf(8), walldns-conf(8), update-service(8)</p>
<p>http://cr.yp.to/djbdns.html</p>
