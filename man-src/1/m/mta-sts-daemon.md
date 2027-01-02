---
title: "mta-sts-daemon(1)"
name: "mta-sts-daemon"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mta-sts-daemon/"
description: "mta-sts-daemon – provide MTA-STS policy to Postfix as policy map"
---

<p>mta-sts-daemon – provide MTA-STS policy to Postfix as policy map</p> <h2>SYNOPSIS</h2>
<pre><code>mta-sts-daemon [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>This daemon opens a socket where Postfix can query and retrieve the MTA-STS policy for a domain. The configuration file is described in <b>mta-sts-daemon.yml</b>(5).</p>
<p>MTA-STS, specified in RFC 8461 [0], is a security standard for email servers. When a site configures MTA-STS, other mail servers can require the successful authentication of that site when forwarding mail there.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>show a help message and exit</p>
<p><b>-v, --verbosity</b> <i>VERBOSITY</i></p>
<p>set log verbosity level: <i>debug</i>, <i>info</i> (default), <i>warn</i>, <i>error</i>, or <i>fatal</i>.</p>
<p><b>-c, --config</b> <i>FILE</i></p>
<p>config file location (default: <i>/etc/mta-sts-daemon.yml</i>)</p>
<p><b>-g, --group</b> <i>GROUP</i></p>
<p>change eGID to this group (default: <i>none</i>)</p>
<p><b>-l, --logfile</b> <i>FILE</i></p>
<p>log file location (default: <i>none</i>)</p>
<p><b>-p, --pidfile</b> <i>PIDFILE</i></p>
<p>name of the file to write the current pid to (default: <i>none</i>)</p>
<p><b>-u, --user</b> <i>USER</i></p>
<p>change eUID to this user (default: <i>none</i>)</p>
<p><b>--disable-uvloop</b></p>
<p>do not use uvloop even if it is available (default: enabled if available)</p> <h2>EXAMPLES</h2>
<p>Configure Postfix in <i>/etc/postfix/main.cf</i>:</p>
 <pre>smtp_tls_policy_maps = socketmap:inet:127.0.0.1:8461:postfix
smtp_tls_CApath = /etc/ssl/certs/</pre> <p>Reload Postfix. Then verify it works:</p>
<p><b>/usr/sbin/postmap -q dismail.de socketmap:inet:127.0.0.1:8461:postfix</b></p>
<p>This configuration overrides DANE TLS authentication. If you wish to meet the requirement of RFC 8461, section 2, you should list a DANE policy resolver (or a static lookup table for domains known to implement both MTA-STS &amp; DANE) before mta-sts-daemon in smtp_tls_policy_maps.</p> <h2>SEE ALSO</h2>
<p><b>mta-sts-query</b>(1), <b>mta-sts-daemon.yml</b>(5)</p> <h2>NOTES</h2>
<p>0.</p>
<p><b>SMTP MTA Strict Transport Security (MTA-STS)</b>: <i></i> &lt;https://tools.ietf.org/html/rfc8461&gt;</p>
