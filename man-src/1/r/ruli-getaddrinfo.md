---
title: "ruli-getaddrinfo(1)"
name: "ruli-getaddrinfo"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ruli-getaddrinfo/"
description: "srvsearch, sync_srvsearch, smtpsearch, sync_smtpsearch, httpsearch, sync_httpsearch, ruli-getaddrinfo, getaddrinfo – Sample programs for RULI Library (RFC 2782)"
---

<p>srvsearch, sync_srvsearch, smtpsearch, sync_smtpsearch, httpsearch, sync_httpsearch, ruli-getaddrinfo, getaddrinfo <br/> - Sample programs for RULI Library (RFC 2782)</p> <h2>SYNOPSIS</h2>
<pre><code>echo _service._protocol.nongnu.org | getaddrinfo
echo _service._protocol.nongnu.org | ruli-getaddrinfo [ options ]
echo _service._protocol.nongnu.org | srvsearch [ options ]
echo _service._protocol.nongnu.org | sync_srvsearch [ options ]
echo nongnu.org | smtpsearch [ options ]
echo nongnu.org | sync_smtpsearch [ options ]
echo nongnu.org | httpsearch [ options ]
echo nongnu.org | sync_httpsearch [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly sample programs for the <b>ruli(3)</b> library.</p>
<p><b>ruli</b> is a library aimed at querying DNS SRV resource records.</p> <h2>OPTIONS</h2>
<dl> 
<dt>For http searches, one can force the port number by specifying it as the first option.</dt> 
 
<dt><b>search</b></dt> 
<dd>Use the resolver search list defined in ´/etc/resolv.conf´.</dd> 
<dt><b>need_ra</b></dt> 
<dd>Require RA (Recursion Available) bit in the name server answer.</dd> 
<dt><b>noinet</b></dt> 
<dd>Don´t fetch IPv4 addresses.</dd> 
<dt><b>noinet6</b></dt> 
<dd>Don´t fetch IPv6 addresses.</dd> 
<dt><b>uri_port</b></dt> 
<dd>Assume the specified default port was forced by the user-supplied URI.</dd> 
<dt><b>nowalk</b></dt> 
<dd>Don´t search addresses missing from the name server answer.</dd> 
<dt><b>nofall</b></dt> 
<dd>Don´t launch fallback queries for addresses, if the SRV query fails.</dd> 
<dt><b>nosort6</b></dt> 
<dd>Don´t sort the address list to give preference to IPv6 addresses.</dd> 
<dt><b>rfc3484</b></dt> 
<dd>Enable RFC3484 destination address selection rules.</dd> 
<dt><b>cname</b></dt> 
<dd>Allow CNAME in SRV targets.</dd>
</dl> <h2>EXAMPLES</h2>
<p>echo _sip._udp.nongnu.org | getaddrinfo <br/> echo _telnet._tcp.nongnu.org | ruli-getaddrinfo rfc3484 <br/> echo _smtp._tcp.nongnu.org | srvsearch search <br/> echo _smtp._tcp.nongnu.org | sync_srvsearch search noinet6 <br/> echo nongnu.org | smtpsearch noinet <br/> echo nongnu.org | sync_smtpsearch nowalk nofall <br/> echo nongnu.org | httpsearch noinet6 <br/> echo nongnu.org | sync_httpsearch 80</p> <h2>SEE ALSO</h2>
<p>ruli(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Everton da Silva Marques &lt;evertonsm@yahoo.com.br&gt;.</p>
