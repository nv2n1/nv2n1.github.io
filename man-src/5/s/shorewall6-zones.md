---
title: "shorewall6-zones(5)"
name: "shorewall6-zones"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-zones/"
description: "zones – Shorewall zone declaration file"
---

<p>zones – Shorewall zone declaration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall/zones</code></pre><h2>DESCRIPTION</h2>
<p>The /etc/shorewall/zones file declares your network zones. You specify the hosts in each zone through entries in /etc/shorewall/interfaces or /etc/shorewall/hosts.</p>
<p>The columns in the file are as follows (where the column name is followed by a different name in parentheses, the different name is used in the alternate specification syntax).</p>
<p><b>ZONE</b> - <i>zone</i>[<b>:</b><i>parent-zone</i>[<b>,</b><i>parent-zone</i>]...]</p>
<p>Name of the <i>zone</i>. Must start with a letter and consist of letters, digits or '_'. The names &quot;all&quot;, &quot;none&quot;, &quot;any&quot;, &quot;SOURCE&quot; and &quot;DEST&quot; are reserved and may not be used as zone names. The maximum length of a zone name is determined by the setting of the LOGFORMAT option in <b>shorewall.conf</b>[1](5). With the default LOGFORMAT, zone names can be at most 5 characters long. The maximum length of an iptables log prefix is 29 bytes. As explained in <b>shorewall.conf</b>[1] (5), the legacy default LOGPREFIX formatting string is “Shorewall:%s:%s:” where the first %s is replaced by the chain name and the second is replaced by the disposition.</p>
<p>•The &quot;Shorewall:%s:%s:&quot; formatting string has 12 fixed characters (&quot;Shorewall&quot; and three colons).</p>

<p>•The longest of the standard dispositions are ACCEPT and REJECT which have 6 characters each.</p>

<p>•The canonical name for the chain containing the rules for traffic going from zone 1 to zone 2 is &quot;&lt;zone 1&gt;2&lt;zone 2&gt;&quot; or &quot;&lt;zone 1&gt;-&lt;zone 2&gt;&quot;.</p>

<p>•So if M is the maximum zone name length, such chains can have length 2*M + 1.</p><p>12 + 6 + 2*M + 1 = 29 which reduces to</p>
<p>2*M = 29 - 12 - 6 - 1 = 10 or</p>
<p>M = 5</p> <p>In Shorewall 5.1.0, the LOGFORMAT in the default and sample shorewall.conf files was changed to &quot;%s:%s &quot;.</p>

<p>•That formatting string has 2 fixed characters (&quot;:&quot; and a space).</p>

<p>•So the maximum zone name length M is calculated as:</p><p>2 + 6 + 2*M + 1 = 29</p>
<p>2M = 29 - 2 - 6 - 1 = 20</p>
<p>M = 10</p>
<p>The order in which Shorewall matches addresses from packets to zones is determined by the order of zone declarations. Where a zone is nested in one or more other zones, you may either ensure that the nested zone precedes its parents in this file, or you may follow the (sub)zone name by &quot;:&quot; and a comma-separated list of the parent zones. The parent zones must have been declared in earlier records in this file. See <b>shorewall-nesting</b>[2](5) for additional information.</p><p>Example:</p>
 <pre>#ZONE     TYPE     OPTIONS         IN OPTIONS        OUT OPTIONS
a         ip
b         ip
c:a,b     ip</pre> <p>Currently, Shorewall uses this information to reorder the zone list so that parent zones appear after their subzones in the list. The IMPLICIT_CONTINUE option in <b>shorewall.conf</b>[1](5) can also create implicit CONTINUE policies to/from the subzone.</p>
<p>Where an <b>ipsec</b> zone is explicitly included as a child of an <b>ip</b> zone, the ruleset allows CONTINUE policies (explicit or implicit) to work as expected.</p>
<p>In the future, Shorewall may make additional use of nesting information.</p> <p><b>TYPE</b></p> <p><b>ip</b></p>
<p>This is the standard Shorewall zone type and is the default if you leave this column empty or if you enter &quot;-&quot; in the column. Communication with some zone hosts may be encrypted. Encrypted hosts are designated using the 'ipsec' option in <b>shorewall-hosts</b>[3](5). For clarity, this zone type may be specified as <b>ipv4</b> in IPv4 configurations and <b>ipv6</b> in IPv6 configurations.</p>
<p><b>ipsec</b></p>
<p>Communication with all zone hosts is encrypted. Your kernel and iptables must include policy match support. For clarity, this zone type may be specified as <b>ipsec4</b> in IPv4 configurations and <b>ipsec6</b> in IPv6 configurations.</p>
<p><b>firewall</b></p>
<p>Designates the firewall itself. You must have exactly one 'firewall' zone. No options are permitted with a 'firewall' zone. The name that you enter in the ZONE column will be stored in the shell variable $FW which you may use in other configuration files to designate the firewall zone.</p>
<p><b>bport</b></p>
<p>The zone is associated with one or more ports on a single bridge. For clarity, this zone type may be specified as <b>bport4</b> in IPv4 configurations and <b>bport6</b> in IPv6 configurations.</p>
<p><b>vserver</b></p>
<p>Added in Shorewall 4.4.11 Beta 2 - A zone composed of Linux-vserver guests. The zone contents must be defined in <b>shorewall-hosts</b>[3] (5).</p><p>Vserver zones are implicitly handled as subzones of the firewall zone.</p> <p><b>loopback</b></p>
<p>Added in Shorewall 4.5.17.</p><p>Normally, Shorewall treats the loopback interface (lo) in the following way:</p>

<p>•By default, all traffic through the interface is ACCEPTed.</p>

<p>•If a $FW -&gt; $FW policy is defined or $FW -&gt; $FW rules are defined, they are placed in a chain named ${FW}2${F2} or ${FW}-${FW} (e.g., 'fw2fw' or 'fw-fw' ) depending on the ZONE2ZONE setting in <b>shorewall.conf</b>[1](5).</p>

<p>•$FW -&gt; $FW traffic is only filtered in the OUTPUT chain.</p>
<p>By defining a <b>loopback</b> zone and associating it with the loopback interface in <a href="/docs/linux/man/5-shorewall-interfaces/">shorewall-interfaces</a>(5), you can effect a slightly different model. Suppose that the <b>loopback</b> zone name is 'local'; then:</p>

<p>•Both $FW -&gt; local and local -&gt; $FW chains are created.</p>

<p>•The $FW -&gt; local and local -&gt; $FW policies may be different.</p>

<p>•Both $FW -&gt; local and local -&gt; $FW rules may be specified.</p>
<p>Rules to/from the <b>loopback</b> zone and any zone other than the firewall zone are ignored with a warning.</p>
<p><b>loopback</b> zones may be nested within other <b>loopback</b> zones.</p> <p>local</p>
<p>Added in Shorewall 4.5.17. <b>local</b> is the same as <b>ipv4</b> with the exception that the zone is only accessible from the <b>firewall</b> and <b>vserver</b> zones.</p> <p><b>OPTIONS, IN OPTIONS and OUT OPTIONS</b> (options, in_options, out_options) - [<i>option</i>[<b>,</b><i>option</i>]...]</p>
<p>A comma-separated list of options. With the exception of the <b>mss</b> and <b>blacklist</b> options, these only apply to TYPE <b>ipsec</b> zones.</p><p><b>dynamic_shared</b></p>
<p>Added in Shorewall 4.5.9. May only be specified in the OPTIONS column and indicates that only a single ipset should be created for this zone if it has multiple dynamic entries in <b>shorewall-hosts</b>[3](5). Without this option, a separate ipset is created for each interface.</p>
<p><b>reqid=</b><i>number</i></p>
<p>where <i>number</i> is specified using <a href="/docs/linux/man/8-setkey/">setkey</a>(8) using the 'unique:<i>number</i> option for the SPD level.</p>
<p><b>spi=</b>&lt;number&gt;</p>
<p>where <i>number</i> is the SPI of the SA used to encrypt/decrypt packets.</p>
<p><b>proto=</b><b>ah</b>|<b>esp</b>|<b>ipcomp</b></p>
<p>IPSEC Encapsulation Protocol</p>
<p><b>mss=</b><i>number</i></p>
<p>sets the MSS field in TCP packets. If you supply this option, you should also set FASTACCEPT=No in <b>shorewall.conf</b>[1](5) to insure that both the SYN and SYN,ACK packets have their MSS field adjusted.</p>
<p><b>mode=</b><b>transport</b>|<b>tunnel</b></p>
<p>IPSEC mode</p>
<p><b>tunnel-src=</b><i>address</i>[/<i>mask</i>]</p>
<p>only available with mode=tunnel</p>
<p><b>tunnel-dst=</b><i>address</i>[/<i>mask</i>]</p>
<p>only available with mode=tunnel</p>
<p><b>strict</b></p>
<p>Means that packets must match all rules.</p>
<p><b>next</b></p>
<p>Separates rules; can only be used with strict</p>
<p>The options in the OPTIONS column are applied to both incoming and outgoing traffic. The IN OPTIONS are applied to incoming traffic (in addition to OPTIONS) and the OUT OPTIONS are applied to outgoing traffic.</p>
<p>If you wish to leave a column empty but need to make an entry in a following column, use &quot;-&quot;.</p> <h2>FILES</h2>
<p>/etc/shorewall/zones</p>
<p>/etc/shorewall6/zones</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/Multiple_Zones.html</b>[4].</p>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[5]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall.conf</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
<dl> 
<dt> 2.</dt> 
<dd>shorewall-nesting</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-nesting.html</p>
<dl> 
<dt> 3.</dt> 
<dd>shorewall-hosts</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-hosts.html</p>
<dl> 
<dt> 4.</dt> 
<dd>https://shorewall.org/Multiple_Zones.html</dd>
</dl>
<p>https://shorewall.org/Multiple_Zones.html</p>
<dl> 
<dt> 5.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
