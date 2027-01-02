---
title: "sc_filterpolicy(1)"
name: "sc_filterpolicy"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_filterpolicy/"
description: "sc_filterpolicy – scamper driver to test systems for congruent filtering policy"
---

<p><code>sc_filterpolicy</code> – scamper driver to test systems for congruent filtering policy</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_filterpolicy</code></td> <td>[<code>-D</code>] [<code>-a</code> <var>input-file</var>] [<code>-l</code> <var>log-file</var>] [<code>-o</code> <var>output-file</var>] [<code>-O</code> <var>options</var>] [<code>-p</code> <var>scamper-port</var>] [<code>-t</code> <var>host-type</var>] [<code>-T</code> <var>test</var>] [<code>-U</code> <var>scamper-unix</var>]</td> </tr>
</table><table> <tr> <td><code>sc_filterpolicy</code></td> <td>[<code>-r</code> <var>data-file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_filterpolicy</code> utility provides the ability to connect to a running scamper(1) instance and use that instance to test systems for congruent filtering policy. The utility tests each system specified in the input file by probing for application reachability with ICMP, UDP, and TCP probes, using both IPv4 and IPv6 where applicable. Each system in the input file should have multiple IP addresses specified; the driver probes each IP address on each system one at a time to avoid causing the remote system to rate-limit responses. <code>sc_filterpolicy</code> obtains speed by probing systems in parallel, though it may appear to operate slowly because no progress is reported until all addresses belonging to a device have been tested one at a time.</p>
<p>The applications supported by <code>sc_filterpolicy</code> to test filtering policy are:</p>
<ul> <li><b>ICMP:</b> test responsiveness to ICMP echo request packets. We classify the IP address as responsive to ICMP echo requests if it sends an ICMP echo reply.</li> <li><b>NetBIOS:</b> test responsiveness to TCP SYN packets sent to port 139 (the NetBIOS port). We classify the IP address as responsive if it sends a SYN/ACK.</li> <li><b>MSSQL:</b> test responsiveness to TCP SYN packets sent to port 1433 (the Microsoft SQL server default port). We classify the IP address as responsive if it sends a SYN/ACK.</li> <li><b>FTP:</b> test responsiveness to TCP SYN packets sent to port 21 (the default port for FTP control connections). We classify the IP address as responsive if it sends a SYN/ACK.</li> <li><b>SSH:</b> test responsiveness to TCP SYN packets sent to port 22 (the default port for SSH). We classify the IP address as responsive if it sends a SYN/ACK.</li> <li><b>Telnet:</b> test responsiveness to TCP SYN packets sent to port 23 (the default port for telnet). We classify the IP address as responsive if it sends a SYN/ACK.</li> <li><b>MySQL:</b> test responsiveness to TCP SYN packets sent to port 3306 (the default port for MySQL). We classify the IP address as responsive if it sends a SYN/ACK.</li> <li><b>RDP:</b> test responsiveness to TCP SYN packets sent to port 3389 (the default port for RDP). We classify the IP address as responsive if it sends a SYN/ACK.</li> <li><b>HTTPS:</b> test responsiveness to TCP SYN packets sent to port 443 (the default port for HTTPS). We classify the IP address as responsive if it sends a SYN/ACK.</li> <li><b>SMB:</b> test responsiveness to TCP SYN packets sent to port 445 (the default port for SMB). We classify the IP address as responsive if it sends a SYN/ACK.</li> <li><b>HTTP:</b> test responsiveness to TCP SYN packets sent to port 80 (the default port for HTTP). We classify the IP address as responsive if it sends a SYN/ACK.</li> <li><b>BGP:</b> test responsiveness to TCP SYN packets sent to port 179 (the default port for BGP). We classify the IP address as responsive if it sends a SYN/ACK.</li> <li><b>NTP:</b> test responsiveness to UDP packets sent to port 123 (the default port for NTP) with an NTP version request payload. We classify the IP address as responsive if it sends a UDP response.</li> <li><b>DNS:</b> test responsiveness to UDP packets sent to port 53 (the default port for DNS) with a query for www.google.com. We classify the IP address as responsive if it sends a UDP response.</li> <li><b>SNMP:</b> test responsiveness to UDP packets sent to port 161 (the default port for SNMP) with a get for sysDescr via the public community using the SNMPv2c protocol. We classify the IP address as responsive if it sends a UDP response.</li> <li><b>VNC:</b> test responsiveness to TCP SYN packets sent to port 5900 (the default port for VNC). We classify the IP address as responsive if it sends a SYN/ACK.</li>
</ul>
<p>The options supported by <code>sc_filterpolicy</code> are as follows:</p>
<dl> 
<dt><code>-</code>?</dt> 
<dd>prints a list of command line options and a synopsis of each.</dd> 
<dt><code>-a</code> <var>input-file</var></dt> 
<dd>specifies the name of the input file which consists of a sequence of systems to test. See the examples section for input-file formatting examples.</dd> 
<dt><code>-D</code></dt> 
<dd>with this option set, <code>sc_filterpolicy</code> will detach and become a daemon.</dd> 
<dt><code>-l</code> <var>log-file</var></dt> 
<dd>specifies the name of a file to log progress output from <code>sc_filterpolicy</code> generated at run time.</dd> 
<dt><code>-o</code> <var>output-file</var></dt> 
<dd>specifies the name of the file to be written. The output file will use the warts(5) format.</dd> 
<dt><code>-O</code> <var>options</var></dt> 
<dd>allows the behavior of <code>sc_filterpolicy</code> to be further tailored. The current choices for this option are: <ul> <li><b>impatient:</b> order the systems found in the input-file so that those with the most addresses are probed first, so that probing will complete as fast as possible.</li> <li><b>incongruent:</b> only report systems which are inferred to have an incongruent filtering policy.</li> <li><b>trace:</b> probe the addresses found in the input-file using traceroute, rather than ping.</li> <li><b>tuples:</b> signals that the input-file is formatted as tuples, rather than rows. See the examples section for more information.</li> </ul> </dd> 
<dt><code>-p</code> <var>scamper-port</var></dt> 
<dd>specifies the port on the local host where scamper(1) is accepting control socket connections.</dd> 
<dt><code>-r</code> <var>data-file</var></dt> 
<dd>specifies the name of a previously collected filter policy data file, in warts(5) format, to read and analyse.</dd> 
<dt><code>-t</code> <var>probe-class</var></dt> 
<dd>specifies the class of probes to send for each IP address in the input file. The current choices for this option are: <ul> <li><b>router:</b> test ICMP, SSH, Telnet, HTTPS, HTTP, BGP, NTP, DNS, and SNMP.</li> <li><b>server:</b> test ICMP, FTP, SSH, Telnet, MySQL, RDP, HTTPS, SMB, HTTP, NTP, DNS, and SNMP.</li> <li><b>all:</b> test ICMP, NetBIOS, MSSQL, FTP, SSH, Telnet, MySQL, RDP, HTTPS, SMB, VNC, HTTP, BGP, NTP, DNS, and SNMP.</li> </ul> </dd> 
<dt><code>-T</code> <var>test</var></dt> 
<dd>specifies adjustments to the test schedule from the supported application types. Prefacing an application with + causes the application type to be added to the test schedule, and prefacing an application with - causes the application type to be removed from the test schedule.</dd> 
<dt><code>-U</code> <var>scamper-unix</var></dt> 
<dd>specifies the unix domain socket on the local host where scamper(1) is accepting control socket connections.</dd>
</dl> <h2>EXAMPLES</h2>
<p><code>sc_filterpolicy</code> requires a scamper(1) instance listening on a port or unix domain socket for commands in order to collect data:</p>

<pre>scamper -P 31337</pre>
<p>will start a scamper(1) instance listening on port 31337 on the loopback interface. To use <code>sc_filterpolicy</code> to test the filtering policy of a set of routers specified in a file named routers.txt and formatted as rows as follows:</p>

<pre>foo.example.com 192.0.2.1 2001:DB8::1
bar.example.com 192.0.2.2 2001:DB8::2</pre>
<p>the following command will test these routers for responsiveness to ICMP, SSH, Telnet, HTTPS, HTTP, BGP, NTP, DNS, and SNMP probes, recording raw data into example-routers.warts:</p>

<pre>sc_filterpolicy -p 31337 -a routers.txt -t router -o example-routers.warts</pre>
<p>Including the name of each device in the input file is optional.</p>
<p>The following command will only test the routers for responsiveness to SSH:</p>

<pre>sc_filterpolicy -p 31337 -a routers.txt -T +ssh -o example-ssh.warts</pre>
<p>To use <code>sc_filterpolicy</code> to test the filtering policy of a set of servers specified in a file named servers.txt and formatted as tuples as follows:</p>

<pre>db.example.com 192.0.2.3
db.example.com 2001::DB8::3
corp.example.com 192.0.2.4
corp.example.com 2001::DB8::4</pre>
<p>the following command will test these servers for responsiveness to ICMP, FTP, SSH, Telnet, MySQL, RDP, HTTPS, SMB, HTTP, NTP, DNS, and SNMP probes, recording raw data into example-servers.warts:</p>

<pre>sc_filterpolicy -p 31337 -a servers.txt -t server -o example-servers.warts -O tuples</pre>
<p>In an input file formatted as tuples, the name (or an identifier) for each device is mandatory, and is used to ensure only one probe is sent to any one device at a time, and to collate responses from different addresses to the same device for reporting.</p>
<p>Once raw data has been collected, <code>sc_filterpolicy</code> can be used to analyse the collected data. For the example-routers.warts file, the following command dumps a summary of the data collected for each router:</p>

<pre>sc_filterpolicy -r example-routers.warts

            :        T
            :        e  H
            :  I     l  T  H           S
            :  C  S  n  T  T  B  N  D  N
            :  M  S  e  P  T  G  T  N  M
            :  P  H  t  S  P  P  P  S  P
========================================
192.0.2.1   :  O  O        O        O  O
2001:DB8::1 :  O  O        O        O  O

192.0.2.2   :  O  X
2001:DB8::2 :  O  O
</pre>
<p>The first router is responsive (O) for ICMP, SSH, HTTP, DNS, and SNMP probes on all addresses. The second router is responsive (O) to ICMP probes on both addresses is unresponsive (X) to SSH on the IPv4 address, but is responsive (O) to SSH on the IPv6 address and possibly represents a filtering policy that is incongruent and requires attention. Note that the empty cells in the table represent a router that was unresponsive (X) to that protocol for all addresses tested; the cells are left empty to allow the user to focus on open and incongruent application services.</p>
<p>The command:</p>

<pre>sc_filterpolicy -O incongruent -r example-routers.warts</pre>
<p>will only show routers with an incongruent filtering policy.</p> <h2>SEE ALSO</h2>
<p><cite>J. Czyz, M. Luckie, M. Allman, and M. Bailey, Don't Forget to Lock the Back Door! A Characterization of IPv6 Network Security Policy, Proc. Network and Distributed Systems Security (NDSS) Conference 2016.</cite> scamper(1), sc_wartsdump(1), sc_warts2json(1), warts(5)</p> <h2>AUTHORS</h2>
<p><code>sc_filterpolicy</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt; and Jakub Czyz.</p>
