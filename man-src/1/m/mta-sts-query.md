---
title: "mta-sts-query(1)"
name: "mta-sts-query"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mta-sts-query/"
description: "mta-sts-query – retrieve MTA-STS policy of a domain"
---

<p>mta-sts-query – retrieve MTA-STS policy of a domain</p> <h2>SYNOPSIS</h2>
<pre><code>mta-sts-query [OPTION]... DOMAIN [KNOWN_VERSION]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve the MTA-STS policy of a domain and display the result on standard output. This diagnostic utility is also useful without Postfix.</p>
<p>MTA-STS, specified in RFC 8461 [0], is a security standard for email servers. When a site configures MTA-STS, other mail servers can require the successful authentication of that site when forwarding mail there.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>show a help message and exit</p>
<p><b>-v, --verbosity</b> <i>VERBOSITY</i></p>
<p>set verbosity level: <i>debug</i>, <i>info</i>, <i>warn</i> (default), <i>error</i>, or <i>fatal</i>.</p>
<p><b>DOMAIN</b></p>
<p>domain for which to retrieve the MTA-STS policy</p>
<p><b>KNOWN_VERSION</b></p>
<p>latest known version (default: None)</p> <h2>EXAMPLES</h2>
<p>Retrieve MTA-STS policy for dismail.de:</p>
<p><b>mta-sts-query dismail.de</b></p> <h2>SEE ALSO</h2>
<p><b>mta-sts-daemon</b>(1), <b>mta-sts-daemon.yml</b>(5)</p> <h2>NOTES</h2>
<p>0.</p>
<p><b>SMTP MTA Strict Transport Security (MTA-STS)</b>: <i></i> &lt;https://tools.ietf.org/html/rfc8461&gt;</p>
