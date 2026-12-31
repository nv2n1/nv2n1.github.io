---
title: "ipv6logstats(8)"
name: "ipv6logstats"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipv6logstats/"
description: "ipv6logstats – Takes http log data from stdin and print a statistics table on output"
---

<p>ipv6logstats - Takes http log data from stdin and print a statistics table on output</p> <h2>SYNOPSIS</h2>
<pre><code>cat /var/log/httpd/access_log | ipv6logstats [OPTIONS]</code></pre><h2>SYNTAX</h2>
<p>ipv6logstats [logfile]</p> <h2>DESCRIPTION</h2>
<p>Takes web server log data (or any other data which has IPv4/v6 address in first column) from stdin and print statistics table/list (depending on option) to stdout</p> <h2>OPTIONS</h2>
<p>General options:</p>
<dl> 
<dt><b>[-d|--debug </b><i>DEBUGVALUE</i><b>]</b></dt> 
<dd>debug value (bitwise like) can also be set by IPV6CALC_DEBUG environment value</dd> 
<dt><b>[-v|--version [-v [-v]]]</b></dt> 
<dd>version information (2 optional detail levels)</dd> 
<dt><b>[-v|--version -h]</b></dt> 
<dd>explanation of feature tokens</dd> 
<dt><b>[-V|--verbose]</b></dt> 
<dd>be more verbose</dd> 
<dt><b>[-h|--help|-?]</b></dt> 
<dd>this online help</dd> 
<dt><b>[-q|--quiet]</b></dt> 
<dd>be more quiet</dd>
</dl>
<p>External database options (depending on compiled-in suppport):</p>
<dl> 
<dt><b>[--db-ip2location-disable]</b></dt> 
<dd>IP2Location support disabled</dd> 
<dt><b>[--db-ip2location-dir</b> <i>DIRECTORY</i><b>]</b></dt> 
<dd>IP2Location database directory (default: /usr/share/IP2Location)</dd> 
<dt><b>[--db-geoip-disable]</b></dt> 
<dd>GeoIP support disabled</dd> 
<dt><b>[--db-geoip-dir</b> <i>DIRECTORY</i><b>]</b></dt> 
<dd>GeoIP database directory (default: /usr/share/GeoIP)</dd>
</dl>
<p>Special options:</p>
<dl> 
<dt><b>[-u|--unknown]</b></dt> 
<dd>print unknown IP addresses to stderr</dd> 
<dt><b>[-c|--columns]</b></dt> 
<dd>print statistics in columns (1)</dd> 
<dt><b>[-N|--column-numbers]</b></dt> 
<dd>print column numbers</dd> 
<dt><b>[-n|--noheader]</b></dt> 
<dd>don't print header in columns mode (1)</dd> 
<dt><b>[-o|--onlyheader]</b></dt> 
<dd>print only header in columns mode (1)</dd> 
<dt><b>[-p|--prefix</b> <i>TOKEN</i><b>]</b></dt> 
<dd>print token as prefix (1)</dd> 
<dt><b>[-s|--simple]</b></dt> 
<dd>disable extended statistic (CountryCode/ASN) <br/> (1) unsupported for CountryCode &amp; ASN statistics   </dd>
</dl> <h2>EXAMPLES</h2>
<p>Column mode:</p>
<p>echo &quot;2001:a60:1400:1201:221:70ff:fe01:2345&quot; | ./ipv6logstats -c -q</p>
<pre>ALL IPv4 IPv6 UNKNOWN IPv4/APNIC IPv4/ARIN IPv4/RIPE IPv4/LACNIC IPv4/AFRINIC IPv4/UNKNOWN IPv6/6bone IPv6/IANA IPv6/APNIC IPv6/ARIN IPv6/RIPE IPv6/LACNIC IPv6/AFRINIC IPv6/RESERVED IPv6/UNKNOWN IPv6/6to4/IANA IPv6/6to4/APNIC IPv6/6to4/ARIN IPv6/6to4/RIPE IPv6/6to4/LACNIC IPv6/6to4/AFRINIC IPv6/6to4/RESERVED IPv6/6to4/UNKNOWN IPv6/Teredo/IANA IPv6/Teredo/APNIC IPv6/Teredo/ARIN IPv6/Teredo/RIPE IPv6/Teredo/LACNIC IPv6/Teredo/AFRINIC IPv6/Teredo/RESERVED IPv6/Teredo/UNKNOWN IPv6/NAT64/IANA IPv6/NAT64/APNIC IPv6/NAT64/ARIN IPv6/NAT64/RIPE IPv6/NAT64/LACNIC IPv6/NAT64/AFRINIC IPv6/NAT64/RESERVED IPv6/NAT64/UNKNOWN IPv6/IID/Global IPv6/IID/Random IPv6/IID/Manual IPv6/IID/ISATAP IPv6/IID/Unknown #Version(4.0)
 
1 0 1 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 #4.0</pre>
<pre>Row mode:
echo &quot;2001:a60:1400:1201:221:70ff:fe01:2345&quot; | ./ipv6logstats -q 
*Version             4.0
*DateTime: 2014:07:23 19:59:56+0000 GMT
*UnixTime: 1406145596
ALL                  1
IPv4                 0
IPv6                 1
IPv6/RIPE            1
IPv6/IID/Global      1
*3*CC-code-proto/DE/ALL   1
*3*CC-code-proto/DE/IPv4  0
*3*CC-code-proto/DE/IPv6  1
*3*CC-code-proto-list/DE  1 0 1
*3*CC-proto-code/ALL/DE   1
*3*CC-proto-code/IPv6/DE  1
*3*CC-proto-code-list/ALL  1 0 1
*3*AS-num-proto/8767/ALL   1
*3*AS-num-proto/8767/IPv4  0
*3*AS-num-proto/8767/IPv6  1
*3*AS-num-proto-list/8767  1 0 1
*3*AS-proto-num/ALL/8767   1
*3*AS-proto-num/IPv6/8767  1
*3*AS-proto-num-list/ALL  1 0 1</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ipv6calc/">ipv6calc</a>(8)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs via GitHub: <a href="https://github.com/pbiering/ipv6calc/issues"> <br/> https://github.com/pbiering/ipv6calc/issues</a></p>
<p>Homepage: <a href="http://www.deepspace6.net/projects/ipv6calc.html">http://www.deepspace6.net/projects/ipv6calc.html</a></p> <h2>COPYRIGHT</h2>
<p>GPLv2</p> <h2>AUTHORS</h2>
<p>Peter Bieringer &lt;pb@bieringer.de&gt;</p>
