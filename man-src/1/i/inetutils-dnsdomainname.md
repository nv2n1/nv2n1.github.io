---

title: "inetutils-dnsdomainname(1)"
name: "inetutils-dnsdomainname"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inetutils-dnsdomainname/"
description: "dnsdomainname – show DNS domain name"
---

<p><code>dnsdomainname</code> – show DNS domain name</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dnsdomainname</code></td> <td>[<var>option ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Show the domain part of the system's fully qualified host name.</p>
<p>The tool uses <a href="/docs/linux/man/2-gethostname/">gethostname</a>(2) to get the host name of the system and getaddrinfo(2) to resolve it into a canonical name. The part after the first period (‘.’) of the canonical name is shown.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-</code>?, <code>--help</code></dt> 
<dd>Give this help list.</dd> 
<dt><code>--usage</code></dt> 
<dd>Give a short usage message.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print program version.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-gethostname/">gethostname</a>(2), <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3)</p>
