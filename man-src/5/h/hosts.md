---
title: "hosts(5)"
name: "hosts"
section: "5"
letter: "h"
url: "/docs/linux/man/5-hosts/"
description: "hosts – static table lookup for hostnames"
---

<p>hosts – static table lookup for hostnames</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/hosts</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes the format of the <i>/etc/hosts</i> file. This file is a simple text file that associates IP addresses with hostnames, one line per IP address. For each host a single line should be present with the following information:</p> <p>IP_address canonical_hostname [aliases...]</p> <p>The IP address can conform to either IPv4 or IPv6. Fields of the entry are separated by any number of blanks and/or tab characters. Text from a &quot;#&quot; character until the end of the line is a comment, and is ignored. Host names may contain only alphanumeric characters, minus signs (&quot;-&quot;), and periods (&quot;.&quot;). They must begin with an alphabetic character and end with an alphanumeric character. Optional aliases provide for name changes, alternate spellings, shorter hostnames, or generic hostnames (for example, <i>localhost</i>). If required, a host may have two separate entries in this file; one for each version of the Internet Protocol (IPv4 and IPv6).</p>
<p>The Berkeley Internet Name Domain (BIND) Server implements the Internet name server for UNIX systems. It augments or replaces the <i>/etc/hosts</i> file or hostname lookup, and frees a host from relying on <i>/etc/hosts</i> being up to date and complete.</p>
<p>In modern systems, even though the host table has been superseded by DNS, it is still widely used for:</p>
<dl> 
<dt><b>bootstrapping</b></dt> 
<dd>Most systems have a small host table containing the name and address information for important hosts on the local network. This is useful when DNS is not running, for example during system bootup.</dd> 
<dt><b>NIS</b></dt> 
<dd>Sites that use NIS use the host table as input to the NIS host database. Even though NIS can be used with DNS, most NIS sites still use the host table with an entry for all local hosts as a backup.</dd> 
<dt><b>isolated nodes</b></dt> 
<dd>Very small sites that are isolated from the network use the host table instead of DNS. If the local information rarely changes, and the network is not connected to the Internet, DNS offers little advantage.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/hosts</i></p> <h2>NOTES</h2>
<p>Modifications to this file normally take effect immediately, except in cases where the file is cached by applications.</p> <h3>Historical notes</h3>
<p>RFC 952 gave the original format for the host table, though it has since changed.</p>
<p>Before the advent of DNS, the host table was the only way of resolving hostnames on the fledgling Internet. Indeed, this file could be created from the official host data base maintained at the Network Information Control Center (NIC), though local changes were often required to bring it up to date regarding unofficial aliases and/or unknown hosts. The NIC no longer maintains the hosts.txt files, though looking around at the time of writing (circa 2000), there are historical hosts.txt files on the WWW. I just found three, from 92, 94, and 95.</p> <h2>EXAMPLES</h2>
<pre># The following lines are desirable for IPv4 capable hosts
127.0.0.1       localhost
# 127.0.1.1 is often used for the FQDN of the machine
127.0.1.1       thishost.example.org   thishost
192.168.1.10    foo.example.org        foo
192.168.1.13    bar.example.org        bar
146.82.138.7    master.debian.org      master
209.237.226.90  www.opensource.org
# The following lines are desirable for IPv6 capable hosts
::1             localhost ip6-localhost ip6-loopback
ff02::1         ip6-allnodes
ff02::2         ip6-allrouters
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-hostname/">hostname</a></b>(1), <b><a href="/docs/linux/man/3-resolver/">resolver</a></b>(3), <b>host.conf</b>(5), <b>resolv.conf</b>(5), <b><a href="/docs/linux/man/5-resolver/">resolver</a></b>(5), <b><a href="/docs/linux/man/7-hostname/">hostname</a></b>(7), <b><a href="/docs/linux/man/8-named/">named</a></b>(8)</p>
<p>Internet RFC 952</p>
