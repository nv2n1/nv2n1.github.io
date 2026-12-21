---
title: "services(5)"
name: "services"
section: "5"
letter: "s"
url: "/docs/linux/man/5-services/"
description: "services – Internet network services list"
---

<p>services – Internet network services list</p> <h2>DESCRIPTION</h2>
<p><b>services</b> is a plain ASCII file providing a mapping between human-friendly textual names for internet services, and their underlying assigned port numbers and protocol types. Every networking program should look into this file to get the port number (and protocol) for its service. The C library routines <b><a href="/docs/linux/man/3-getservent/">getservent</a></b>(3), <b><a href="/docs/linux/man/3-getservbyname/">getservbyname</a></b>(3), <b><a href="/docs/linux/man/3-getservbyport/">getservbyport</a></b>(3), <b><a href="/docs/linux/man/3-setservent/">setservent</a></b>(3), and <b><a href="/docs/linux/man/3-endservent/">endservent</a></b>(3) support querying this file from programs.</p>
<p>Port numbers are assigned by the IANA (Internet Assigned Numbers Authority), and their current policy is to assign both TCP and UDP protocols when assigning a port number. Therefore, most entries will have two entries, even for TCP-only services.</p>
<p>Port numbers below 1024 (so-called &quot;low numbered&quot; ports) can be bound to only by root (see <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7), and <b><a href="/docs/linux/man/7-udp/">udp</a></b>(7)). This is so clients connecting to low numbered ports can trust that the service running on the port is the standard implementation, and not a rogue service run by a user of the machine. Well-known port numbers specified by the IANA are normally located in this root-only space.</p>
<p>The presence of an entry for a service in the <b>services</b> file does not necessarily mean that the service is currently running on the machine. See <b>inetd.conf</b>(5) for the configuration of Internet services offered. Note that not all networking services are started by <b>inetd</b>(8), and so won't appear in <b>inetd.conf</b>(5). In particular, news (NNTP) and mail (SMTP) servers are often initialized from the system boot scripts.</p>
<p>The location of the <b>services</b> file is defined by <b>_PATH_SERVICES</b> in <i>&lt;netdb.h&gt;</i>. This is usually set to <i>/etc/services</i>.</p>
<p>Each line describes one service, and is of the form:</p>
<dl> 
 
<dd><i>service-name   port</i><b>/</b><i>protocol   </i>[<i>aliases ...</i>]</dd>
</dl>
<dl> 
<dt>where:</dt> 
 
<dt><i>service-name</i></dt> 
<dd>is the friendly name the service is known by and looked up under. It is case sensitive. Often, the client program is named after the <i>service-name</i>.</dd> 
<dt><i>port</i></dt> 
<dd>is the port number (in decimal) to use for this service.</dd> 
<dt><i>protocol</i></dt> 
<dd>is the type of protocol to be used. This field should match an entry in the <b><a href="/docs/linux/man/5-protocols/">protocols</a></b>(5) file. Typical values include <b>tcp</b> and <b>udp</b>.</dd> 
<dt><i>aliases</i></dt> 
<dd>is an optional space or tab separated list of other names for this service. Again, the names are case sensitive.</dd>
</dl>
<p>Either spaces or tabs may be used to separate the fields.</p>
<p>Comments are started by the hash sign (#) and continue until the end of the line. Blank lines are skipped.</p>
<p>The <i>service-name</i> should begin in the first column of the file, since leading spaces are not stripped. <i>service-names</i> can be any printable characters excluding space and tab. However, a conservative choice of characters should be used to minimize compatibility problems. For example, a-z, 0-9, and hyphen (-) would seem a sensible choice.</p>
<p>Lines not matching this format should not be present in the file. (Currently, they are silently skipped by <b><a href="/docs/linux/man/3-getservent/">getservent</a></b>(3), <b><a href="/docs/linux/man/3-getservbyname/">getservbyname</a></b>(3), and <b><a href="/docs/linux/man/3-getservbyport/">getservbyport</a></b>(3). However, this behavior should not be relied on.)</p>
<p>This file might be distributed over a network using a network-wide naming service like Yellow Pages/NIS or BIND/Hesiod.</p>
<p>A sample <b>services</b> file might look like this:</p>

<pre>netstat         15/tcp
qotd            17/tcp          quote
msp             18/tcp          # message send protocol
msp             18/udp          # message send protocol
chargen         19/tcp          ttytst source
chargen         19/udp          ttytst source
ftp             21/tcp
# 22 - unassigned
telnet          23/tcp
</pre><h2>FILES</h2>
<dl> 
<dt><i>/etc/services</i></dt> 
<dd>The Internet network services list</dd> 
<dt><i>&lt;netdb.h&gt;</i></dt> 
<dd>Definition of <b>_PATH_SERVICES</b></dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-listen/">listen</a></b>(2), <b><a href="/docs/linux/man/3-endservent/">endservent</a></b>(3), <b><a href="/docs/linux/man/3-getservbyname/">getservbyname</a></b>(3), <b><a href="/docs/linux/man/3-getservbyport/">getservbyport</a></b>(3), <b><a href="/docs/linux/man/3-getservent/">getservent</a></b>(3), <b><a href="/docs/linux/man/3-setservent/">setservent</a></b>(3), <b>inetd.conf</b>(5), <b><a href="/docs/linux/man/5-protocols/">protocols</a></b>(5), <b>inetd</b>(8)</p>
<p>Assigned Numbers RFC, most recently RFC 1700, (AKA STD0002).</p>
