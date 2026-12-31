---

title: "nfdump(1)"
name: "nfdump"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfdump/"
description: "nfdump – flow display and analysis program"
---

<p><code>nfdump</code> – flow display and analysis program</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>nfdump</code></td> <td><code>-r</code> <var>flowpath</var> [<code>-w</code> <var>outfile</var>] [<code>-f</code> <var>filterfile</var>] [<code>-C</code> <var>config</var>] [<code>-R</code> <var>filelist</var>] [<code>-M</code> <var>dirlist</var>] [<code>-O</code> <var>order</var>] [<code>-t</code> <var>timewin</var>] [<code>-c</code> <var>num</var>] [<code>-a</code>] [<code>-A</code> <var>aggregation</var>] [<code>-b</code>] [<code>-B</code>] [<code>-I</code>] [<code>-D</code> <var>nameserver</var>] [<code>-G</code> <var>geoDB</var>] [<code>-H</code> <var>torDB</var>] [<code>-s</code> <var>statistic</var>] [<code>-n</code> <var>num</var>] [<code>-o</code> <var>format</var>] [<code>-6</code>] [<code>-q</code>] [<code>-N</code>] [<code>-i</code> <var>ident</var>] [<code>-v</code> <var>flowfile</var>] [<code>-E</code> <var>flowfile</var>] [<code>-x</code> <var>flowfile</var>] [<code>-W</code> <var>workers</var>] [<code>-z=&lt;compress&gt;</code>] [<code>-J</code> <var>compress</var>] [<code>-X</code>] [<code>-Z</code>] [<code>-T</code>] [<code>-V</code>] [<code>-h</code>] [filter]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>nfdump</code> reads the flow data from one or more binary files, created by any nfdump collector <var>nfcapd, nfpcapd</var> and <var>sfcapd</var>. It processes and lists the flows in many different output formats and can create a wide range of statistics.</p>
<p><code>nfdump</code> has a very powerful flow filter to process flows. The filter syntax is very similar to tcpdump, but adapted and extended for flow filtering. A flow filter may also contain arrays of many thousand IP addresses etc. to search for specific records.</p>
<p><code>nfdump</code> can aggreagte flows according to a user defined number of elements. This masks certain elements and allows to sum up flow records matching the same values.</p>
<p>The combination of flow filtering and aggregation as input for any flow statistics allows complex flow processing. Pre-filtered and aggregated flow data may also be written back into a binary flow file, which again may be processed with <code>nfdump</code></p>
<p><code>nfdump</code> can enrich the listing of flows with geo location information and AS information, unless AS information is already available in the flow records. IP addresses can be tagged with a two letter country code, or with a longer location label containing the geographic region, country and city. The geo location and AS information is retrieved from the optional <var>geoDB</var> database, created by the <var>geolookup</var> program from the nfdump tools. <var>geolookup</var> uses the <var>Maxmind</var> database <var>GeoDB</var> or <var>GeoLite2</var> to create a binary lookup database for <code>nfdump</code> Please check the <var>geolooup(1)</var> man page for more details.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-r</code> <var>flowpath</var></dt> 
<dd>Reads flow records from this path. <var>flowpath</var> may be a single file, or a directory containing any number of flow files or sub directories. All files are processed in the order, as listed by the OS.</dd> 
<dt><code>-w</code> <var>outfile</var></dt> 
<dd>Writes all processed records into <var>outfile</var> instead of printing. The <var>flowfile</var> is a binary flow file and may be processed again with <code>nfdump</code> This can be useful to limit flows according to a flow filter and/or specific flow aggregation.</dd> 
<dt><code>-f</code> <var>filterfile</var></dt> 
<dd>Reads the flow filter from <var>filterfile.</var> This can be useful for very long or structured filters, with comments and long lists. <var>Note:</var> Any filter specified directly on the command line takes precedence over the <var>filterfile.</var></dd> 
<dt><code>-C</code> <var>config</var></dt> 
<dd>Read more options from file <var>config.</var> <code>nfdump</code> tries to read by default <var>%prefix/etc/nfdump.conf.</var> This may be overwritten by the environment variable <var>NFCONF</var> which again may be overwritten by this option <code>-C.</code> In order to prevent reading any config file, even if it would exist set <code>-C</code> <b>none.</b> A config file is not required, but may be handy for often used output formats etc.</dd> 
<dt><code>-O</code> <var>order</var></dt> 
<dd>Sets an output order for records to be printed as text output. This order applies after all records processing, such as filtering, and aggregation and before printing. <dl> 
<dt><code>flows</code></dt> 
<dd>Sort according to the number of flows</dd> 
<dt><code>packets</code></dt> 
<dd>Sort according to (in)packets</dd> 
<dt><code>ipkg</code></dt> 
<dd>Same as packets</dd> 
<dt><code>opkg</code></dt> 
<dd>Sort according to output packets</dd> 
<dt><code>bytes</code></dt> 
<dd>Sort according to (in)bytes</dd> 
<dt><code>ibyte</code></dt> 
<dd>Same as bytes</dd> 
<dt><code>obyte</code></dt> 
<dd>Sort according to output bytes</dd> 
<dt><code>pps</code></dt> 
<dd>Sort according to (in)packets per second</dd> 
<dt><code>ipps</code></dt> 
<dd>Same as ipps</dd> 
<dt><code>opps</code></dt> 
<dd>Sort according to out packets per second</dd> 
<dt><code>bps</code></dt> 
<dd>Sort according to (in)bytes per second</dd> 
<dt><code>ibps</code></dt> 
<dd>Same as bps</dd> 
<dt><code>obps</code></dt> 
<dd>Sort according to output bytes per second</dd> 
<dt><code>bpp</code></dt> 
<dd>Sort according to (in)bytes per packet</dd> 
<dt><code>ibpp</code></dt> 
<dd>Same as bpp</dd> 
<dt><code>obpp</code></dt> 
<dd>Sort according to output packets</dd> 
<dt><code>tstart</code></dt> 
<dd>Sort according to start time of flow - former -m</dd> 
<dt><code>tend</code></dt> 
<dd>Sort according to end time of flows</dd> 
<dt><code>duration</code></dt> 
<dd>Sort according to duration of flows</dd> </dl> </dd> 
<dt><code>-t</code> <var>timewin</var></dt> 
<dd>Set time window to process flows. This option is considered legacy and may be replaced with a <var>filter</var> primitive in future releases. The time window is specified as: YYYY/MM/dd.hh:mm:ss[-YYYY/MM/dd.hh:mm:ss]. Any parts of the time spec may be omitted e.g YYYY/MM/dd expands to YYYY/MM/dd.00:00:00-infinity and processes all flow from a given day onwards.</dd> 
<dt><code>-c</code> <var>num</var></dt> 
<dd>Limit the number of records to be processed to the first <var>num</var> records, which passwd the <var>filter.</var></dd> 
<dt><code>-a</code></dt> 
<dd>Aggregate flow records. The default aggregation is done at connection level by taking the 5-tuple <var>protocol, srcip, dstip, srcport</var> and <var>dstport.</var> This way of aggregation may be overwritten by option <code>-A</code></dd> 
<dt><code>-A</code> <var>aggregation</var></dt> 
<dd>Sets the list of elements in a flow record to be aggregated. <var>aggregation</var> is a ',' separated list of any number of v9/ipfix elements. The following elements are accepted: <dl> 
<dt><code>proto</code></dt> 
<dd>IP protocol</dd> 
<dt><code>srcip</code></dt> 
<dd>Source IP address</dd> 
<dt><code>dstip</code></dt> 
<dd>Destination IP address</dd> 
<dt><code>srcip4/net</code></dt> 
<dd>IPv4 source IP address with applied netmask</dd> 
<dt><code>srcip6/net</code></dt> 
<dd>IPv6 source IP address with applied netmask</dd> 
<dt><code>dstip4/net</code></dt> 
<dd>IPv4 destination IP address with applied netmask</dd> 
<dt><code>dstip6/net</code></dt> 
<dd>IPv6 destination IP address with applied netmask</dd> 
<dt><code>srcnet</code></dt> 
<dd>Apply netmask srcmask in netflow record for source IP</dd> 
<dt><code>dstnet</code></dt> 
<dd>Apply netmask dstmask in netflow record for dest IP</dd> 
<dt><code>srcport</code></dt> 
<dd>Source port</dd> 
<dt><code>dstport</code></dt> 
<dd>Destination port</dd> 
<dt><code>srcmask</code></dt> 
<dd>Source mask</dd> 
<dt><code>dstmask</code></dt> 
<dd>Destination mask</dd> 
<dt><code>srcvlan</code></dt> 
<dd>Source vlan label</dd> 
<dt><code>dstvlan</code></dt> 
<dd>Destination vlan label</dd> 
<dt><code>srcas</code></dt> 
<dd>Source AS number</dd> 
<dt><code>dstas</code></dt> 
<dd>Destination AS number</dd> 
<dt><code>nextas</code></dt> 
<dd>BGP Next AS</dd> 
<dt><code>prevas</code></dt> 
<dd>BGP Previous AS</dd> 
<dt><code>inif</code></dt> 
<dd>SNMP input interface number</dd> 
<dt><code>outif</code></dt> 
<dd>SNMP output interface number</dd> 
<dt><code>next</code></dt> 
<dd>IP next hop</dd> 
<dt><code>bgpnext</code></dt> 
<dd>BGP next hop</dd> 
<dt><code>insrcmac</code></dt> 
<dd>In source MAC address</dd> 
<dt><code>outdstmac</code></dt> 
<dd>out destination MAC address</dd> 
<dt><code>indstmac</code></dt> 
<dd>In destination MAC address</dd> 
<dt><code>outsrcmac</code></dt> 
<dd>Out source MAC address</dd> 
<dt><code>tos</code></dt> 
<dd>Source type of service</dd> 
<dt><code>srctos</code></dt> 
<dd>Source type of Service</dd> 
<dt><code>dsttos</code></dt> 
<dd>Destination type of Service</dd> 
<dt><code>mpls1</code></dt> 
<dd>MPLS label 1</dd> 
<dt><code>mpls2</code></dt> 
<dd>MPLS label 2</dd> 
<dt><code>mpls3</code></dt> 
<dd>MPLS label 3</dd> 
<dt><code>mpls4</code></dt> 
<dd>MPLS label 4</dd> 
<dt><code>mpls5</code></dt> 
<dd>MPLS label 5</dd> 
<dt><code>mpls6</code></dt> 
<dd>MPLS label 6</dd> 
<dt><code>mpls7</code></dt> 
<dd>MPLS label 7</dd> 
<dt><code>mpls8</code></dt> 
<dd>MPLS label 8</dd> 
<dt><code>mpls9</code></dt> 
<dd>MPLS label 9</dd> 
<dt><code>mpls10</code></dt> 
<dd>MPLS label 10</dd> 
<dt><code>router</code></dt> 
<dd>IP address of exporting router</dd> 
<dt><code>odid</code></dt> 
<dd>observation domain ID</dd> 
<dt><code>opid</code></dt> 
<dd>observation point ID</dd> 
<dt><code>xsrcip</code></dt> 
<dd>X-late source IP address, if compiled with NSEL support</dd> 
<dt><code>xdstip</code></dt> 
<dd>X-late destination IP address, if compiled with NSEL support</dd> 
<dt><code>xsrcport</code></dt> 
<dd>X-late source port, if compiled with NSEL support</dd> 
<dt><code>xdstport</code></dt> 
<dd>X-late destination port, if compiled with NSEL support</dd> </dl> <p><code>nfdump</code> automatically compiles the appropriate output format for the selected aggregation elements unless an explicit output format <code>-o</code> is given. The automatic output format is identical to</p>  <p><code>-o 'fmt:%ts %td &lt;fields&gt; %pkt %byt %bps %bpp %fl'</code></p> <p>where &lt;fields&gt; represents the selected aggregation tags.</p> </dd> 
<dt><code>-b</code></dt> 
<dd>Aggregate flow records as bidirectional flows. This automatically implies -a. Aggregation is done on connection level by taking the 5-tuple <var>protocol, srcip, dstip, srcport</var> and <var>dstport</var> The reverse order applies for the corresponding reverse flow. Input and output packets/bytes are counted and reported separately. Both flows are merged into a single record with corresponding input and output counters. An appropriate output format is selected automatically, which may be overwritten by any <code>-o</code> <var>format</var> option.</dd> 
<dt><code>-B</code></dt> 
<dd>Similar to option <code>-b</code> but tries to guess the correct client to server direction. Automagically swaps flows if src port is &lt; dst port for TCP and UDP flows and src port &lt; 1024 and dst port &gt; 1024. Some exporters do not really care sending the flows in proper order. It's considered to be a conveniency option.</dd> 
<dt><code>-I</code></dt> 
<dd>Print flow statistics of a single file or the summary of all the files specified by <code>-r</code> <var>flowpath.</var></dd> 
<dt><code>-g</code></dt> 
<dd>Print for each flow file given by <code>-r</code> <var>flowpath</var> a one line summary, which can be easily used by gnu plot.</dd> 
<dt><code>-D</code> <var>nameserver</var></dt> 
<dd>Sets the <var>nameserver</var> to translate hostnames into IP addresses in filter expressions. See <var>filter</var> below for more details.</dd> 
<dt><code>-G</code> <var>geoDB</var></dt> 
<dd>Use <var>geoDB</var> as geo lookup DB for geo location and AS lookups. <code>nfdump</code> tries to read the environment variable <var>NFGEODB</var> for the path of <var>geoDB.</var> The option <code>-G</code> overwrites <var>NFGEODB</var> or <var>geodb.path</var> in <var>nfdump.conf.</var> In order to prevent reading any <var>geoDB</var> file, even if it would exist set <code>-G</code> <b>none.</b> See also <var>geolookup(1)</var></dd> 
<dt><code>-H</code> <var>torDB</var></dt> 
<dd>Use <var>torDB</var> as tor lookup DB for tor exit node lookups. <code>nfdump</code> tries to read the environment variable <var>NFTORDB</var> for the path of <var>torDB.</var> The option <code>-H</code> overwrites <var>NFTORDB</var> or <var>tordb.path</var> in <var>nfdump.conf.</var> In order to prevent reading any <var>torDB</var> file, even if it would exist set <code>-H</code> <b>none.</b> See also <var>torlookup(1)</var></dd> 
<dt><code>-s</code> <var>statistic</var> [<var>:p</var> [<var>/orderby</var>]]</dt> 
<dd>Generate the Top N flow record or flow element statistic. By optionally adding <b>:p</b> to <var>statistic,</var> the statistic is additionally split up into the transport layer protocols. By default the statistic is transport protocol independent. Each <var>statistic</var> may be ordered by the optional parameter <var>orderby</var> This can be <b>flows, packets, bytes, pps, bps</b> or <b>bpp.</b> You may specify more than one <var>orderby</var> option, which results in the same statistic but ordered differently. If no orderby is given, the statistic is ordered by flows. You can specify as many -s flow element statistics as needed on the command line for the same run. <p><var>statistic</var> can be:</p>  <dl> 
<dt><code>record</code></dt> 
<dd>aggregated netflow records.</dd> 
<dt><code>srcip</code></dt> 
<dd>source IP addresses</dd> 
<dt><code>dstip</code></dt> 
<dd>destination IP addresses</dd> 
<dt><code>ip</code></dt> 
<dd>any (src or dst) IP addresses</dd> 
<dt><code>srcgeo</code></dt> 
<dd>Two letter src geo country code of src IP address</dd> 
<dt><code>dstgeo</code></dt> 
<dd>Two letter dst geo country code of dst IP address</dd> 
<dt><code>geo</code></dt> 
<dd>Two letter src/dst geo country code of src/dst IP address</dd> 
<dt><code>nhip</code></dt> 
<dd>next hop IP addresses</dd> 
<dt><code>nhbip</code></dt> 
<dd>BGP next hop IP addresses</dd> 
<dt><code>router</code></dt> 
<dd>exporting router IP address</dd> 
<dt><code>srcport</code></dt> 
<dd>source ports</dd> 
<dt><code>dstport</code></dt> 
<dd>destination ports</dd> 
<dt><code>port</code></dt> 
<dd>any (source or destination) ports</dd> 
<dt><code>tos</code></dt> 
<dd>type of service - default src</dd> 
<dt><code>srctos</code></dt> 
<dd>src type of service</dd> 
<dt><code>dsttos</code></dt> 
<dd>dst type of service</dd> 
<dt><code>dir</code></dt> 
<dd>flow directions ingress/egress</dd> 
<dt><code>srcas</code></dt> 
<dd>source AS numbers</dd> 
<dt><code>dstas</code></dt> 
<dd>destination AS numbers</dd> 
<dt><code>srcasn</code></dt> 
<dd>source AS organisations and numbers</dd> 
<dt><code>dstasn</code></dt> 
<dd>destination AS organisations and numbers</dd> 
<dt><code>as</code></dt> 
<dd>any (source or destination) AS numbers</dd> 
<dt><code>asn</code></dt> 
<dd>any (source or destination) AS org and numbers</dd> 
<dt><code>inif</code></dt> 
<dd>input interface</dd> 
<dt><code>outif</code></dt> 
<dd>output interface</dd> 
<dt><code>if</code></dt> 
<dd>any interface</dd> 
<dt><code>inam</code></dt> 
<dd>input interface name</dd> 
<dt><code>onam</code></dt> 
<dd>output interface name</dd> 
<dt><code>srcmask</code></dt> 
<dd>src mask</dd> 
<dt><code>dstmask</code></dt> 
<dd>dst mask</dd> 
<dt><code>srcvlan</code></dt> 
<dd>src vlan label</dd> 
<dt><code>dstvlan</code></dt> 
<dd>dst vlan label</dd> 
<dt><code>vlan</code></dt> 
<dd>any vlan label</dd> 
<dt><code>insrcmac</code></dt> 
<dd>input src MAC address</dd> 
<dt><code>outdstmac</code></dt> 
<dd>output dst MAC address</dd> 
<dt><code>indstmac</code></dt> 
<dd>input dst MAC address</dd> 
<dt><code>outsrcmac</code></dt> 
<dd>output src MAC address</dd> 
<dt><code>srcmac</code></dt> 
<dd>any src MAC address</dd> 
<dt><code>dstmac</code></dt> 
<dd>any dst MAC address</dd> 
<dt><code>inmac</code></dt> 
<dd>any input MAC address</dd> 
<dt><code>outmac</code></dt> 
<dd>any output MAC address</dd> 
<dt><code>mask</code></dt> 
<dd>any mask</dd> 
<dt><code>proto</code></dt> 
<dd>IP protocols</dd> 
<dt><code>mpls1</code></dt> 
<dd>MPLS label 1</dd> 
<dt><code>mpls2</code></dt> 
<dd>MPLS label 2</dd> 
<dt><code>mpls3</code></dt> 
<dd>MPLS label 3</dd> 
<dt><code>mpls4</code></dt> 
<dd>MPLS label 4</dd> 
<dt><code>mpls5</code></dt> 
<dd>MPLS label 5</dd> 
<dt><code>mpls6</code></dt> 
<dd>MPLS label 6</dd> 
<dt><code>mpls7</code></dt> 
<dd>MPLS label 7</dd> 
<dt><code>mpls8</code></dt> 
<dd>MPLS label 8</dd> 
<dt><code>mpls9</code></dt> 
<dd>MPLS label 9</dd> 
<dt><code>mpls10</code></dt> 
<dd>MPLS label 10</dd> 
<dt><code>sysid</code></dt> 
<dd>Internal SysID of exporter</dd> 
<dt><code>nbar</code></dt> 
<dd>nbar ID</dd> 
<dt><code>ja3</code></dt> 
<dd>ja3 hashes</dd> 
<dt><code>odid</code></dt> 
<dd>observation domain ID</dd> 
<dt><code>opid</code></dt> 
<dd>observation point ID</dd> 
<dt><code>vrf/ivrf</code></dt> 
<dd>ingress vrf</dd> 
<dt><code>evrf</code></dt> 
<dd>egress vrf</dd> 
<dt><code>ivrfnam</code></dt> 
<dd>ingress vrf name</dd> 
<dt><code>evrfnam</code></dt> 
<dd>egress vrf name</dd> 
 
<dd> <p>NSEL/ASA statistics</p> </dd> 
<dt><code>event</code></dt> 
<dd>NSEL/ASA event</dd> 
<dt><code>xevent</code></dt> 
<dd>NSEL/ASA extended event</dd> 
<dt><code>natsrcip</code></dt> 
<dd>NSEL/ASA nat src IP address</dd> 
<dt><code>natdstip</code></dt> 
<dd>NSEL/ASA nat dst IP address</dd> 
<dt><code>natip</code></dt> 
<dd>NSEL/ASA nat src/dst IP addresses</dd> 
<dt><code>nat srcport</code></dt> 
<dd>NSEL/ASA nat src port</dd> 
<dt><code>natdstport</code></dt> 
<dd>NSEL/ASA nat dst port</dd> 
<dt><code>natport</code></dt> 
<dd>NSEL/ASA nat src/dst port</dd> 
<dt><code>iacl</code></dt> 
<dd>NSEL/ASA ingress ACL</dd> 
<dt><code>iace</code></dt> 
<dd>NSEL/ASA ingress ACE</dd> 
<dt><code>ixace</code></dt> 
<dd>NSEL/ASA ingress xACE</dd> 
<dt><code>eacl</code></dt> 
<dd>NSEL/ASA egress ACL</dd> 
<dt><code>eace</code></dt> 
<dd>NSEL/ASA egress ACE</dd> 
<dt><code>exace</code></dt> 
<dd>NSEL/ASA egress xACE</dd> 
 
<dd> <p>NAT statistics</p> </dd> 
<dt><code>nevent</code></dt> 
<dd>NAT event</dd> 
<dt><code>nsrcip</code></dt> 
<dd>NAT src IP address</dd> 
<dt><code>nsrcport</code></dt> 
<dd>NAT src port</dd> 
<dt><code>ndstip</code></dt> 
<dd>NAT dst IP address</dd> 
<dt><code>ndstport</code></dt> 
<dd>NAT dst port</dd> </dl>  <p><code>% nfdump -s srcip -s ip/flows/bytes -s record/bytes</code></p> </dd> 
<dt><code>-n</code> <var>num</var></dt> 
<dd>Set the number of records to be printed to <var>num.</var> This option applies to <code>-s</code> statistics as well as to ordered output <code>-O</code> <code>-or</code> <code>-aggregated</code> <code>-records</code> <code>-a</code> The default is set to 10 for statistics and unlimited for the other use cases. To disable the limit, set <var>num</var> to 0.</dd> 
<dt><code>-o</code> <var>format</var></dt> 
<dd>Sets the output format to print flow records. <code>has many different output formats already predefined.</code> <var>format may be one of the options below:</var>  <dl> 
<dt><code>raw</code></dt> 
<dd>Print the full flow record on multiple lines. This prints all available information.</dd> 
<dt><code>fmt:</code> <var>user</var></dt> 
<dd>Print the flow records according the format <var>user.</var> This is a very flexible and powerful way to format flow records. See the section <b>OUTPUT</b> below for more details on how to compile your own format.</dd> 
<dt><code>csv:</code> <var>user</var></dt> 
<dd>Print the flow records as user defined csv format. Use a ',' separated list of <var>user</var> defined output token compatible with <var>fmt</var> format. See the section <b>OUTPUT</b> below for more details on how to compile your own csv format.</dd> 
<dt><code>json</code></dt> 
<dd>Print full record as a separate json object.</dd> 
<dt><code>ndjson</code></dt> 
<dd>Print full record as a one line json object, sepatated by newline. Suitable for log processors such as logstash.</dd> 
<dt><code>csv</code></dt> 
<dd>Print reocrd in csv format - format compatible to fmt <b>line</b> format.</dd> 
<dt><code>csv-fast</code></dt> 
<dd>Replaces old pipe format. Basic record information only. Fast implementation.</dd> </dl> <p>Already predefined fmt formats:</p>  <dl> 
<dt><code>line</code></dt> 
<dd>Print each flow on one line. Default format.</dd> 
<dt><code>long</code></dt> 
<dd>Print each flow on one line with more details</dd> 
<dt><code>biline</code></dt> 
<dd>Same as <var>line,</var> but for bi-directional flows</dd> 
<dt><code>bilong</code></dt> 
<dd>Same as <var>long,</var> but for bi-directional flows</dd> 
<dt><code>gline</code></dt> 
<dd>Same as <var>line,</var> but add country code to IPs. If a geoDB file is supplied this is the default output format</dd> 
<dt><code>glong</code></dt> 
<dd>Same as <var>long,</var> but add country code to IPs</dd> 
<dt><code>extended</code></dt> 
<dd>Print each flow on one line with even more details.</dd> 
<dt><code>nsel</code></dt> 
<dd>Print format for NSEL event records. Default format if NSEL/NAT support has been compiled in.</dd> 
<dt><code>nel</code></dt> 
<dd>Print format for NAT event records.</dd> </dl> <p>The <code>nfdump</code> config file may contain additional formats. If you want to add new formats or change existing ones, check the config file.</p> <p>IPv6 addresses are printed condensed in any <b>fmt</b> defined format to prevent cluttering the output with large blank blocks. A condensed IPV6 uses max 16 characters. If it is longer, then the middle part of the IP is cut out and replaced be &quot;..&quot;. For previewing an output, this fits most needs. For a listing with the full IPV6 addresses add option <code>-6.</code></p> </dd> 
<dt><code>-6</code></dt> 
<dd>Print full length of IPv6 addresses in output instead of condensed.</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet mode. Suppress the header line and the statistics at the bottom of text outputs.</dd> 
<dt><code>-N</code></dt> 
<dd>Print plain numbers in output without scaling. Easier for output parsing with 3rd party tools.</dd> 
<dt><code>-i</code> <var>ident</var></dt> 
<dd>Change the ident label in the file, specified by <code>-r</code> to <var>ident</var></dd> 
<dt><code>-v</code> <var>flowfile</var></dt> 
<dd>Verify the consistency of <var>flowfile</var> and print the file parameters and number of records.</dd> 
<dt><code>-E</code> <var>flowfile</var></dt> 
<dd>Print the exporter and sampler list if found in <var>flowfile.</var> Additional statistics per exporter are printed with number of flows, packets and sequence errors.</dd> 
<dt><code>-x</code> <var>flowfile</var></dt> 
<dd>This options works on nfdump version 1.6.x files only and may get removed in future. Scans and prints extension maps located in <var>flowfile</var></dd> 
<dt><code>-z=lzo</code></dt> 
<dd>Compress flow files with LZO1X-1 compression. Fastest compression.</dd> 
<dt><code>-z=bz2</code></dt> 
<dd>Compress flow files with bz2 compression. Slow but most efficient. May be used for archiving files or if you are really short of spce.</dd> 
<dt><code>-z=lz4[:level]</code></dt> 
<dd>Compress flow files with LZ4 compression. Fast and efficient. Optional level should be between 1..10 Changing the level results in smaller files but uses up more time to compress. Levels &gt; 5 may need more workers. See -W.</dd> 
<dt><code>-z=zstd[:level]</code></dt> 
<dd>Compress flow files with ZSTD compression. Fast and efficient. Optional level should be between 1..10 Changing the level results in smaller files but uses up more time to compress. Levels &gt; 5 may need more workers. See -W.</dd> 
<dt><code>-W</code> <var>num</var></dt> 
<dd>Sets the number of workers to compress flows. Defaults to 4. Must not be greater than the number of cores online. Useful for higher levels of compression for lz4 or zstd and large amount of flows per second. Please not, -W affects only writing flows.</dd> 
<dt><code>-J</code> <var>compress</var></dt> 
<dd>Change compression for any number of files given by option <code>-r</code> <var>flowpath</var> Set <var>compress</var> to 0 for no compression or to any of: 1 or LZO, 2 or BZ2, 3 or LZ4. This option may be used for archiving flow files and changing the compression to use less disk space.</dd> 
<dt><code>-X</code></dt> 
<dd>Compiles the <var>filter</var> syntax and dumps the filter engine table to stdout. This is for debugging purpose only.</dd> 
<dt><code>-Z</code></dt> 
<dd>Check <var>filter</var> syntax and exit. Sets the return value accordingly.</dd> 
<dt><code>-R</code> <var>filelist</var></dt> 
<dd>Select a range of files. This option is mainly used by old NfSen and documented here as legacy option. <ul> <li>/any/dir Read recursively all files in directory dir.</li> <li>/dir/file Read all files beginning with file.</li> <li>/dir/file1:file2 Read all files from file1 to file2.</li> </ul> When using in combination with a sub hierarchy: /dir/sub1/sub2/file1:sub3/sub4/file2 Read all files from sub1/sub2/file1 sub3/sub4/file2 iterating over all required hierarchy levels. Note: files are read in alphabetical order.</dd> 
<dt><code>-M</code> <var>dirlist</var></dt> 
<dd>Read the same file hierarchy from multiple directories. This option is mainly used by old NfSen and documented here as legacy option. Example: /any/path/to/dir1:dir2:dir3 etc. and will be expanded to the directories: /any/path/to/dir1, /any/path/to/dir2 and /any/path/to/dir3. Any number of colon separated directories may be given. A path ending with a wildcard '@' such as /any/path/to@ will expand automatically in a list of all existing sub directories /any/path/to/dir1:dir2:dir3. The files to read are specified by -r or -R and are expected to exist in all the given directories. The options -r and -R must not contain any directories when used in combination with -M.</dd> 
<dt><code>-T</code></dt> 
<dd>Tag IP addresses with a prepending cntrl-A character, to allow output parsers to hook in. This option is mainly used by old NfSen and documented here as legacy option.</dd> 
<dt><code>-V</code></dt> 
<dd>Print <code>nfdump</code> version and exit.</dd> 
<dt><code>-h</code></dt> 
<dd>Print help text on stdout with all options and exit.</dd>
</dl>
<p><var>filter</var> selects, which records will be further processed. If no filter is given, all records will be processed. Otherwise, only those flows matching the filter will be processed. Any IP address in a filter may be specified as IPv4 or IPv6.</p>
<p>The filter syntax is similar to tcpdump but adapted and extended for flow records. The filter can be either specified on the command line after all options or in a separate file. It can span several lines. Anything after a '#' is treated as a comment and ignored to the end of the line. There is virtually no limit in the length of the filter expression. All keywords are case insensitive.</p>
<p>A single filter primitive filters a single element of a flow record. A filter consists of one or more primitives, which are linked together:</p>

<p><code><var>expr</var> <b>and</b> <var>expr</var></code></p>
<p><code><var>expr</var> <b>or</b> <var>expr</var></code></p>
<p><code><b>not</b> <var>expr</var> <b>and</b> <var>(expr)</var></code></p>
<p>In all expressions, where a <var>number</var> is a valid argument, the <var>number</var> may be given as a normal decimal number or as a hex number prefixed by <b>0x</b> such as <b>0x22.</b> A decimal number may also contain a multiplication factor such as <var>K, M, G, T</var> which multiplies the number by the corresponding factor. For example <var>1K, 2G etc.</var></p>
<p>String arguments may be single or double quoted or not quoted at all, if the string is not a reserved filter key word - <b>src geo CH</b> but <b>src geo 'IN'</b></p>
<p>Possible filter primitives:</p>
<dl> 
<dt><code>@include</code> <var>file</var></dt> 
<dd>Expands the content of <var>file</var> into the current filter  </dd> 
<dt><code>count</code> <var>comp number</var></dt> 
<dd>True if the comparison with the record counter matches <var>number</var> Each record gets assigned a record number at the time it is read from file. Therefore this record number is not unique and may change, depending on the order files are read.</dd> 
<dt><code>ident</code> <var>string</var></dt> 
<dd>True if the record ident field matches <var>string.</var> This filter can be used to filter out different sources.  </dd> 
<dt><code>inet</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ipv4</code></dt> 
<dd>True if source and destination IP of a record are IPv4 IPs.  </dd> 
<dt><code>inet6</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ipv6</code></dt> 
<dd>True if source and destination IP of a record are IPv6 IPs.  </dd> 
<dt><code>min ttl</code> <var>comp num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>max ttl</code> <var>comp num</var></dt> 
<dd>True if min/max IP ttl matches comparison.  </dd> 
<dt><code>ttl</code> <var>comp num</var></dt> 
<dd>True if min or max IP ttl matches comparison.  </dd> 
<dt><code>ttl equal</code></dt> 
<dd>True if min and max IP ttl have the same value  </dd> 
<dt><code>proto</code> <var>protocol</var></dt> 
<dd>True if the record protocol field matches <var>protocol. protocol</var> can be a string such as <code>tcp</code>, <code>udp</code>, <code>icmp</code>, <code>ah</code>, <code>esp</code>, <code>ipip</code>, and many more or a protocol number, such as 6, 17 for protocol <b>tcp</b> and <b>udp</b>.  </dd> 
<dt><code>tun proto</code> <var>protocol</var></dt> 
<dd>True if the record tunnel protocol field matches <var>protocol. protocol may be a string or protocol number.</var>  </dd> 
<dt><code>ip</code> <var>ipaddr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>src ip</code> <var>ipaddr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>dst ip</code> <var>ipaddr</var></dt> 
<dd>True if the respective IP field of the record matches <var>ipaddr</var>. <var>ipaddr</var> may be an IPv4 or IPv6 address or a symbolic hostname. In this case a DNS lookup resolves the hostname to one or more IP addresses. If more than one IP results, all IPs are chained together in an <code>or</code> chain. (IP or IP or IP). If <code>ip</code> is not specified with <code>src</code> or <code>dst</code> the source or destination IP may match. If <var>ipaddr</var> is set to <code>tor</code> then flows are listed, if the respective ip addr is a to tor exit not. For this filter to work, you need a working nftordb.</dd> 
<dt><code>host</code> <var>ipaddr</var></dt> 
<dd><code>host</code> is just a synonym for <code>ip</code> (See above)  </dd> 
<dt><code>ip in</code> [<var>iplist</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>src in ip</code> [<var>iplist</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>dst ip</code> [<var>iplist</var>]</dt> 
<dd>True if the respective IP field of the record is in <var>iplist. iplist</var> is a space or ',' separated list of IP addresses or networks in CIDR notation. This is the preferred way to search in large list of IP addresses and networks and is much more efficient than to chain all IP addresses together. (IP1 or IP2 or IP3). The <var>iplist</var> may contain several hundreds to thousand IPs and/or networks. For just a few IPs use an <code>or</code> chain, otherwise use an <var>iplist</var> If <code>ip</code> is not specified with <code>src</code> or <code>dst</code> the source or destination IP may match.  </dd> 
<dt><code>net</code> <var>network netmask</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>src net</code> <var>network netmask</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>dst net</code> <var>network netmask</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>net</code> <var>network/netbits</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>src net</code> <var>network/netbits</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>dst net</code> <var>network/netbits</var></dt> 
<dd>True if the respective IP field of the record matches the <var>network</var> if the corresponding <var>netmask</var> or <var>netbits</var> are applied to the IP address. If <code>net</code> is not specified with <code>src</code> or <code>dst</code> the source or destination IP may match.  </dd> 
<dt><code>geo</code> <var>string</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>src geo</code> <var>string</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>dst geo</code> <var>string</var></dt> 
<dd>True, if the 2-letter country code resolved by geolookup of the source or destination IP address matches <var>string.</var> This filter works only, if a valid geoDB is specified. See geo location option above. The 2-letter country code corresponds to the maxmind DB definitions. if <code>geo</code> is not specified with <code>src</code> or <code>dst</code> the source or destination geo location code may match. Please note: country codes, which match <code>nfdump</code> filter language reserved words such as IN, LT etc must be explicitly quoted to be recoginzed as string.  </dd> 
<dt><code>tun ip</code> <var>ipaddr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>src tun ip</code> <var>ipaddr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>dst tun ip</code> <var>ipaddr</var></dt> 
<dd>True if the respective tunnel IP field of the record matches <var>ipaddr</var>. If <code>tun ip</code> is not specified with <code>src</code> or <code>dst</code> the source or destination tunnel IP may match.  </dd> 
<dt><code>port</code> <var>comp num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>src port</code> <var>comp num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>dst port</code> <var>comp num</var></dt> 
<dd>True if the comparison of the respective port field matches <var>num</var> See <var>comp</var> for the comparator details. If <code>port</code> is not specified with <code>src</code> or <code>dst</code> the source or destination port may match.  </dd> 
<dt><code>port in</code> [<var>portlist</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>src port in</code> [<var>portlist</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>dst port in</code> [<var>portlist</var>]</dt> 
<dd>True if the respective port field of the record is in <var>portlist. portlist</var> is a space or ',' separated list of port numbers. This is the preferred way to search in large list of port numbers and is much more efficient than to chain all ports together. (PORT1 or PORT2 or PORT3). <var>portlist</var> may contain several hundreds to thousand of port numbers. If <code>port</code> is not specified with <code>src</code> or <code>dst</code> the source or destination port may match.  </dd> 
<dt><code>icmp type</code> <var>num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>icmp code</code> <var>num</var></dt> 
<dd>True if the respective icmp field of the record matches <var>num.</var> This automatically implies <code>proto icmp.</code>  </dd> 
<dt><code>engine type</code> <var>num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>engine id</code> <var>num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>sysid</code> <var>num</var></dt> 
<dd>True if the respective fields of the record matches <var>num</var> engine type and ID are set by the exporting device, sysid refers to the <code>nfdump</code> collector internal assigned number. See also option <code>-E</code> above.  </dd> 
<dt><code>if</code> <var>num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>in if</code> <var>num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>out if</code> <var>num</var></dt> 
<dd>True if the respective interface fields of the record matches <var>num.</var> This ID may correspond to the SNMP ID of the interface but depends on the exporter. If <code>if</code> is not specified with <code>in</code> or <code>out</code> the input or output interface may match.  </dd> 
<dt><code>as</code> <var>comp num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>src as</code> <var>comp num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>dst as</code> <var>comp num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>prev as</code> <var>comp num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>next as</code> <var>comp num</var></dt> 
<dd>True if the comparison of the respective AS fields matches <code>nfdump</code> supports 32-bit AS numbers every where. Without or the source or destination AS may match. See <var>comp</var> for the comparator details.  </dd> 
<dt><code>as in</code> [<var>aslist</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>src as in</code> [<var>aslist</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>dst as in</code> [<var>aslist</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>prev as in</code> [<var>aslist</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>next as in</code> [<var>aslist</var>]</dt> 
<dd>True if the respective AS field of the record is in <var>aslist. aslist</var> is a space or ',' separated list of AS numbers. This is the preferred way to search in large list of AS numbers and is much more efficient than to chain all ports together. <var>aslist</var> may contain several hundreds to thousand of AS numbers. If <code>as</code> is not specified with <code>src, dst, prev</code> or <code>next</code> the source or destination AS may match.  </dd> 
<dt><code>mask</code> <var>bits</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>src mask</code> <var>bits</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>dst mask</code> <var>bits</var></dt> 
<dd>True if the respective mask bit field of the record matches <var>bits</var> If <code>mask</code> is not specified with <code>src</code> or <code>dst</code> the source or destination mask bits may match.  </dd> 
<dt><code>vlan</code> <var>num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>src vlan</code> <var>num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>dst vlan</code> <var>num</var></dt> 
<dd>True if the respective vlan field of the record matches <var>num</var> If <code>vlan</code> is not specified with <code>src</code> or <code>dst</code> the source or destination vlan may match.  </dd> 
<dt><code>flags</code> <var>tcpflags</var></dt> 
<dd>True if the respective tcp flags field of the record matches any of the given <var>tcpflags. tcpflags</var> is a string combination of all flags to be tested: <dl> 
<dt><code>A</code></dt> 
<dd>ACK.</dd> 
<dt><code>S</code></dt> 
<dd>SYN.</dd> 
<dt><code>F</code></dt> 
<dd>FIN.</dd> 
<dt><code>R</code></dt> 
<dd>Reset.</dd> 
<dt><code>P</code></dt> 
<dd>Push.</dd> 
<dt><code>U</code></dt> 
<dd>Urgent.</dd> 
<dt><code>X</code></dt> 
<dd>All flags on.</dd> </dl> The order of the flags within <var>tcpflags</var> is not relevant. Flags not mentioned are treated as don't care. In order to get those flows with only the SYN flag set, use the syntax  <p><code>flags S and not flags AFRPU</code></p>  </dd> 
<dt><code>router ip</code> <var>ipaddr</var></dt> 
<dd>True if the ip address of the sending router matches <var>ipaddr</var> as valid IPv4/IPv6 address.  </dd> 
<dt><code>next ip</code> <var>ipaddr</var></dt> 
<dd>True if the field next-ip of the record matches <var>ipaddr</var> as valid IPv4/IPv6 address.  </dd> 
<dt><code>bgp next ip</code> <var>ipaddr</var></dt> 
<dd>True if the field bgpnext-ip of the record matches <var>ipaddr</var> as valid IPv4/IPv6 address.  </dd> 
<dt><code>mac</code> <var>macaddr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>in mac</code> <var>macaddr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>in src mac</code> <var>macaddr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>in dst mac</code> <var>macaddr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>out mac</code> <var>macaddr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>out src mac</code> <var>macaddr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>out dst mac</code> <var>macaddr</var></dt> 
<dd>True if the respective mac address field of the record matches <var>macaddr</var> By prepending <code>mac</code> with any combination of a direction specifier as defined by CISCO v9 the test is limited to those <code>mac</code> addresses only. Otherwise multiple matches are possible. Without any specifiers any <code>mac</code> address is tested against <var>macaddr</var>  </dd> 
<dt><code>mpls labelN</code> <var>comp number</var></dt> 
<dd>True if the comparison of the mpls label <code>N</code> with <code>N</code> as mpls label number 1..10 matches <var>number</var> Filters according a specific number in the mpls label stack.  </dd> 
<dt><code>mpls eos</code> <var>comp number</var></dt> 
<dd>True if the comparison of the end of stack mpls label matches <var>number</var>  </dd> 
<dt><code>mpls expN</code> <var>comp number</var></dt> 
<dd>True if the comparison of the experimental bits 0..7 of mpls label <code>N</code> with <code>N</code> as mpls label number 1..10 matches <var>number</var>  </dd> 
<dt><code>packets</code> <var>comp num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>in packets</code> <var>comp num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>out packets</code> <var>comp num</var></dt> 
<dd>True if the comparison of the packet counter in the flow record matches <var>num. num</var> may contain any valid scaling factor such as <var>k, m, g</var> Example: packets &gt; 1k. For a single flow <code>packets</code> and <code>in packets</code> is equivalent and describes the number of packets from source to destination. In case of a bi-directional flow (sent by an exporter or combined by option <code>--B</code> ) the packet counter for the reverse flow can be tested with <code>out packet</code>  </dd> 
<dt><code>bytes</code> <var>comp num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>in bytes</code> <var>comp num</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>out bytes</code> <var>comp num</var></dt> 
<dd>True if the comparison of the byte counter in the flow record matches <var>num. num</var> may contain any valid scaling factor such as <var>k, m, g</var> Example: bytes &gt; 1k <code>bytes</code> and <code>in bytes</code> is equivalent and describes the number of bytes from source to destination. In case of a bi-directional flow (sent by an exporter or combined by option <code>--B</code> ) the byte counter for the reverse flow can be tested with <code>out bytes</code>  </dd> 
<dt><code>flows</code> <var>comp num</var></dt> 
<dd>True if the comparison of the flow counter in the flow record matches <var>num. num</var> may contain any valid scaling factor such as <var>k, m, g</var> For each received flow, the flow counter is set to 1, unless the exporter sends this information. If multiple flows are aggregated, this counter is increased respectively.  </dd> 
<dt><code>tos</code> <var>num</var></dt> 
<dd>True if the type of service field of the flow record matches <var>num</var>  </dd> 
<dt><code>flowdir</code> <var>direction</var></dt> 
<dd>True, if the flow direction field in the flow record matches <var>direction. direction</var> may be <var>ingress, egress, 0</var> for ingress, or <var>1</var> for egress  </dd> 
<dt><code>duration</code> <var>comp time</var></dt> 
<dd>True if the calculated duration of a flow (tend - tstart) compares to <var>time.</var> The duration is specified in msec (milliseconds)  </dd> 
<dt><code>first seen</code> <var>comp timeISO8601</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>last seen</code> <var>comp timeISO8601</var></dt> 
<dd>True if the start/end time of a flow compares to <var>timeISO8601.</var> The time follows ISO8601 format. e.g. 2024-07-11T09:15:10.020. Up to msec may be specified. A string may be incomplete e.g. 2024-07-11T09 which is automatically extended to 2024-07-11T09:00:00.000. At least a valid year is required.  </dd> 
<dt><code>pps</code> <var>comp num</var></dt> 
<dd>True if the calculated value of in-packets/duration (packets per second) compares with the number <var>num. num</var> may contain any valid scaling factor such as <var>k, m, g</var>  </dd> 
<dt><code>bps</code> <var>comp num</var></dt> 
<dd>True if the calculated value of 8*in-bytes/duration (bits per second) compares with the number <var>num. num</var> may contain any valid scaling factor such as <var>k, m, g</var>  </dd> 
<dt><code>bpp</code> <var>comp num</var></dt> 
<dd>True if the calculated value of in-bytes/in-packets (bytes per packet) compares with the number <var>num. num</var> may contain any valid scaling factor such as <var>k, m, g</var>  </dd> 
<dt><code>observation domain id</code> <var>comp number</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>observation point id</code> <var>comp number</var></dt> 
<dd>True if the comparison of the observation domain ID or point ID field respectively matches <var>number</var>  </dd> 
<dt>payload filters</dt> 
<dd>Some exporters, such as <code>yaf</code> or the nfdump collector <code>nfpcap can send payload data along the netflow information. If such</code> payloads are sent it can be filtered according the filter primitives below:  </dd> 
<dt><code>payload content</code> <var>'string'</var></dt> 
<dd>True if the string <var>string</var> is found in the payload data. <var>string</var> must be quoted with single or double quotes: 'string', “string”  </dd> 
<dt><code>payload regex</code> <var>'regex'</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>payload regex</code> <var>'regex' flags</var></dt> 
<dd>True if <var>regex</var> matches the payload data. <code>regex</code> searches over the full payload length. A ' ' byte does not stop the match process. <var>regex</var> must be quoted with single or double quotes: 'regex' or “regex” The regex engine understands the following reduced syntax:  <ul> <li><b>(...)</b> subexpressions/capture ranges</li> <li>| the &quot;or&quot; operator</li> <li><b>^and</b> <b>$</b> anchors</li> <li></li> <li><b>[...]</b> and <b>[^...]</b> character classes</li> <li><b>?, *, +,</b> simple quantifiers</li> <li><b>*?, +?, ??</b> lazy quantifiers</li> <li><b>{&lt;num&gt;}, {&lt;num1&gt;,&lt;num2&gt;}</b> complex quantifiers</li> </ul> <p><var>flags</var> are optional can be:</p> <ul> <li><b>m</b> multiline</li> <li><b>i</b> case insensitive matching</li> <li><b>s</b></li> </ul>  </dd> 
<dt><code>payload ssl defined</code></dt> 
<dd>True, if the payload contains the start of a valid SSL/TLS handshake  </dd> 
<dt><code>payload ssl version</code> <var>version</var></dt> 
<dd>True, if the payload contains the start of a valid SSL handshake and the SSL/TLS version matches <var>version</var> Valid versions are 1.0, 2.0, 3.0  </dd> 
<dt><code>payload tls version</code> <var>version</var></dt> 
<dd>True, if the payload contains the start of a valid TLS handshake and the TLS version matches <var>version</var> Valid versions are 1.0, 1.1, 1.2, 1.3  </dd> 
<dt><code>payload tls sni</code> <var>sniname</var></dt> 
<dd>True, if the payload contains the start of a valid TLS handshake and the TLS sni name contains the string <var>sniname</var>  </dd> 
<dt><code>payload ja3</code> <var>md5string</var></dt> 
<dd>True, if the payload contains the start of a valid SSL/TLS handshake and the calculated ja3 value of the handshake matches <var>md5string</var> Depending on client or server SSL handshake, either ja3 or ja3s is calculated.  </dd> 
<dt><code>payload ja3 defined</code></dt> 
<dd>True, if the payload contains the start of a valid SSL/TLS handshake and a valid ja3 value can be calculated. Useful to mask out all flow records with no SSL/TLS traffic in order to generate a <code>-s</code> <b>ja3</b> statistic  </dd> 
<dt><code>payload ja4</code> <var>ja4string</var></dt> 
<dd>True, if the payload contains the start of a valid SSL/TLS handshake and the calculated ja4 value of the client TLS handshake matches <var>ja4string</var>  </dd> 
<dt><code>payload jas4</code> <var>ja4Sstring</var></dt> 
<dd>True, if the payload contains the start of a valid SSL/TLS handshake and the calculated ja4 value of the server TLS handshake matches <var>ja4Sstring</var>  </dd> 
<dt><code>payload ja4 defined</code></dt> 
<dd>True, if the payload contains the start of a valid SSL/TLS handshake and a valid ja4/ja4s value can be calculated. Useful to mask out all flow records with no SSL/TLS traffic in order to generate a <code>-s</code> <b>ja3</b> or a <code>-s</code> <b>ja3s</b> statistic  </dd> 
<dt>OpenBSD pflog implemented elements</dt> 
 
<dt><code>pf action</code> <var>action</var></dt> 
<dd>True, if the respective pflog action field compares to one of <var>pass, block, scrub, noscrub, nat, nonat, binat, nobinat, rdr,</var> <var>nordr, synblock, defer, match, divert, rt, afrt</var></dd> 
<dt><code>pf reason</code> <var>reason</var></dt> 
<dd>True, if the respective pflog reason field compares to one of <var>match, bad-offset, fragment, short, normalize, memory,</var> <var>bad-timestamp, congestion, ip-option, proto-cksum, state-mismatch, state-insert,</var> <var>state-limit, src-limit, synproxy, translate, no-route</var></dd> 
<dt><code>pf rule</code> <var>ruleNr</var></dt> 
<dd>True, if the respective pflog rule number field matches <var>ruleNr</var></dd> 
<dt><code>pf dir</code> <var>in|out</var></dt> 
<dd>True, if the respective pflog rule direction field matches <var>in</var> or <var>out</var></dd> 
<dt><code>pf interface</code> <var>interfaceName</var></dt> 
<dd>True, if the respective pflog rule interface name field matches the string <var>interfaceName</var>  </dd> 
<dt>nprobe implemented elements</dt> 
 
<dt><code>client latency</code> <var>comp time</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>server latency</code> <var>comp time</var></dt> 
<dd>True, if the respective latency field in the flow record compares to <var>time. time</var> is specified in msec.  </dd> 
<dt>CISCO ASA, network security event logging (NSEL) and NAT event logging (NEL) specific filters:</dt> 
 
<dt><code>asa event</code> <var>event</var></dt> 
<dd>True if the NSEL event type of an event record matches <var>event</var> which may be: <var>ignore, create, term, delete, deny</var>  </dd> 
<dt><code>asa event</code> <var>comp number</var></dt> 
<dd>True if the comparison of the NSEL event type of an event records matches <var>number</var> as a number.  </dd> 
<dt><code>asa event denied</code> <var>reason</var></dt> 
<dd>True if the event denied type of an event records matches <var>reason</var> which may be <var>ingress, egress, interface, nosyn</var>  </dd> 
<dt><code>asa xevent</code> <var>comp num</var></dt> 
<dd>True, if the comparison of the extended event field of the event record matches <var>num</var>  </dd> 
<dt><code>nat event</code> <code>event</code></dt> 
<dd>True if the NEL event type of an event record matches <var>event. event</var> may be <var>add, delete</var>  </dd> 
<dt><code>nat event</code> <var>comp number</var></dt> 
<dd>True if the comparison of the NEL event type of an event records matches <var>number</var> as a number.  </dd> 
<dt><code>nat ip</code> <var>ipaddr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>src nat ip</code> <var>ipaddr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>dst nat ip</code> <var>ipaddr</var></dt> 
<dd>True, if the field of the translated source or destination IP address matches <var>ipaddr.</var> If <code>nat ip</code> is specified without <code>src</code> or <code>dst</code> both IP addresses may match.  </dd> 
<dt><code>nat port</code> <var>port</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>src nat port</code> <var>port</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>dst nat port</code> <var>port</var></dt> 
<dd>True, if the field of the translated source or destination port matches <var>port.</var> If <code>port</code> is specified without <code>src</code> or <code>dst</code> both ports may match.  </dd> 
<dt><code>nat net</code> <var>network/mask</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>src nat net</code> <var>network/mask</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>dst nat net</code> <var>network/mask</var></dt> 
<dd>True if the translated source or destination IP address matches <var>network</var> if mask <var>mask</var> is applied. if <code>xnet</code> is specified without <code>src</code> or <code>dst</code> both IP addresses may match.  </dd> 
<dt><code>pblock start</code> <var>comp number</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>pblock step</code> <var>comp number</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>pblock end</code> <var>comp number</var></dt> 
<dd>True if the comparison of the start, step or end of the NAT port block in the event record matches <var>number</var></dd> 
<dt><code>port in pblock</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>src port in pblock</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>dst port in pblock</code></dt> 
<dd>True, if the source or destination port field matches the NAT port block range  </dd> 
<dt><code>ingress ACL</code> <var>comp number</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>ingress ACE</code> <var>comp number</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>ingress XACE</code> <var>comp number</var></dt> 
<dd>True if the comparison of the respective ingress field matches <var>number</var>  </dd> 
<dt><code>egress ACL</code> <var>comp number</var></dt> 
<dd>True if the comparison of the egress field matches <var>number</var>  </dd> 
<dt><code>ingress vrf</code> <var>number</var></dt> 
<dd>True, if the field of the ingess vrf field of the event record matches <var>number</var>  </dd> 
<dt><var>comp</var></dt> 
<dd>Many filter elements support the comparison with a number. The following comparators are supported for each of those filters: <code>=, ==, &gt;, &lt;, &gt;=, &lt;=</code> To prevent collisions with bash interpretation, alternative comparators are available: <code>EQ, LT, GT, LE, GE</code> If comp is omitted, '==' is assumed.</dd>
</dl> <h2>OUTPUT FORMAT</h2>
<p>This section describes how output formats are compiled. <code>nfdump</code> has a lot of already pre-defined output formats such as <var>raw, json, ndjson, csv</var> etc. One line formats supplied with option <code>-o</code> can be compiled from various elements of a flow record. As a flow record contains many different elements it is often useful to compile an output format for specific needs.</p> <h3>Format description</h3>
<p>The output format is specified by <code>-o</code> “fmt: <var>string</var>” for line output or <code>-o</code> “csv: <var>string</var>” for csv output. <var>String</var> contains the field <var>tags</var> to be printed as well as other characters if needed. A <var>tag</var> starts with a <code>%</code> sign followed by the field name. <var>tags</var> are separated by spaces for line format or by ',' for csv format. Characters or other strings, not starting with a <code>%</code> sign are copied literally to the output.</p>
<p>Example:</p>
<p><code><code>-o</code> “fmt:%ts %td %pr %sap -&gt; %dap %pkt %byt %fl”</code></p>
<p><code><code>-o</code> “csv:%ts,%td,%pr,%sa,%sp,%da,%dp,%pkt,%byt,%fl”</code></p>
<p>The difference between <var>fmt</var> and <var>csv</var> is the printing of the header line. Furthermore <var>csv</var> does not have a flow summary at the end. <var>csv</var> output can be processed by any other post processing tool, which understands csv data. The examples above show the definitions of the predined formats <code>line</code> and <code>csv.</code> It adds the elements <var>tstart duration protocol source IP address/port</var> followed by the literal characters -&gt; and <var>destination ip address/port packets, bytes, flows</var> counter. Depending on the task, different output formats are required to see the required fields of a flow record. You can either extend a predefined format or specify a new one at the command line.</p>
<p>Example: Extend the predefined format <code>long</code> with the the IP address of the sending router</p>
<p><code><code>-o</code> “fmt:%long %ra”</code></p>
<p>Predefined formats can be extended by simply add their name with a <code>%</code> sign somewhere in the format string. As described under the output option <code>-o</code></p> <h3>Format definition</h3>
<p><code>nfdump</code> has already many formats predefined. Most of the time, these format are good enough. Sometimes you may need different formats, which can be compiled as described above. In order to prevent adding the same often used output format each time you run <code>nfdump</code> a new output format may be define in the config file <var>nfdump.conf</var> The file nfdump.conf.dist contains the definition of the already hard coded formats. These may be uncommented and changed according to the specific needs. New formats may be added using the following syntax:</p>

<p><code>fmt.newname = “fmt:%ts %td %pr %sap -&gt; %dap %pkt %byt %fl”</code></p>
<p>with <var>newname</var> any new or existing definition of output formats. Existing formats are overwritten with the new definition. You may also define a custom csv output format such as:</p>

<p><code>csv.newname = “csv:%tsr,%ter,%pr,%sa,%sp,%da,%dp,%pkt,%byt,%fl”</code></p>
<p>Please note, that <var>newname</var> must be unique for all formats in <var>fmt</var> as well as <var>csv</var></p> <h3>Tag definition</h3>
<p>The following list contains all tags, which are available to compile the output format:</p>
 <dl> 
<dt><code>%&lt;format&gt;</code></dt> 
<dd>Inserts the predefined format at this position. e.g. %line</dd> 
<dt><code>%cnt</code></dt> 
<dd>Record counter. record numbers are assigned dynamically assigned while reading read from file.</dd> 
<dt><code>%idt</code></dt> 
<dd>Ident string. Source identifier string -i to nfcapd and constant for all flows in a file.</dd> 
<dt><code>%nfv</code></dt> 
<dd>Netflow version.</dd> 
<dt><code>%ts</code></dt> 
<dd>Start Time - first seen</dd> 
<dt><code>%tfs</code></dt> 
<dd>First seen - identical to %ts</dd> 
<dt><code>%tsr</code></dt> 
<dd>Start Time, but in fractional seconds since the epoch (1970-01-01) UNIX format.</dd> 
<dt><code>%tsg</code></dt> 
<dd>Start Time GMT - first seem</dd> 
<dt><code>%te</code></dt> 
<dd>End Time - last seen</dd> 
<dt><code>%ter</code></dt> 
<dd>End Time, in fractional seconds</dd> 
<dt><code>%teg</code></dt> 
<dd>End Time GMT - last seen</dd> 
<dt><code>%tr</code></dt> 
<dd>Time the flow was received by the collector</dd> 
<dt><code>%trr</code></dt> 
<dd>Time the flow was received, in fractional seconds</dd> 
<dt><code>%trg</code></dt> 
<dd>Time GMT the flow was received by the collector</dd> 
<dt><code>%td</code></dt> 
<dd>Duration of flow. Displayed in ddHHMMSS.msec</dd> 
<dt><code>%pr</code></dt> 
<dd>Transort protocol</dd> 
<dt><code>%exp</code></dt> 
<dd>Exporter ID</dd> 
<dt><code>%eng</code></dt> 
<dd>Engine Type/ID</dd> 
<dt><code>%lbl</code></dt> 
<dd>Flowlabel</dd> 
<dt><code>%sa</code></dt> 
<dd>Source Address</dd> 
<dt><code>%da</code></dt> 
<dd>Destination Address</dd> 
<dt><code>%sap</code></dt> 
<dd>Source Address:Port</dd> 
<dt><code>%dap</code></dt> 
<dd>Destination Address:Port</dd> 
<dt><code>%gsap</code></dt> 
<dd>Source Address(country code):Port</dd> 
<dt><code>%gdap</code></dt> 
<dd>Destination Address(country code):Port</dd> 
<dt><code>%sp</code></dt> 
<dd>Source Port</dd> 
<dt><code>%dp</code></dt> 
<dd>Destination Port</dd> 
<dt><code>%minttl</code></dt> 
<dd>IP min ttl</dd> 
<dt><code>%maxttl</code></dt> 
<dd>IP max ttl</dd> 
<dt><code>%ttl</code></dt> 
<dd>IP min/max ttl</dd> 
<dt><code>%it</code></dt> 
<dd>ICMP-type</dd> 
<dt><code>%ic</code></dt> 
<dd>ICMP-code</dd> 
<dt><code>%sn</code></dt> 
<dd>Source Network, mask applied</dd> 
<dt><code>%dn</code></dt> 
<dd>Destination Network, mask applied</dd> 
<dt><code>%nh</code></dt> 
<dd>Next-hop IP Address</dd> 
<dt><code>%nhb</code></dt> 
<dd>BGP Next-hop IP Address</dd> 
<dt><code>%ra</code></dt> 
<dd>Router IP Address</dd> 
<dt><code>%sas</code></dt> 
<dd>Source AS</dd> 
<dt><code>%das</code></dt> 
<dd>Destination AS</dd> 
<dt><code>%nas</code></dt> 
<dd>Next AS</dd> 
<dt><code>%pas</code></dt> 
<dd>Previous AS</dd> 
<dt><code>%in</code></dt> 
<dd>Input Interface num</dd> 
<dt><code>%out</code></dt> 
<dd>Output Interface num</dd> 
<dt><code>%pkt</code></dt> 
<dd>Packets - default input</dd> 
<dt><code>%ipkt</code></dt> 
<dd>Input Packets</dd> 
<dt><code>%opkt</code></dt> 
<dd>Output Packets</dd> 
<dt><code>%byt</code></dt> 
<dd>Bytes - default input</dd> 
<dt><code>%ibyt</code></dt> 
<dd>Input Bytes</dd> 
<dt><code>%obyt</code></dt> 
<dd>Output Bytes</dd> 
<dt><code>%fl</code></dt> 
<dd>Flows</dd> 
<dt><code>%flg</code></dt> 
<dd>TCP Flags</dd> 
<dt><code>%tos</code></dt> 
<dd>Tos - default src</dd> 
<dt><code>%stos</code></dt> 
<dd>Src Tos</dd> 
<dt><code>%dtos</code></dt> 
<dd>Dst Tos</dd> 
<dt><code>%dir</code></dt> 
<dd>Direction: ingress, egress</dd> 
<dt><code>%smk</code></dt> 
<dd>Src mask</dd> 
<dt><code>%dmk</code></dt> 
<dd>Dst mask</dd> 
<dt><code>%fwd</code></dt> 
<dd>Forwarding Status</dd> 
<dt><code>%svln</code></dt> 
<dd>Src vlan label</dd> 
<dt><code>%dvln</code></dt> 
<dd>Dst vlan label</dd> 
<dt><code>%scvln</code></dt> 
<dd>Src customer vlan label</dd> 
<dt><code>%dcvln</code></dt> 
<dd>Dst customer vlan label</dd> 
<dt><code>%ismc</code></dt> 
<dd>Input Src Mac Addr</dd> 
<dt><code>%odmc</code></dt> 
<dd>Output Dst Mac Addr</dd> 
<dt><code>%idmc</code></dt> 
<dd>Input Dst Mac Addr</dd> 
<dt><code>%osmc</code></dt> 
<dd>Output Src Mac Addr</dd> 
<dt><code>%mpls1</code></dt> 
<dd>MPLS label 1</dd> 
<dt><code>%mpls2</code></dt> 
<dd>MPLS label 2</dd> 
<dt><code>%mpls3</code></dt> 
<dd>MPLS label 3</dd> 
<dt><code>%mpls4</code></dt> 
<dd>MPLS label 4</dd> 
<dt><code>%mpls5</code></dt> 
<dd>MPLS label 5</dd> 
<dt><code>%mpls6</code></dt> 
<dd>MPLS label 6</dd> 
<dt><code>%mpls7</code></dt> 
<dd>MPLS label 7</dd> 
<dt><code>%mpls8</code></dt> 
<dd>MPLS label 8</dd> 
<dt><code>%mpls9</code></dt> 
<dd>MPLS label 9</dd> 
<dt><code>%mpls10</code></dt> 
<dd>MPLS label 10</dd> 
<dt><code>%mpls</code></dt> 
<dd>MPLS labels 1-10</dd> 
<dt><code>%bps</code></dt> 
<dd>bps - bits per second</dd> 
<dt><code>%pps</code></dt> 
<dd>pps - packets per second</dd> 
<dt><code>%bpp</code></dt> 
<dd>bps - Bytes per package</dd> 
<dt><code>%sc</code></dt> 
<dd>src IP 2 letter country code</dd> 
<dt><code>%dc</code></dt> 
<dd>dst IP 2 letter country code</dd> 
<dt><code>%sloc</code></dt> 
<dd>src IP geo location info</dd> 
<dt><code>%dloc</code></dt> 
<dd>dst IP geo location info</dd> 
<dt><code>%sasn</code></dt> 
<dd>src AS organisation name</dd> 
<dt><code>%dasn</code></dt> 
<dd>dst AS organisation name</dd> 
<dt><code>%stor</code></dt> 
<dd>src IP 2 letter tor exit info: TX tor exit node</dd> 
<dt><code>%dtor</code></dt> 
<dd>dst IP 2 letter tor exit info: TX tor exit node</dd> 
<dt><code>%n</code></dt> 
<dd>new line char \n</dd> 
<dt><code>%ipl</code></dt> 
<dd>input payload</dd> 
<dt><code>%opl</code></dt> 
<dd>output payload</dd> 
<dt><code>%nbid</code></dt> 
<dd>nbar ID</dd> 
<dt><code>%ja3</code></dt> 
<dd>ja3 hash</dd> 
<dt><code>%sni</code></dt> 
<dd>sni name in tls handshake</dd> 
<dt><code>%nbnam</code></dt> 
<dd>nbar name</dd> 
<dt><code>%odid</code></dt> 
<dd>observation domainID</dd> 
<dt><code>%opid</code></dt> 
<dd>observation pointID  </dd> 
<dt>OpenBSD pflog specific formats</dt> <dd style="width: auto;"> </dd> 
<dt><code>%pfifn</code></dt> 
<dd>pflog interface name</dd> 
<dt><code>%pfact</code></dt> 
<dd>pflog action</dd> 
<dt><code>%pfrea</code></dt> 
<dd>pflog reason</dd> 
<dt><code>%pfdir</code></dt> 
<dd>pflog direction</dd> 
<dt><code>%pfrule</code></dt> 
<dd>pflog rule nr  </dd> 
<dt>NSEL specific formats</dt> <dd style="width: auto;"> </dd> 
<dt><code>%nfc</code></dt> 
<dd>NSEL connection ID</dd> 
<dt><code>%evt</code></dt> 
<dd>NSEL event</dd> 
<dt><code>%xevt</code></dt> 
<dd>NSEL extended event</dd> 
<dt><code>%sgt</code></dt> 
<dd>NSEL Source security group tag</dd> 
<dt><code>%msec</code></dt> 
<dd>NSEL event time in msec</dd> 
<dt><code>%iacl</code></dt> 
<dd>NSEL ingress ACL</dd> 
<dt><code>%eacl</code></dt> 
<dd>NSEL egress ACL</dd> 
<dt><code>%xsa</code></dt> 
<dd>NSEL XLATE src IP address</dd> 
<dt><code>%xda</code></dt> 
<dd>NSEL XLATE dst IP address</dd> 
<dt><code>%xsp</code></dt> 
<dd>NSEL XLATE src port</dd> 
<dt><code>%xdp</code></dt> 
<dd>NSEL SLATE dst port</dd> 
<dt><code>%xsap</code></dt> 
<dd>Xlate Source Address:Port</dd> 
<dt><code>%xdap</code></dt> 
<dd>Xlate Destination Address:Port</dd> 
<dt><code>%uname</code></dt> 
<dd>NSEL user name  </dd> 
<dt>NEL/NAT specific formats</dt> <dd style="width: auto;"> </dd> 
<dt><code>%nevt</code></dt> 
<dd>NAT event - same as %evt</dd> 
<dt><code>%ivrf</code></dt> 
<dd>NAT ingress VRF ID</dd> 
<dt><code>%evrf</code></dt> 
<dd>NAT egress VRF ID</dd> 
<dt><code>%nsa</code></dt> 
<dd>NAT src IP address</dd> 
<dt><code>%nda</code></dt> 
<dd>NAT dst IP address</dd> 
<dt><code>%nsp</code></dt> 
<dd>NAT src port</dd> 
<dt><code>%ndp</code></dt> 
<dd>NAT dst port</dd> 
<dt><code>%pbstart</code></dt> 
<dd>NAT pool block start</dd> 
<dt><code>%pbend</code></dt> 
<dd>NAT pool block end</dd> 
<dt><code>%pbstep</code></dt> 
<dd>NAT pool block step</dd> 
<dt><code>%pbsize</code></dt> 
<dd>NAT pool block size</dd> 
<dt><code>%flid</code></dt> 
<dd>Flow ID</dd> 
<dt><code>%isid</code></dt> 
<dd>Nokia NAT in service ID</dd> 
<dt><code>%osid</code></dt> 
<dd>Nokia NAT out service ID</dd> 
<dt><code>%nats</code></dt> 
<dd>Nokia NAT string  </dd> 
<dt>Nprobe formats</dt> <dd style="width: auto;"> </dd> 
<dt><code>%cl</code></dt> 
<dd>Client latency</dd> 
<dt><code>%sl</code></dt> 
<dd>Server latency</dd> 
<dt><code>%al</code></dt> 
<dd>Application latency</dd>
</dl> <h2>EXAMPLES</h2>
<p><code>nfdump</code> processes files created by any previous version of nfdump 1.6.x with some limitations for versions &lt; 1.6.17. In order to convert flow files to the new 1.7.x binary format use the following command to read//write files:</p>

<p><code>% nfdump -r oldfile -w newfile</code></p>
<p>Print a statistic about the top 20 IP addresses, once sorted by flows and once by bytes</p>

<p><code>% nfdump -r flowfile -s ip/flows/bytes -n 20</code></p>
<p>Print two statistics, one about the source IP and one about the destination IP address limited to flow with either source or destination port 443</p>

<p><code>% nfdump -r flowfile -s srcip/bytes -s dstip/bytes -n 20 'port 443'</code></p>
<p>Print a statistic about the IP pairs, which exchanged most traffic.</p>

<p><code>% nfdump -r flowfile -s record/bytes -A srcip,dstip</code></p>
<p>Print all flows in raw format with a HTTP header in the payload even if flow is not on port 80.</p>

<p><code>% nfdump -r flowfile -o raw “payload regex 'GET|POST'”</code></p>
<p>Print a statistic about all ja3 md5 sums for those flows, which a valid ja3 can be calculated</p>

<p><code>% nfdump -r flowfile -s ja5 -n 0 'payload ja3 defined'</code></p>
<p>Aggregate all flows and write the result back to a binary file, sorted by the start time</p>

<p><code>% nfdump -r flowfile -a -Otstart -w newfile</code></p> <h2>RETURN VALUES</h2>
<p><code>nfdump</code> returns 0 on success and 255 if processing failed.</p> <h2>SEE ALSO</h2>
<p>https://www.iana.org/assignments/ipfix/ipfix.xhtml</p>
<p>https://www.cisco.com/en/US/technologies/tk648/tk362/technologies_white_paper09186a00800a3db9.html</p>
<p><a href="/docs/linux/man/1-nfcapd/">nfcapd</a>(1) nfpcapd(1) <a href="/docs/linux/man/1-sfcapd/">sfcapd</a>(1) geolookup(1)</p> <h2>BUGS</h2>
<p>No software without bugs! Please report any bugs back to me.</p>
