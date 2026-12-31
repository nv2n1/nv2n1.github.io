---

title: "ldns-update(1)"
name: "ldns-update"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldns-update/"
description: "ldns-update – send a dynamic update packet"
---

<p>ldns-update – send a dynamic update packet</p> <h2>SYNOPSIS</h2>
<pre><code>ldns-update name [ zone ] [ ip ] [ tsig_name tsig_alg tsig_hmac ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ldns-update</b> is used to send a dynamic update packet.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>name</b></dt> 
<dd>The domainname to associate with the given <b>ip</b> address.  </dd> 
<dt><b>zone</b></dt> 
<dd>When given uses this <b>zone</b> instead of trying to find and process <b>domain</b>'s SOA record.  </dd> 
<dt><b>ip</b></dt> 
<dd>Send the update to this IP address. Or, when the literal text <b>none</b> is given, remove any previous addresses.  </dd> 
<dt><b>tsig_name tsig_alg tsig_hmac</b></dt> 
<dd>Use TSIG (rfc2845) to authenticate.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>ldns-update my.example.org 1.2.3.4</p>
 <h2>AUTHOR</h2>
<p>Written by Jakob Schlyter and Håkan Olsson, as an addition to the ldns library from NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dns-team@nlnetlabs.nl&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
