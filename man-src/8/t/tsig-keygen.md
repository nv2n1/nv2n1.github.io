---
title: "tsig-keygen(8)"
name: "tsig-keygen"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tsig-keygen/"
description: "tsig-keygen – TSIG key generation tool"
---

<p>tsig-keygen – TSIG key generation tool</p> <h2>SYNOPSIS</h2>
<pre><code>tsig-keygen [-a algorithm] [-h] [name]</code></pre><h2>DESCRIPTION</h2>
<p><b>tsig-keygen</b> is an utility that generates keys for use with TSIG (Transaction Signatures) as defined in <b>RFC 2845</b> &lt;https://datatracker.ietf.org/doc/html/rfc2845.html&gt;. The resulting keys can be used, for example, to secure dynamic DNS updates to a zone, or for the <b>rndc</b> command channel.</p>
<p>A domain name can be specified on the command line to be used as the name of the generated key. If no name is specified, the default is <b>tsig-key</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-a algorithm</b></dt> 
<dd>This option specifies the algorithm to use for the TSIG key. Available choices are: hmac-md5, hmac-sha1, hmac-sha224, hmac-sha256, hmac-sha384, and hmac-sha512. The default is hmac-sha256. Options are case-insensitive, and the &quot;hmac-&quot; prefix may be omitted.</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>This option prints a short summary of options and arguments.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nsupdate/">nsupdate</a>(1)</b>, <b><a href="/docs/linux/man/5-named-conf/">named.conf</a>(5)</b>, <b><a href="/docs/linux/man/8-named/">named</a>(8)</b>, BIND 9 Administrator Reference Manual.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
