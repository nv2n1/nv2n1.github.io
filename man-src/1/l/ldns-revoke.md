---

title: "ldns-revoke(1)"
name: "ldns-revoke"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldns-revoke/"
description: "ldns-revoke – sets the revoke bit of a DNSKEY"
---

<p>ldns-revoke – sets the revoke bit of a DNSKEY</p> <h2>SYNOPSIS</h2>
<pre><code>ldns-revoke file</code></pre><h2>DESCRIPTION</h2>
<p><b>ldns-revoke</b> is used to revoke a public DNSKEY RR. When run it will read <i>file</i> with a DNSKEY RR in it, sets the revoke bit and write back the output to <i>file</i> .</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>Write the result to stdout instead of a file  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by the ldns team as an example for ldns usage.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dns-team@nlnetlabs.nl&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
