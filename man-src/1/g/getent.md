---

title: "getent(1)"
name: "getent"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getent/"
description: "getent – get entries from Name Service Switch libraries"
---

<p>getent – get entries from Name Service Switch libraries</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>getent</code></td> <td>[<i>option</i> ...] <i>database</i> <i>key</i> ...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <b>getent</b> command displays entries from databases supported by the Name Service Switch libraries, which are configured in <i>/etc/nsswitch.conf</i>. If one or more <i>key</i> arguments are provided, then only the entries that match the supplied keys will be displayed. Otherwise, if no <i>key</i> is provided, all entries will be displayed (unless the database does not support enumeration).</p>
<p>The <i>database</i> may be any of those supported by the GNU C Library, listed below:</p>
<dl> 
<dt><b>ahosts</b></dt> 
<dd>When no <i>key</i> is provided, use <b><a href="/docs/linux/man/3-sethostent/">sethostent</a></b>(3), <b><a href="/docs/linux/man/3-gethostent/">gethostent</a></b>(3), and <b><a href="/docs/linux/man/3-endhostent/">endhostent</a></b>(3) to enumerate the hosts database. This is identical to using <b><a href="/docs/linux/man/5-hosts/">hosts</a></b>(5). When one or more <i>key</i> arguments are provided, pass each <i>key</i> in succession to <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3) with the address family <b>AF_UNSPEC</b>, enumerating each socket address structure returned.</dd> 
<dt><b>ahostsv4</b></dt> 
<dd>Same as <b>ahosts</b>, but use the address family <b>AF_INET</b>.</dd> 
<dt><b>ahostsv6</b></dt> 
<dd>Same as <b>ahosts</b>, but use the address family <b>AF_INET6</b>. The call to <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3) in this case includes the <b>AI_V4MAPPED</b> flag.</dd> 
<dt><b>aliases</b></dt> 
<dd>When no <i>key</i> is provided, use <b><a href="/docs/linux/man/3-setaliasent/">setaliasent</a></b>(3), <b><a href="/docs/linux/man/3-getaliasent/">getaliasent</a></b>(3), and <b><a href="/docs/linux/man/3-endaliasent/">endaliasent</a></b>(3) to enumerate the aliases database. When one or more <i>key</i> arguments are provided, pass each <i>key</i> in succession to <b><a href="/docs/linux/man/3-getaliasbyname/">getaliasbyname</a></b>(3) and display the result.</dd> 
<dt><b>ethers</b></dt> 
<dd>When one or more <i>key</i> arguments are provided, pass each <i>key</i> in succession to <b><a href="/docs/linux/man/3-ether_aton/">ether_aton</a></b>(3) and <b><a href="/docs/linux/man/3-ether_hostton/">ether_hostton</a></b>(3) until a result is obtained, and display the result. Enumeration is not supported on <b>ethers</b>, so a <i>key</i> must be provided.</dd> 
<dt><b>group</b></dt> 
<dd>When no <i>key</i> is provided, use <b><a href="/docs/linux/man/3-setgrent/">setgrent</a></b>(3), <b><a href="/docs/linux/man/3-getgrent/">getgrent</a></b>(3), and <b><a href="/docs/linux/man/3-endgrent/">endgrent</a></b>(3) to enumerate the group database. When one or more <i>key</i> arguments are provided, pass each numeric <i>key</i> to <b><a href="/docs/linux/man/3-getgrgid/">getgrgid</a></b>(3) and each nonnumeric <i>key</i> to <b><a href="/docs/linux/man/3-getgrnam/">getgrnam</a></b>(3) and display the result.</dd> 
<dt><b>gshadow</b></dt> 
<dd>When no <i>key</i> is provided, use <b>setsgent</b>(3), <b>getsgent</b>(3), and <b>endsgent</b>(3) to enumerate the gshadow database. When one or more <i>key</i> arguments are provided, pass each <i>key</i> in succession to <b>getsgnam</b>(3) and display the result.</dd> 
<dt><b>hosts</b></dt> 
<dd>When no <i>key</i> is provided, use <b><a href="/docs/linux/man/3-sethostent/">sethostent</a></b>(3), <b><a href="/docs/linux/man/3-gethostent/">gethostent</a></b>(3), and <b><a href="/docs/linux/man/3-endhostent/">endhostent</a></b>(3) to enumerate the hosts database. When one or more <i>key</i> arguments are provided, pass each <i>key</i> to <b><a href="/docs/linux/man/3-gethostbyaddr/">gethostbyaddr</a></b>(3) or <b><a href="/docs/linux/man/3-gethostbyname2/">gethostbyname2</a></b>(3), depending on whether a call to <b><a href="/docs/linux/man/3-inet_pton/">inet_pton</a></b>(3) indicates that the <i>key</i> is an IPv6 or IPv4 address or not, and display the result.</dd> 
<dt><b>initgroups</b></dt> 
<dd>When one or more <i>key</i> arguments are provided, pass each <i>key</i> in succession to <b><a href="/docs/linux/man/3-getgrouplist/">getgrouplist</a></b>(3) and display the result. Enumeration is not supported on <b>initgroups</b>, so a <i>key</i> must be provided.</dd> 
<dt><b>netgroup</b></dt> 
<dd>When one <i>key</i> is provided, pass the <i>key</i> to <b><a href="/docs/linux/man/3-setnetgrent/">setnetgrent</a></b>(3) and, using <b><a href="/docs/linux/man/3-getnetgrent/">getnetgrent</a></b>(3) display the resulting string triple (<i>hostname</i>, <i>username</i>, <i>domainname</i>). Alternatively, three <i>keys</i> may be provided, which are interpreted as the <i>hostname</i>, <i>username</i>, and <i>domainname</i> to match to a netgroup name via <b><a href="/docs/linux/man/3-innetgr/">innetgr</a></b>(3). Enumeration is not supported on <b>netgroup</b>, so either one or three <i>keys</i> must be provided.</dd> 
<dt><b>networks</b></dt> 
<dd>When no <i>key</i> is provided, use <b><a href="/docs/linux/man/3-setnetent/">setnetent</a></b>(3), <b><a href="/docs/linux/man/3-getnetent/">getnetent</a></b>(3), and <b><a href="/docs/linux/man/3-endnetent/">endnetent</a></b>(3) to enumerate the networks database. When one or more <i>key</i> arguments are provided, pass each numeric <i>key</i> to <b><a href="/docs/linux/man/3-getnetbyaddr/">getnetbyaddr</a></b>(3) and each nonnumeric <i>key</i> to <b><a href="/docs/linux/man/3-getnetbyname/">getnetbyname</a></b>(3) and display the result.</dd> 
<dt><b>passwd</b></dt> 
<dd>When no <i>key</i> is provided, use <b><a href="/docs/linux/man/3-setpwent/">setpwent</a></b>(3), <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3), and <b><a href="/docs/linux/man/3-endpwent/">endpwent</a></b>(3) to enumerate the passwd database. When one or more <i>key</i> arguments are provided, pass each numeric <i>key</i> to <b><a href="/docs/linux/man/3-getpwuid/">getpwuid</a></b>(3) and each nonnumeric <i>key</i> to <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3) and display the result.</dd> 
<dt><b>protocols</b></dt> 
<dd>When no <i>key</i> is provided, use <b><a href="/docs/linux/man/3-setprotoent/">setprotoent</a></b>(3), <b><a href="/docs/linux/man/3-getprotoent/">getprotoent</a></b>(3), and <b><a href="/docs/linux/man/3-endprotoent/">endprotoent</a></b>(3) to enumerate the protocols database. When one or more <i>key</i> arguments are provided, pass each numeric <i>key</i> to <b><a href="/docs/linux/man/3-getprotobynumber/">getprotobynumber</a></b>(3) and each nonnumeric <i>key</i> to <b><a href="/docs/linux/man/3-getprotobyname/">getprotobyname</a></b>(3) and display the result.</dd> 
<dt><b>rpc</b></dt> 
<dd>When no <i>key</i> is provided, use <b><a href="/docs/linux/man/3-setrpcent/">setrpcent</a></b>(3), <b><a href="/docs/linux/man/3-getrpcent/">getrpcent</a></b>(3), and <b><a href="/docs/linux/man/3-endrpcent/">endrpcent</a></b>(3) to enumerate the rpc database. When one or more <i>key</i> arguments are provided, pass each numeric <i>key</i> to <b><a href="/docs/linux/man/3-getrpcbynumber/">getrpcbynumber</a></b>(3) and each nonnumeric <i>key</i> to <b><a href="/docs/linux/man/3-getrpcbyname/">getrpcbyname</a></b>(3) and display the result.</dd> 
<dt><b>services</b></dt> 
<dd>When no <i>key</i> is provided, use <b><a href="/docs/linux/man/3-setservent/">setservent</a></b>(3), <b><a href="/docs/linux/man/3-getservent/">getservent</a></b>(3), and <b><a href="/docs/linux/man/3-endservent/">endservent</a></b>(3) to enumerate the services database. When one or more <i>key</i> arguments are provided, pass each numeric <i>key</i> to <b>getservbynumber</b>(3) and each nonnumeric <i>key</i> to <b><a href="/docs/linux/man/3-getservbyname/">getservbyname</a></b>(3) and display the result.</dd> 
<dt><b>shadow</b></dt> 
<dd>When no <i>key</i> is provided, use <b><a href="/docs/linux/man/3-setspent/">setspent</a></b>(3), <b><a href="/docs/linux/man/3-getspent/">getspent</a></b>(3), and <b><a href="/docs/linux/man/3-endspent/">endspent</a></b>(3) to enumerate the shadow database. When one or more <i>key</i> arguments are provided, pass each <i>key</i> in succession to <b><a href="/docs/linux/man/3-getspnam/">getspnam</a></b>(3) and display the result.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--service </b><i>service</i></dt> 
 
<dt><b>-s </b><i>service</i></dt> 
<dd>Override all databases with the specified service. (Since glibc 2.2.5.)</dd> 
<dt><b>--service </b><i>database</i><b>:</b><i>service</i></dt> 
 
<dt><b>-s </b><i>database</i><b>:</b><i>service</i></dt> 
<dd>Override only specified databases with the specified service. The option may be used multiple times, but only the last service for each database will be used. (Since glibc 2.4.)</dd> 
<dt><b>--no-idn</b></dt> 
 
<dt><b>-i</b></dt> 
<dd>Disables IDN encoding in lookups for <b>ahosts</b>/<b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3) (Since glibc-2.13.)</dd> 
<dt><b>--help</b></dt> 
 
<dt><b>-?</b></dt> 
<dd>Print a usage summary and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a short usage summary and exit.</dd> 
<dt><b>--version</b></dt> 
 
<dt><b>-V</b></dt> 
<dd>Print the version number, license, and disclaimer of warranty for <b>getent</b>.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>One of the following exit values can be returned by <b>getent</b>:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Command completed successfully.</dd> 
<dt><b>1</b></dt> 
<dd>Missing arguments, or <i>database</i> unknown.</dd> 
<dt><b>2</b></dt> 
<dd>One or more supplied <i>key</i> could not be found in the <i>database</i>.</dd> 
<dt><b>3</b></dt> 
<dd>Enumeration not supported on this <i>database</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>nsswitch.conf</b>(5)</p>
