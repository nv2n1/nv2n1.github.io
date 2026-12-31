---
title: "shorewall6-snat(5)"
name: "shorewall6-snat"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-snat/"
description: "snat – Shorewall SNAT/Masquerade definition file"
---

<p>snat – Shorewall SNAT/Masquerade definition file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/snat</code></pre><h2>DESCRIPTION</h2>
<p>This file is used to define dynamic NAT (Masquerading) and to define Source NAT (SNAT). It superseded <b>shorewall-masq</b>[1](5) in Shorewall 5.0.14.</p>

<p><br/>
<b>Warning</b>
</p><p>The entries in this file are order-sensitive. The first entry that matches a particular connection will be the one that is used.</p>
 
<p><br/>
<b>Warning</b>
</p><p>If you have more than one ISP link, adding entries to this file will <b>not</b> force connections to go out through a particular link. You must use entries in <b>shorewall-rtrules</b>[2](5) or PREROUTING entries in <b>shorewall-mangle</b>[3](5) to do that.</p>
 <p>Beginning with Shorewall 5.2.6, the snat file supports two different formats:</p>

<p>1.The SPORT (source port) column is omitted. This is the default unless a &quot;?FORMAT 2&quot; compiler directive is included.</p>

<p>2.The SPORT column immediately follows the DPORT column.</p>
<p>The columns in the file are as follows.</p>
<p><b>ACTION</b></p>
<p>Defines the type of rule to generate. Beginning with Shorewall 5.1.9, with the exception of NFLOG and ULOG, the action may be followed by a colon (&quot;:&quot;) and a <i>log level</i> (see <b>shorewall-logging(5)</b>[4]).</p><p>Choices for ACTION are:</p>
<p><b></b><i>action</i>[+][(<i>parameter</i>,...)][:<i>level</i>]</p>
<p>where <i>action</i> is an action declared in <b><a href="/docs/linux/man/5-shorewall-actions/">shorewall-actions</a>(5)</b>[5] with the <b>nat</b> option. See <b>https://shorewall.org/Actions.html</b>[6] for further information.</p>
<p><b>CONTINUE</b>[+]:<i>level</i></p>
<p>Causes matching packets to be exempted from any following rules in the file.</p>
<p><b>LOG:</b><b></b><i>level</i></p>
<p>Added in Shorewall 5.1.9. Simply log the packet and continue with the next rule.</p>
<p><b>MASQUERADE[+]</b>[([<i>lowport</i>[-<i>highport</i>]][<b>random</b>])][:<i>level</i>]</p>
<p>Causes matching outgoing packages to have their source IP address set to the primary IP address of the interface specified in the DEST column. if <i>lowport</i>-<i>highport</i> is given, that port range will be used to assign a source port. If only <i>lowport</i> is given, that port will be assigned, if possible. If option <b>random</b> is used then port mapping will be randomized. MASQUERADE should only be used when the DEST interface has a dynamic IP address. Otherwise, SNAT should be used and should specify the interface's static address.</p>
<p><b>NFLOG</b>[(<i>nflog-parameters</i>)]</p>
<p>Added in Shorewall 5.1.9. Queues matching packets to a back end logging daemon via a netlink socket then continues to the next rule. See <b>shorewall-logging(5)</b>[4].</p><p>The <i>nflog-parameters</i> are a comma-separated list of up to 3 numbers:</p>

<p>•The first number specifies the netlink group (0-65535). If omitted (e.g., NFLOG(,0,10)) then a value of 0 is assumed.</p>

<p>•The second number specifies the maximum number of bytes to copy. If omitted, 0 (no limit) is assumed.</p>

<p>•The third number specifies the number of log messages that should be buffered in the kernel before they are sent to user space. The default is 1.</p>
<p>NFLOG is similar to<b> LOG:NFLOG</b>[(<i>nflog-parameters</i>)], except that the log level is not changed when this ACTION is used in an action or macro body and the invocation of that action or macro specifies a log level.</p> <p><b>SNAT[+]</b>([<i>address-or-address-range</i>][:<i>lowport</i><b>[-</b><i>highport</i>]][<b>:random</b>][:<b>persistent</b>]|<b>detect</b>)[:<i>level</i>]</p>
<p>If you specify an address here, matching packets will have their source address set to that address. If ADD_SNAT_ALIASES is set to Yes or yes in <b>shorewall.conf</b>[7](5) then Shorewall will automatically add this address to the INTERFACE named in the first column (IPv4 only).</p><p>You may also specify a range of up to 256 IP addresses if you want the SNAT address to be assigned from that range in a round-robin fashion by connection. The range is specified by <i>first.ip.in.range</i>-<i>last.ip.in.range</i>. You may follow the port range with<b> :random</b> in which case assignment of ports from the list will be random. <b>random</b> may also be specified by itself in this column in which case random local port assignments are made for the outgoing connections.</p>
<p>Example: 206.124.146.177-206.124.146.180</p>
<p>You may follow the port range (or <b>:random</b>) with <b>:persistent</b>. This is only useful when an address range is specified and causes a client to be given the same source/destination IP pair.</p>
<p>You may also use the special value <b>detect</b> which causes Shorewall to determine the IP addresses configured on the interface named in the DEST column and substitute them in this column.</p>
<p>DNS Names names are not allowed.</p>
<p>Normally, Netfilter will attempt to retain the source port number. You may cause netfilter to remap the source port by following an address or range (if any) by &quot;:&quot; and a port range with the format <i>lowport</i>-<i>highport</i>. If this is done, you must specify &quot;tcp&quot;, &quot;udp&quot;, &quot;dccp&quot; or &quot;stcp&quot; in the PROTO column.</p>
<p>Examples:</p>
 <pre>        192.0.2.4:5000-6000
        :4000-5000</pre> <p>You may also specify a single port number, which will be assigned to the outgoing connection, if possible.</p> <p><b>ULOG</b>[(<i>ulog-parameters</i>)]</p>
<p>IPv4 only. Added in Shorewall 5.1.9. Queues matching packets to a back end logging daemon via a netlink socket then continues to the next rule. See <b>shorewall-logging(5)</b>[4].</p><p>Similar to<b> LOG:ULOG</b>[(<i>ulog-parameters</i>)], except that the log level is not changed when this ACTION is used in an action or macro body and the invocation of that action or macro specifies a log level.</p> <p>Normally Masq/SNAT rules are evaluated after those for one-to-one NAT (defined in <b>shorewall-nat</b>[8](5)). If you want the rule to be applied before one-to-one NAT rules, follow the action name with &quot;+&quot;: This feature should only be required if you need to insert rules in this file that preempt entries in <b>shorewall-nat</b>[8](5).</p> <p><b>SOURCE</b> (Optional) - [<i>interface</i>|<i>address</i>[<b>,</b><i>address</i>...][<i>exclusion</i>]]</p>
<p>Set of hosts that you wish to masquerade. You can specify this as an <i>address</i> (net or host) or as an <i>interface</i>. Unless you want to perform SNAT in the INPUT chain (see DEST below), if you give the name of an interface (deprecated), the interface must be up before you start the firewall and the Shorewall rules compiler will warn you of that fact. (Shorewall will use your main routing table to determine the appropriate addresses to masquerade).</p><p>The preferred way to specify the SOURCE is to supply one or more host or network addresses separated by comma. You may use ipset names preceded by a plus sign (+) to specify a set of hosts.</p> <p><b>DEST</b> - {<i>interface</i>[<b>:</b><i>digit][,</i><i>interface</i>[<b>:</b><i>digit</i>]]...|$FW}[<b>:</b>[<i>dest-address</i>[<b>,</b><i>dest-address</i>]...[<i>exclusion</i>]]</p>
<p>Outgoing <i>interface</i>s and destination networks. Multiple interfaces may be listed when the ACTION is MASQUERADE, but this is usually just your internet interface. If ADD_SNAT_ALIASES=Yes in <b>shorewall.conf</b>[7](5), you may add &quot;:&quot; and a <i>digit</i> to indicate that you want the alias added with that name (e.g., eth0:0). This will allow the alias to be displayed with ifconfig. <b>That is the only use for the alias name; it may not appear in any other place in your Shorewall configuration.</b></p><p>Beginning with Shorewall 5.1.12, SNAT may be performed in the nat table's INPUT chain by specifying $FW rather than one or more interfaces.</p>
<p>Each interface must match an entry in <b>shorewall-interfaces</b>[9](5). Shorewall allows loose matches to wildcard entries in <b>shorewall-interfaces</b>[9](5). For example, ppp0 in this file will match a <b>shorewall-interfaces</b>[9](5) entry that defines ppp+.</p>
<p>Where <b>more that one internet provider share a single interface</b>[10], the provider is specified by including the provider name or number in parentheses:</p>
 <pre>        eth0(Avvanta)</pre> <p>In that case, you will want to specify the interface's address for that provider as the SNAT parameter.</p>
<p>The interface may be qualified by adding the character &quot;:&quot; followed by a comma-separated list of destination host or subnet addresses to indicate that you only want to change the source IP address for packets being sent to those particular destinations. Exclusion is allowed (see <b>shorewall-exclusion</b>[11](5)) as are ipset names preceded by a plus sign '+';</p>
<p>If you wish to inhibit the action of ADD_SNAT_ALIASES for this entry then include the &quot;:&quot; but omit the digit:</p>
 <pre>        eth0(Avvanta):
        eth2::192.0.2.32/27</pre> <p>Comments may be attached to Netfilter rules generated from entries in this file through the use of ?COMMENT lines. These lines begin with ?COMMENT; the remainder of the line is treated as a comment which is attached to subsequent rules until another ?COMMENT line is found or until the end of the file is reached. To stop adding comments to rules, use a line containing only ?COMMENT.</p> <p><b>PROTO</b> (Optional) - {<b>-</b>|[!]{<i>protocol-name</i>|<i>protocol-number</i>}[,...]|+<i>ipset</i>}</p>
<p>If you wish to restrict this entry to a particular protocol then enter the protocol name (from <a href="/docs/linux/man/5-protocols/">protocols</a>(5)) or number here. See <b><a href="/docs/linux/man/5-shorewall-rules/">shorewall-rules</a>(5)</b>[12] for details.</p><p>Beginning with Shorewall 4.5.12, this column can accept a comma-separated list of protocols.</p>
<p>Beginning with Shorewall 4.6.0, an <i>ipset</i> name can be specified in this column. This is intended to be used with bitmap:port ipsets.</p> <p><b>{PORT|DPORT}</b> (Optional) - {-|[!]<i>port-name-or-number</i>[,<i>port-name-or-number</i>]...|+<i>ipset</i>}</p>
<p>The column was renamed to DPORT in Shorewall 5.2.6. Beginning with that release, both PORT and DPORT are accepted in the alternative input format,</p><p>If the PROTO column specifies TCP (6), UDP (17), DCCP (33), SCTP (132) or UDPLITE (136) then you may list one or more port numbers (or names from <a href="/docs/linux/man/5-services/">services</a>(5)) or port ranges separated by commas.</p>
<p>Port ranges are of the form <i>lowport</i>:<i>highport</i>.</p>
<p>Beginning with Shorewall 4.6.0, an <i>ipset</i> name can be specified in this column. This is intended to be used with bitmap:port ipsets.</p> <p><b>SPORT {-|[!]</b><b></b><i>port-name-or-number</i><b>[,</b><b></b><i>port-name-or-number</i><b>]...|+</b><b></b><i>ipset</i><b>}</b></p>
<p>FORMAT 2 only.</p><p>If the PROTO column specifies TCP (6), UDP (17), DCCP (33), SCTP (132) or UDPLITE (136) then you may list one or more port numbers (or names from <a href="/docs/linux/man/5-services/">services</a>(5)) or port ranges separated by commas.</p>
<p>Port ranges are of the form <i>lowport</i>:<i>highport</i>.</p>
<p>An <i>ipset</i> name can be specified in this column. This is intended to be used with bitmap:port ipsets.</p> <p><b>IPSEC</b> (Optional) - [<i>option</i>[<b>,</b><i>option</i>]...]</p>
<p>If you specify a value other than &quot;-&quot; in this column, you must be running kernel 2.6 and your kernel and iptables must include policy match support.</p><p>Comma-separated list of options from the following. Only packets that will be encrypted via an SA that matches these options will have their source address changed.</p>
<p><b>reqid=</b><i>number</i></p>
<p>where <i>number</i> is specified using <a href="/docs/linux/man/8-setkey/">setkey</a>(8) using the 'unique:<i>number</i> option for the SPD level.</p>
<p><b>spi=</b>&lt;number&gt;</p>
<p>where <i>number</i> is the SPI of the SA used to encrypt/decrypt packets.</p>
<p><b>proto=</b><b>ah</b>|<b>esp</b>|<b>ipcomp</b></p>
<p>IPSEC Encapsulation Protocol</p>
<p><b>mss=</b><i>number</i></p>
<p>sets the MSS field in TCP packets</p>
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
<p><b>yes</b></p>
<p>When used by itself, causes all traffic that will be encrypted/encapsulated to match the rule.</p> <p><b>MARK</b> - [<b>!</b>]<i>value</i>[/<i>mask</i>][<b>:C</b>]</p>
<p>Defines a test on the existing packet or connection mark. The rule will match only if the test returns true.</p><p>If you don't want to define a test but need to specify anything in the following columns, place a &quot;-&quot; in this field.</p>
<p>!</p>
<p>Inverts the test (not equal)</p>
<p><i>value</i></p>
<p>Value of the packet or connection mark.</p>
<p><i>mask</i></p>
<p>A mask to be applied to the mark before testing.</p>
<p><b>:C</b></p>
<p>Designates a connection mark. If omitted, the packet mark's value is tested.</p> <p><b>USER</b> (Optional) - [<b>!</b>][<i>user-name-or-number</i>][<b>:</b><i>group-name-or-number</i>][<b>+</b><i>program-name</i>]</p>
<p>This column was formerly labelled USER/GROUP.</p><p>Only locally-generated connections will match if this column is non-empty.</p>
<p>When this column is non-empty, the rule matches only if the program generating the output is running under the effective <i>user</i> and/or <i>group</i> specified (or is NOT running under that id if &quot;!&quot; is given).</p>
<p>Examples:</p>
<p>joe</p>
<p>program must be run by joe</p>
<p>:kids</p>
<p>program must be run by a member of the 'kids' group</p>
<p>!:kids</p>
<p>program must not be run by a member of the 'kids' group</p>
<p>+upnpd</p>
<p>#program named upnpd</p>
<p><br/>
<b>Important</b>
<br/>
The ability to specify a program name was removed from Netfilter in kernel version 2.6.14.</p> <p><b>SWITCH - [!]</b><b></b><i>switch-name</i><b>[={0|1}]</b></p>
<p>Added in Shorewall 4.5.1 and allows enabling and disabling the rule without requiring <b>shorewall restart</b>.</p><p>The rule is enabled if the value stored in /proc/net/nf_condition/<i>switch-name</i> is 1. The rule is disabled if that file contains 0 (the default). If '!' is supplied, the test is inverted such that the rule is enabled if the file contains 0.</p>
<p>Within the <i>switch-name</i>, '@0' and '@{0}' are replaced by the name of the chain to which the rule is a added. The <i>switch-name</i> (after '@...' expansion) must begin with a letter and be composed of letters, decimal digits, underscores or hyphens. Switch names must be 30 characters or less in length.</p>
<p>Switches are normally <b>off</b>. To turn a switch <b>on</b>:</p>
<p><b>echo 1 &gt;</b>
<br/>
<b> /proc/net/nf_condition/</b><b></b><i>switch-name</i></p><p>To turn it <b>off</b> again:</p><p><b>echo 0 &gt;</b>
<br/>
<b> /proc/net/nf_condition/</b><b></b><i>switch-name</i></p><p>Switch settings are retained over <b>shorewall restart</b>.</p><p>Beginning with Shorewall 4.5.10, when the <i>switch-name</i> is followed by <b>=0</b> or <b>=1</b>, then the switch is initialized to off or on respectively by the <b>start</b> command. Other commands do not affect the switch setting.</p> <p><b>ORIGDEST</b> - [<b>-</b>|<i>address</i>[,<i>address</i>]...[<i>exclusion</i>]|<i>exclusion</i>]</p>
<p>(Optional) Added in Shorewall 4.5.6. This column may be included and may contain one or more addresses (host or network) separated by commas. Address ranges are not allowed. When this column is supplied, rules are generated that require that the original destination address matches one of the listed addresses. It is useful for specifying that SNAT should occur only for connections that were acted on by a DNAT when they entered the firewall.</p><p>This column was formerly labelled ORIGINAL DEST.</p> <p><b>PROBABILITY</b> - [<i>probability</i>]</p>
<p>Added in Shorewall 5.0.0. When non-empty, requires the Statistics Match capability in your kernel and ip6tables and causes the rule to match randomly but with the given <i>probability</i>. The <i>probability</i> is a number 0 &lt; <i>probability</i> &lt;= 1 and may be expressed at up to 8 decimal points of precision.</p> <h2>EXAMPLES</h2>
<p>IPv4 Example 1:</p>
<p>You have a simple masquerading setup where eth0 connects to a DSL or cable modem and eth1 connects to your local network with subnet 192.168.0.0/24.</p><p>Your entry in the file will be:</p>
 <pre>        #ACTION    SOURCE              DEST
        MASQUERADE 192.168.0.0/24      eth0</pre> <p>IPv4 Example 2:</p>
<p>You add a router to your local network to connect subnet 192.168.1.0/24 which you also want to masquerade. You then add a second entry for eth0 to this file:</p> <pre>        #ACTION    SOURCE              DEST
        MASQUERADE 192.168.0.0/24      eth0
        MASQUERADE 192.168.1.0/24      eth0</pre> <p>IPv4 Example 3:</p>
<p>You want all outgoing traffic from 192.168.1.0/24 through eth0 to use source address 206.124.146.176 which is NOT the primary address of eth0. You want 206.124.146.176 to be added to eth0 with name eth0:0.</p> <pre>        #ACTION                 SOURCE          DEST
        SNAT(206.124.146.176)   192.168.1.0/24  eth0:0</pre> <p>IPv4 Example 4:</p>
<p>You want all outgoing SMTP traffic entering the firewall from 172.20.1.0/29 to be sent from eth0 with source IP address 206.124.146.177. You want all other outgoing traffic from 172.20.1.0/29 to be sent from eth0 with source IP address 206.124.146.176.</p> <pre>        #INTERFACE   SOURCE           ADDRESS         PROTO   DPORT
        eth0         172.20.1.0/29    206.124.146.177 tcp     smtp
        eth0         172.20.1.0/29    206.124.146.176</pre>  <pre>        #ACTION                 SOURCE          DEST        PROTO     PORT
        SNAT(206.124.146.177)   172.20.1.0/29   eth0        tcp       smtp
        SNAT(206.124.146.176)   172.20.1.0/29   eth0</pre> 
<p><br/>
<b>Warning</b>
<br/>
The order of the above two rules is significant!</p> <p>IPv4 Example 5:</p>
<p>Connections leaving on eth0 and destined to any host defined in the ipset <i>myset</i> should have the source IP address changed to 206.124.146.177.</p> <pre>        #ACTION                 SOURCE          DEST
        SNAT(206.124.146.177)   -               eth0:+myset[dst]</pre> <p>IPv4 Example 6:</p>
<p>SNAT outgoing connections on eth0 from 192.168.1.0/24 randomly to addresses 1.1.1.1, 1.1.1.3, and 1.1.1.9 (Shorewall 5.0.0 and later).</p> <pre>/etc/shorewall/snat:
       #ACTION                 SOURCE          DEST
       SNAT(1.1.1.1)           192.168.1.0/24  eth0  { probability=0.33 }
       SNAT(1.1.1.3)           192.168.1.0/24  eth0  { probability=0.50 }
       SNAT(1.1.1.9)           192.168.1.0/24  eth0</pre> <p>IPv6 Example 1:</p>
<p>You have a simple 'masquerading' setup where eth0 connects to a DSL or cable modem and eth1 connects to your local network with subnet 2001:470:b:787::0/64</p><p>Your entry in the file will be:</p>
 <pre>        #ACTION      SOURCE                  DEST
        MASQUERADE   2001:470:b:787::0/64    eth0</pre> <p>IPv6 Example 2:</p>
<p>Your sit1 interface has two public IP addresses: 2001:470:a:227::1 and 2001:470:b:227::1. You want to use the iptables statistics match to masquerade outgoing connections evenly between these two addresses.</p> <pre>/etc/shorewall/snat:
       #ACTION                      SOURCE     DEST
       SNAT(2001:470:a:227::1)      ::/0       sit1              { probability=0.50 }
       SNAT(2001:470:a:227::2)      ::/0       sit</pre> <h2>FILES</h2>
<p>/etc/shorewall/snat</p>
<p>/etc/shorewall6/snat</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[13]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall-masq</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-masq.html</p>
<dl> 
<dt> 2.</dt> 
<dd>shorewall-rtrules</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-rtrules.html</p>
<dl> 
<dt> 3.</dt> 
<dd>shorewall-mangle</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-mangle.html</p>
<dl> 
<dt> 4.</dt> 
<dd>shorewall-logging(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-logging.html</p>
<dl> 
<dt> 5.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-actions/">shorewall-actions</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-actions.html</p>
<dl> 
<dt> 6.</dt> 
<dd>https://shorewall.org/Actions.html</dd>
</dl>
<p>https://shorewall.org/Actions.html</p>
<dl> 
<dt> 7.</dt> 
<dd>shorewall.conf</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
<dl> 
<dt> 8.</dt> 
<dd>shorewall-nat</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-nat.html</p>
<dl> 
<dt> 9.</dt> 
<dd>shorewall-interfaces</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-interfaces.html</p>
<dl> 
<dt>10.</dt> 
<dd>more that one internet provider share a single interface</dd>
</dl>
<p>https://shorewall.org/4.4/MultiISP.html#Shared</p>
<dl> 
<dt>11.</dt> 
<dd>shorewall-exclusion</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-exclusion.html</p>
<dl> 
<dt>12.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-rules/">shorewall-rules</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-rules.html</p>
<dl> 
<dt>13.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
