---
title: "dsniff(8)"
name: "dsniff"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dsniff/"
description: "dsniff – password sniffer"
---

<p>dsniff – password sniffer</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>dsniff [-v] [-c] [-a] [-d] [-m] [-D] [-N] [-P] [-i interface | -p pcapfile] [-s snaplen] [-M magics] [-f services] [-t trigger[,...]] [-r|-w savefile] [expression]</p><h2>DESCRIPTION</h2><p><b>dsniff</b> is a password sniffer which handles FTP, Telnet, SMTP, HTTP, POP, poppass, NNTP, IMAP, SNMP, LDAP, Rlogin, RIP, OSPF, PPTP MS-CHAP, NFS, VRRP, YP/NIS, SOCKS, X11, CVS, IRC, AIM, ICQ, Napster, PostgreSQL, Meeting Maker, Citrix ICA, Symantec pcAnywhere, NAI Sniffer, Microsoft SMB, Oracle SQL*Net, Sybase and Microsoft SQL protocols.</p>
<p><b>dsniff</b> automatically detects and minimally parses each application protocol, only saving the interesting bits, and uses Berkeley DB as its output file format, only logging unique authentication attempts. Full TCP/IP reassembly is provided by libnids(3).</p>
<p>I wrote <b>dsniff</b> with honest intentions - to audit my own network, and to demonstrate the insecurity of cleartext network protocols. Please do not abuse this software.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Perform half-duplex TCP stream reassembly, to handle asymmetrically routed traffic (such as when using <a href="/docs/linux/man/8-arpspoof/">arpspoof</a>(8) to intercept client traffic bound for the local gateway).</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose. Show banners.</dd> 
<dt><b>-a</b></dt> 
<dd>Show all results. Otherwise dsniff tries not to show to many duplicates.</dd> 
<dt><b>-d</b></dt> 
<dd>Enable debugging mode.</dd> 
<dt><b>-m</b></dt> 
<dd>Force protocol detection/DPI also on known services. For example, -m will detect SSH _and_ HTTPS on port 443.</dd> 
<dt><b>-N</b></dt> 
<dd>Resolve IP addresses to hostnames.</dd> 
<dt><b>-P</b></dt> 
<dd>Enable promisc mode.</dd> 
<dt><b>-C</b></dt> 
<dd>Force color output even if not a tty.</dd> 
<dt><b>-D</b></dt> 
<dd>Disable DPI. Only decode known services (DPI is enabled by default on unknown ports).</dd> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Specify the interface to listen on.</dd> 
<dt><b>-p </b><i>pcapfile</i></dt> 
<dd>Rather than processing the contents of packets observed upon the network process the given PCAP capture file.</dd> 
<dt><b>-s </b><i>snaplen</i></dt> 
<dd>Analyze at most the first <i>snaplen</i> bytes of each TCP connection, rather than the default of 1024.</dd> 
<dt><b>-f </b><i>services</i></dt> 
<dd>Load triggers from a <i>services</i> file. Default is to use internal.</dd> 
<dt><b>-M </b><i>magicfile</i></dt> 
<dd>Load <i>magics</i> from file. Default is to use internal. Can not be used with <i>-t</i>.</dd> 
<dt><b>-t </b><i>trigger</i>[,...]</dt> 
<dd>Load triggers from a comma-separated list, specified as <i>port</i>/<i>proto</i>=<i>service</i> (e.g. 80/tcp=http).</dd> 
<dt><b>-r </b><i>savefile</i></dt> 
<dd>Read sniffed sessions from a <i>savefile</i> created with the <b>-w</b> option.</dd> 
<dt><b>-w </b><i>file</i></dt> 
<dd>Write sniffed sessions to <i>savefile</i> rather than parsing and printing them out.</dd> 
<dt><i>expression</i></dt> 
<dd>Specify a <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8) filter expression to select traffic to sniff.</dd>
</dl>
<p>On a hangup signal <b>dsniff</b> will dump its current trigger table to <i>dsniff.services</i>.</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/dsniff/dsniff.services</i></dt> 
<dd>Default trigger table</dd> 
<dt><i>/usr/share/dsniff/dsniff.magic</i></dt> 
<dd>Network protocol magic</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-arpspoof/">arpspoof</a>(8), libnids(3), <a href="/docs/linux/man/5-services/">services</a>(5), <a href="/docs/linux/man/5-magic/">magic</a>(5)</p> <h2>AUTHOR</h2>
<pre>Dug Song &lt;dugsong@monkey.org&gt;</pre> <h2>BUGS</h2>
<p><b>dsniff</b>'s automatic protocol detection feature is based on the classic <a href="/docs/linux/man/1-file/">file</a>(1) command by Ian Darwin, and shares its historical limitations and bugs.</p>
