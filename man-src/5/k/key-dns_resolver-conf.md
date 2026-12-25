---
title: "key.dns_resolver.conf(5)"
name: "key-dns_resolver-conf"
section: "5"
letter: "k"
url: "/docs/linux/man/5-key-dns_resolver-conf/"
description: "key.dns_resolver.conf – Kernel DNS resolver config"
---

<p>key.dns_resolver.conf – Kernel DNS resolver config</p> <h2>DESCRIPTION</h2>
<p>This file is used by the key.dns_resolver(5) program to set parameters. Unless otherwise overridden with the <b>-c</b> flag, the program reads:</p>
<dl> 
 
<dd>/etc/key.dns_resolver.conf</dd>
</dl>
<p>Configuration options are given in <b>key[=value]</b> form, where <b>value</b> is optional. If present, the value may be surrounded by a pair of single ('') or double quotes (&quot;&quot;) which will be stripped off. The special characters in the value may be escaped with a backslash to turn them into ordinary characters.</p>
<p>Lines beginning with a '#' are considered comments and ignored. A '#' symbol anywhere after the '=' makes the rest of the line into a comment unless the '#' is inside a quoted section or is escaped.</p>
<p>Leading and trailing spaces and spaces around the '=' symbol will be stripped off.</p>
<p>Available options include:</p>
<dl> 
<dt><b>default_ttl=&lt;number&gt;</b></dt> 
<dd>The number of seconds to set as the expiration on a cached record. This will be overridden if the program manages to retrieve TTL information along with the addresses (if, for example, it accesses the DNS directly). The default is 5 seconds. The value must be in the range 1 to INT_MAX.</dd>
</dl>
<p>The file can also include comments beginning with a '#' character unless otherwise suppressed by being inside a quoted value or being escaped with a backslash.</p>
 <h2>FILES</h2>
<p>/etc/key.dns_resolver.conf</p> <h2>SEE ALSO</h2>
<p><b>key.dns_resolver</b>(8)</p>
