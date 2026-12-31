---

title: "ldns-rrsig(1)"
name: "ldns-rrsig"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldns-rrsig/"
description: "ldns-rrsig – print out the inception and expiration dates in human readable form"
---

<p>ldns-rrsig – print out the inception and expiration dates in human readable form</p> <h2>SYNOPSIS</h2>
<pre><code>ldns-rrsig domain [ type ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ldns-rrsig</b> is used to print the expiration and inception date of a RRSIG. The first argument is a domain name. <b>ldns-rrsig</b> will query the authoritative servers for that domain to get a list of RRSIGs. It will then print out the inception and expiration dates for the RRSIG covering the SOA record.</p>
<p>If the second argument <b>type</b> is given the RRSIG covering that type will be shown.</p>
 <h2>AUTHOR</h2>
<p>Written by the ldns team as an example for ldns usage.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dns-team@nlnetlabs.nl&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
