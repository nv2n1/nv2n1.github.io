---
title: "shorewall6-tcfilters(5)"
name: "shorewall6-tcfilters"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-tcfilters/"
description: "tcfilters – Shorewall u32/basic classifier rules file"
---

<p>tcfilters – Shorewall u32/basic classifier rules file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/tcfilters</code></pre><h2>DESCRIPTION</h2>
<p>Entries in this file cause packets to be classified for traffic shaping.</p>
<p>Beginning with Shorewall 4.4.15, the file may contain entries for both IPv4 and IPv6. By default, all rules apply to IPv4 but that can be changed by inserting a line as follows:</p>
<p>IPV4</p>
<p>Following entries apply to IPv4.</p>
<p>IPV6</p>
<p>Following entries apply to IPv6</p>
<p>ALL</p>
<p>Following entries apply to both IPv4 and IPv6. Each entry is processed twice; once for IPv4 and once for IPv6.</p>
<p>The columns in the file are as follows (where the column name is followed by a different name in parentheses, the different name is used in the alternate specification syntax).</p>
<p><b>CLASS</b> - <i>interface</i><b>:</b><i>class</i></p>
<p>The name or number of an interface defined in <b>shorewall-tcdevices</b>[1](5) followed by a <i>class</i> number defined for that interface in <b>shorewall-tcclasses</b>[2](5).</p>
<p><b>SOURCE</b> - {<b>-</b>|<i>address</i>|+<i>ipset</i>}</p>
<p>Source of the packet. May be a host or network <i>address</i>. DNS names are not allowed. Beginning with Shorewall 4.6.0, an ipset name (prefixed with '+') may be used if your kernel and ip6tables have the Basic Ematch capability and you set BASIC_FILTERS=Yes in <b>shorewall.conf (5)</b>[3]. The ipset name may optionally be followed by a number or a comma separated list of src and/or dst enclosed in square brackets ([...]). See <b><a href="/docs/linux/man/5-shorewall-ipsets/">shorewall-ipsets</a>(5)</b>[4] for details.</p>
<p><b>DEST</b> - {<b>-</b>|<i>address</i>|+<i>ipset</i>}</p>
<p>Destination of the packet. May be a host or network <i>address</i>. DNS names are not allowed. Beginning with Shorewall 4.6.0, an ipset name (prefixed with '+') may be used if your kernel and ip6tables have the Basic Ematch capability and you set BASIC_FILTERS=Yes in <b>shorewall.conf (5)</b>[3]. The ipset name may optionally be followed by a number or a comma separated list of src and/or dst enclosed in square brackets ([...]). See <b><a href="/docs/linux/man/5-shorewall-ipsets/">shorewall-ipsets</a>(5)</b>[4] for details.</p><p>You may exclude certain hosts from the set already defined through use of an <i>exclusion</i> (see <b>shorewall-exclusion</b>[5](5)).</p> <p><b>PROTO</b> - {<b>-</b>|{<i>protocol-number</i>|<i>protocol-name</i>|<b>all}[,...]}</b></p>
<p>Protocol.</p><p>Beginning with Shorewall 4.5.12, this column can accept a comma-separated list of protocols.</p> <p><b>DPORT</b> - [<b>-</b>|<i>port-name-or-number</i>]</p>
<p>Optional destination Ports. A Port name (from <a href="/docs/linux/man/5-services/">services</a>(5)) or a <i>port number</i>; if the protocol is <b>icmp</b>, this column is interpreted as the destination icmp-type(s).</p><p>This column was previously labelled DEST PORT(S).</p> <p><b>SPORT</b> - [<b>-</b>|<i>port-name-or-number</i>]</p>
<p>Optional source port.</p><p>This column was previously labelled SOURCE PORT(S).</p> <p><b>TOS</b> (Optional) - [<b>-</b>|<i>tos</i>]</p>
<p>Specifies the value of the TOS field. The <i>tos</i> value can be any of the following:</p>
<p>•<b>tos-minimize-delay</b></p>

<p>•<b>tos-maximize-throughput</b></p>

<p>•<b>tos-maximize-reliability</b></p>

<p>•<b>tos-minimize-cost</b></p>

<p>•<b>tos-normal-service</b></p>

<p>•<i>hex-number</i></p>

<p>•<i>hex-number</i>/<i>hex-number</i></p>
<p>The <i>hex-number</i>s must be exactly two digits (e.g., 0x04)x.</p> <p><b>LENGTH</b> - [<b>-</b>|<i>number</i>]</p>
<p>Optional - Must be a power of 2 between 32 and 8192 inclusive. Packets with a total length that is strictly less than the specified <i>number</i> will match the rule.</p>
<p><b>PRIORITY</b> - [<b>-</b>|<i>priority</i>]</p>
<p>Added in Shorewall 4.5.8. Specifies the rule <i>priority</i>. The <i>priority</i> value must be &gt; 0 and &lt;= 65535.</p><p>When a <i>priority</i> is not given:</p>

<p>•For Shorewall versions prior to 4.5.8 - all filters have priority 10.</p>

<p>•For Shorewall 4.5.8 and later - for each device, the compiler maintains a high-water priority with an initial value of 0. When a filter has no <i>priority</i>, the high-water priority is incremented by 1 and assigned to the filter. When a <i>priority</i> greater than the high-water priority is entered in this column, the high-water priority is set to the specified <i>priority</i>. An attempt to assign a priority value greater than 65535 (explicitly or implicitly) raises an error.</p>
<p>The default priority values used by other Shorewall-generated filters are as follows:</p>

<p>•Classify by packet mark - ( <i>class priority</i> &lt;&lt; 8 ) | 20.</p>

<p>•Ingress policing - 10</p>

<p>•Simple TC ACK packets - 1</p>

<p>•Complex TC ACK packets - ( <i>class priority</i> &lt;&lt; 8 ) | 10.</p>

<p>•Classify by TOS - ( <i>class priority</i> &lt;&lt; 8 ) | 15.</p>

<p>•Class with 'occurs' - 65535</p> <h2>EXAMPLE</h2>
<p>IPv4 Example 1:</p>
<p>Place all 'ping' traffic on interface 1 in class 10. Note that ALL cannot be used because IPv4 ICMP and IPv6 ICMP are two different protocols.</p> <pre>       #CLASS    SOURCE    DEST         PROTO   DPORT
       IPV4
       1:10      0.0.0.0/0 0.0.0.0/0    icmp    echo-request
       1:10      0.0.0.0/0 0.0.0.0/0    icmp    echo-reply
       IPV6
       1:10      ::/0      ::/0         icmp6   echo-request
       1:10      ::/0      ::/0         icmp6   echo-reply</pre> <p>IPv4 Example 2:</p>
<p>Add two filters with priority 10 (Shorewall 4.5.8 or later).</p> <pre>       #CLASS    SOURCE    DEST         PROTO   DPORT           PRIORITY
       IPV4
       1:10      0.0.0.0/0 0.0.0.0/0    icmp    echo-request    10
       1:10      0.0.0.0/0 0.0.0.0/0    icmp    echo-reply      10</pre> <p>IPv6 Example 1:</p>
<p>Add two filters with priority 10 (Shorewall 4.5.8 or later).</p> <pre>       #CLASS    SOURCE    DEST         PROTO   DPORT           PRIORITY
       IPV6
       1:10      ::/0      ::/0         icmp    echo-request    10
       1:10      ::/0      ::/0         icmp    echo-reply      10</pre> <h2>FILES</h2>
<p>/etc/shorewall/tcfilters</p>
<p>/etc/shorewall6/tcfilters</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/traffic_shaping.htm</b>[6]</p>
<p><b>https://shorewall.org/MultiISP.html</b>[7]</p>
<p><b>https://shorewall.org/PacketMarking.html</b>[8]</p>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[9]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall-tcdevices</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tcdevices.html</p>
<dl> 
<dt> 2.</dt> 
<dd>shorewall-tcclasses</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tcclasses.html</p>
<dl> 
<dt> 3.</dt> 
<dd>shorewall.conf (5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
<dl> 
<dt> 4.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-ipsets/">shorewall-ipsets</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-ipsets.html</p>
<dl> 
<dt> 5.</dt> 
<dd>shorewall-exclusion</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-exclusion.html</p>
<dl> 
<dt> 6.</dt> 
<dd>https://shorewall.org/traffic_shaping.htm</dd>
</dl>
<p>https://shorewall.org/traffic_shaping.htm</p>
<dl> 
<dt> 7.</dt> 
<dd>https://shorewall.org/MultiISP.html</dd>
</dl>
<p>https://shorewall.org/MultiISP.html</p>
<dl> 
<dt> 8.</dt> 
<dd>https://shorewall.org/PacketMarking.html</dd>
</dl>
<p>https://shorewall.org/PacketMarking.html</p>
<dl> 
<dt> 9.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
