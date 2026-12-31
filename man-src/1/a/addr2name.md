---

title: "addr2name(1)"
name: "addr2name"
section: "1"
letter: "a"
url: "/docs/linux/man/1-addr2name/"
description: "addr2name, name2addr – perform DNS lookups from scripts"
---

<p>addr2name, name2addr – perform DNS lookups from scripts</p> <h2>SYNOPSIS</h2>
<p>addr2name [-46cmnr] [HOSTNAMES]</p><p>name2addr [-46cn] [HOSTNAMES]</p><h2>DESCRIPTON</h2>
<p>Write addresses or canonical hostname of specified names to the standard output. If no names are specified via the command line, they are read from the standard input.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-4</b> or <b>--ipv4</b></dt> 
<dd>Only try to perform IPv4 lookups.  </dd> 
<dt><b>-6</b> or <b>--ipv6</b></dt> 
<dd>Only try to perform IPv6 lookups.  </dd> 
<dt><b>-c</b> or <b>--config</b></dt> 
<dd>Only lookup and print results for address families that match locally configured addresses (If the system has no IPv4 resp IPv6 address, then IPv4 resp IPv6 addresses are ignored).  </dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Display some help and exit.  </dd> 
<dt><b>-m</b> or <b>--multiple</b></dt> 
<dd>Normally, if a name yields multiple results, only the first one is printed. With this optional parameter, all results will be printed on a single line, separated by spaces.  </dd> 
<dt><b>-n</b> or <b>--numeric</b></dt> 
<dd>Prevent forward hostname lookup. This ensures that the input names are numeric addresses, which do not need to be looked up. Typically used along with the --reverse option to convert numerical addresses to canonical hostnames.  </dd> 
<dt><b>-r</b> or <b>--reverse</b></dt> 
<dd>Perform a reverse DNS lookup (enabled implicitly with <b>addr2name</b>). <b>addr2name</b> prints numerical resolved addresses by default instead.  </dd> 
<dt><b>--version</b></dt> 
<dd>Display program version and license and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-host/">host</a>(1), <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3), <a href="/docs/linux/man/3-getnameinfo/">getnameinfo</a>(3), <a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a>(5)</p>
 <h2>AUTHOR</h2>
<p>Rémi Denis-Courmont &lt;remi at remlab dot net&gt;</p>
<p>http://www.remlab.net/ndisc6/</p>
