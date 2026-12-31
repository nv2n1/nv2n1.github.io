---
title: "astraceroute(8)"
name: "astraceroute"
section: "8"
letter: "a"
url: "/docs/linux/man/8-astraceroute/"
description: "astraceroute – autonomous system trace route utility"
---

<p>astraceroute – autonomous system trace route utility</p> <h2>SYNOPSIS</h2>
<pre><code>astraceroute [options]</code></pre><h2>DESCRIPTION</h2>
<p>astraceroute is a small utility to retrieve path information in a traceroute like way, but with additional geographical location information. It tracks the route of a packet from the local host to the remote host by successively increasing the IP's TTL field, starting from 1, in the hope that each intermediate node will send an ICMP TIME_EXCEEDED notification back to the local host when the TTL value is decremented to 0.</p>
<p>astraceroute supports IPv4 and IPv6 queries and will display country and city information, if available, the AS number the hop belongs to, and its ISP name. astraceroute also displays timing information and reverse DNS data.</p>
<p>Due to astraceroute's configurability, it is also possible to gather some more useful information about the hop regarding what it does and does not allow to pass through. This is done by using clear text strings for probing DPIs or ``great firewalls'' to determine if they will filter out blocked critical keywords. This tool might be a good start for further in-depth analysis of such systems.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-H &lt;host&gt;, --host &lt;host&gt;</b></dt> 
<dd>Hostname or IPv4 or IPv6 address of the remote host where the AS route should be traced to. In the case of an IPv6 address or host, option <b>-6</b> must be used. IPv4 is the default.</dd> 
<dt><b>-p &lt;port&gt;, --port &lt;port&gt;</b></dt> 
<dd>TCP port for the remote host to use. If not specified, the default port used is 80.</dd> 
<dt><b>-i &lt;device&gt;, -d &lt;device&gt;, --dev &lt;device&gt;</b></dt> 
<dd>Networking device to start the trace route from, e.g. eth0, wlan0.</dd> 
<dt><b>-b &lt;IP&gt;, --bind &lt;IP&gt;</b></dt> 
<dd>IP address to bind to other than the network device's address. You must specify <b>-6</b> for an IPv6 address.</dd> 
<dt><b>-f &lt;ttl&gt;, --init-ttl &lt;ttl&gt;</b></dt> 
<dd>Initial TTL value to be used. This option might be useful if you are not interested in the first n hops, but only the following ones. The default initial TTL value is 1.</dd> 
<dt><b>-m &lt;ttl&gt;, --max-ttl &lt;ttl&gt;</b></dt> 
<dd>Maximum TTL value to be used. If not otherwise specified, the maximum TTL value is 30. Thus, after this has been reached astraceroute exits.</dd> 
<dt><b>-q &lt;num&gt;, --num-probes &lt;num&gt;</b></dt> 
<dd>Specifies the number of queries to be done on a particular hop. The default is 2 query requests.</dd> 
<dt><b>-x &lt;sec&gt;, --timeout &lt;sec&gt;</b></dt> 
<dd>Tells astraceroute the probe response timeout in seconds, in other words the maximum time astraceroute must wait for an ICMP response from the current hop. The default is 3 seconds.</dd> 
<dt><b>-X &lt;string&gt;, --payload &lt;string&gt;</b></dt> 
<dd>Places an ASCII cleartext string into the packet payload. Cleartext that contains whitespace must be put into quotes (e.g.: &quot;censor me&quot;).</dd> 
<dt><b>-l &lt;len&gt;, --totlen &lt;len&gt;</b></dt> 
<dd>Specifies the total length of the packet. Payload that does not have a cleartext string in it is padded with random garbage.</dd> 
<dt><b>-4, --ipv4</b></dt> 
<dd>Use IPv4 only requests. This is the default.</dd> 
<dt><b>-6, --ipv6</b></dt> 
<dd>Use IPv6 only requests. This must be used when passing an IPv6 host as an argument.</dd> 
<dt><b>-n, --numeric</b></dt> 
<dd>Tells astraceroute to not perform reverse DNS lookup for hop replies. The reverse option is <b>-N</b>.</dd> 
<dt><b>-u, --update</b></dt> 
<dd>The built-in geo-database update mechanism will be invoked to get Maxmind's latest version. To configure search locations for databases, the file /etc/netsniff-ng/geoip.conf contains possible addresses. Thus, to save bandwidth or for mirroring Maxmind's databases (to bypass their traffic limit policy), different hosts or IP addresses can be placed into geoip.conf, separated by a newline.</dd> 
<dt><b>-L, --latitude</b></dt> 
<dd>Also show latitude and longitude of hops.</dd> 
<dt><b>-N, --dns</b></dt> 
<dd>Tells astraceroute to perform reverse DNS lookup for hop replies. The reverse option is <b>-n</b>.</dd> 
<dt><b>-S, --syn</b></dt> 
<dd>Use TCP's SYN flag for the request.</dd> 
<dt><b>-A, --ack</b></dt> 
<dd>Use TCP's ACK flag for the request.</dd> 
<dt><b>-F, --fin</b></dt> 
<dd>Use TCP's FIN flag for the request.</dd> 
<dt><b>-P, --psh</b></dt> 
<dd>Use TCP's PSH flag for the request.</dd> 
<dt><b>-U, --urg</b></dt> 
<dd>Use TCP's URG flag for the request.</dd> 
<dt><b>-R, --rst</b></dt> 
<dd>Use TCP's RST flag for the request.</dd> 
<dt><b>-E, --ecn-syn</b></dt> 
<dd>Use TCP's ECN flag for the request.</dd> 
<dt><b>-t &lt;tos&gt;, --tos &lt;tos&gt;</b></dt> 
<dd>Explicitly specify IP's TOS.</dd> 
<dt><b>-G, --nofrag</b></dt> 
<dd>Set IP's no fragmentation flag.</dd> 
<dt><b>-Z, --show-packet</b></dt> 
<dd>Show and dissect the returned packet.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version information and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show user help and exit.</dd>
</dl> <h2>USAGE EXAMPLE</h2>
<dl> 
<dt><b>astraceroute -i eth0 -N -S -H netsniff-ng.org</b></dt> 
<dd>This sends out a TCP SYN probe via the ''eth0'' networking device to the remote IPv4 host netsniff-ng.org. This request is most likely to pass. Also, tell astraceroute to perform reverse DNS lookups for each hop.</dd> 
<dt><b>astraceroute -6 -i eth0 -S -E -N -H www.6bone.net</b></dt> 
<dd>In this example, a TCP SYN/ECN probe for the IPv6 host www.6bone.net is being performed. Also in this case, the ''eth0'' device is being used as well as a reverse DNS lookup for each hop.</dd> 
<dt><b>astraceroute -i eth0 -N -F -H netsniff-ng.org</b></dt> 
<dd>Here, we send out a TCP FIN probe to the remote host netsniff-ng.org. Again, on each hop a reverse DNS lookup is being done and the queries are transmitted from ''eth0''. IPv4 is used.</dd> 
<dt><b>astraceroute -i eth0 -N -FPU -H netsniff-ng.org</b></dt> 
<dd>As in most other examples, we perform a trace route to IPv4 host netsniff-ng.org and do a TCP Xmas probe this time.</dd> 
<dt><b>astraceroute -i eth0 -N -H netsniff-ng.org -X censor-me -Z</b></dt> 
<dd>In this example, we have a Null probe to the remote host netsniff-ng.org, port 80 (default) and this time, we append the cleartext string &quot;censor-me&quot; into the packet payload to test if a firewall or DPI will let this string pass. Such a trace could be done once without and once with a blocked string to gather possible information about censorship.</dd>
</dl> <h2>NOTE</h2>
<p>If a TCP-based probe fails after a number of retries, astraceroute will automatically fall back to ICMP-based probes to pass through firewalls and routers used in load balancing for example.</p>
<p>To gather more information about astraceroute's displayed AS numbers, see e.g.: http://bgp.he.net/AS&lt;number&gt;.</p> <h2>BUGS</h2>
<p>The geographical locations are estimated with the help of Maxmind's GeoIP database and can differ from the real physical location. To decrease the possible errors, update the database regularly using astraceroute's <b>--update</b> option.</p>
<p>At some point in time, we need a similar approach to gather more reliable path information such as in the paris-traceroute tool.</p>
<p>Due to the generic nature of astraceroute, it currently has a built-in mechanism to stop the trace after a fixed number of hops, since the configurable TCP flags can have anything included. It is possible to decrease this number of course. In the future, if a SYN probe is sent out, there should be a listener so that we can stop the trace if we detect a handshake in progress.</p> <h2>LEGAL</h2>
<p>astraceroute is licensed under the GNU GPL version 2.0.</p> <h2>HISTORY</h2>
<p><b>astraceroute</b> was originally written for the netsniff-ng toolkit by Daniel Borkmann. It is currently maintained by Tobias Klauser &lt;tklauser@distanz.ch&gt; and Daniel Borkmann &lt;dborkma@tik.ee.ethz.ch&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-netsniff-ng/">netsniff-ng</a></b>(8), <b><a href="/docs/linux/man/8-trafgen/">trafgen</a></b>(8), <b>mausezahn</b>(8), <b><a href="/docs/linux/man/8-ifpps/">ifpps</a></b>(8), <b><a href="/docs/linux/man/8-bpfc/">bpfc</a></b>(8), <b>flowtop</b>(8), <b>curvetun</b>(8)</p> <h2>AUTHOR</h2>
<p>Manpage was written by Daniel Borkmann.</p> <h2>COLOPHON</h2>
<p>This page is part of the Linux netsniff-ng toolkit project. A description of the project, and information about reporting bugs, can be found at http://netsniff-ng.org/.</p>
