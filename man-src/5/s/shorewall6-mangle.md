---
title: "shorewall6-mangle(5)"
name: "shorewall6-mangle"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-mangle/"
description: "mangle – Shorewall Packet marking/mangling rules file"
---

<p>mangle – Shorewall Packet marking/mangling rules file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/mangle</code></pre><h2>DESCRIPTION</h2>
<p>This file was introduced in Shorewall 4.6.0 and replaces <b><a href="/docs/linux/man/5-shorewall-tcrules/">shorewall-tcrules</a>(5)</b>[1]. This file is only processed by the compiler if:</p>
<p>Entries in this file cause packets to be marked as a means of classifying them for traffic control or policy routing.</p>

<p><br/>
<b>Important</b>
</p><p>Unlike rules in the <b>shorewall-rules</b>[2](5) file, evaluation of rules in this file will continue after a match. So the final mark for each packet will be the one assigned by the LAST tcrule that matches.</p>
<p>If you use multiple internet providers with the 'track' option, in /etc/shorewall/providers be sure to read the restrictions at <b>https://shorewall.org/MultiISP.html</b>[3].</p>
 <p>The columns in the file are as follows (where the column name is followed by a different name in parentheses, the different name is used in the alternate specification syntax).</p>
<p><b>ACTION</b> - <i>command</i>[(<i>parameters</i>)][:<i>chain-designator</i>]</p>
<p>The <i>chain-designator </i>indicates the Netfilter chain that the entry applies to and may be one of the following:</p><p>P</p>
<p>PREROUTING chain.</p>
<p>F</p>
<p>FORWARD chain.</p>
<p>T</p>
<p>POSTROUTING chain.</p>
<p>I</p>
<p>INPUT chain.</p>
<p>NP</p>
<p>PREROUTING chain in the nat table.</p>
<p>NI</p>
<p>INPUT chain in the nat table.</p>
<p>NO</p>
<p>OUTPUT chain in the nat table.</p>
<p>NT</p>
<p>POSTROUTING chain in the nat table.</p>
<p>The nat table designators were added in Shorewall 5.2.1. When a nat table designator is given, only the CONNMARK, MARK, SAVE and RESTORE commands may be used.</p>
<p>Unless otherwise specified for the particular <i>command</i>, the default chain is PREROUTING when MARK_IN_FORWARD_CHAIN=No in <b><a href="/docs/linux/man/5-shorewall-conf/">shorewall.conf</a>(5)</b>[4], and FORWARD when MARK_IN_FORWARD_CHAIN=Yes.</p>
<p>A <i>chain-designator</i> may not be specified if the SOURCE or DEST columns begin with '$FW'. When the SOURCE is $FW, the generated rule is always placed in the OUTPUT chain. If DEST is '$FW', then the rule is placed in the INPUT chain. Additionally, a <i>chain-designator</i> may not be specified in an action body.</p>
<p>Where a command takes parameters, those parameters are enclosed in parentheses (&quot;(....)&quot;) and separated by commas.</p>
<p>The <i>command</i> may be one of the following.</p>
<p><b></b><i>action</i><b>[([</b><b></b><i>param</i><b>[,...])]</b></p>
<p>Added in Shorewall 5.0.7. <i>action</i> must be an action declared with the <b>mangle</b> option in <b><a href="/docs/linux/man/5-shorewall-actions/">shorewall-actions</a>(5)</b>[5]. If the action accepts parameters, they are specified as a comma-separated list within parentheses following the <i>action</i> name.</p>
<p><b>ADD(</b><b></b><i>ipset</i><b>:</b><b></b><i>flags</i><b>)</b></p>
<p>Added in Shorewall 4.6.7. Causes addresses and/or port numbers to be added to the named <i>ipset</i>. The <i>flags</i> specify the address or tuple to be added to the set and must match the type of ipset involved. For example, for an iphash ipset, either the SOURCE or DESTINATION address can be added using <i>flags</i> <b>src</b> or <b>dst</b> respectively (see the -A command in ipset (8)).</p><p>ADD is non-terminating. Even if a packet matches the rule, it is passed on to the next rule.</p> <p><b>CHECKSUM</b></p>
<p>Compute and fill in the checksum in a packet that lacks a checksum. This is particularly useful if you need to work around old applications, such as dhcp clients, that do not work well with checksum offloads, but you don't want to disable checksum offload in your device.</p><p>Requires 'Checksum Target' support in your kernel and iptables.</p> <p><b>CLASSIFY(</b><b></b><i>classid</i><b>)</b></p>
<p>A classification Id (classid) is of the form <i>major</i>:<i>minor</i> where <i>major</i> and <i>minor</i> are integers. Corresponds to the 'class' specification in these traffic shaping modules:</p> <pre>       atm
       cbq
       dsmark
       pfifo_fast
       htb
       prio</pre> <p>Classification occurs in the POSTROUTING chain except when the <b>SOURCE</b> is <b>$FW</b>[:<i>address</i>] in which case classification occurs in the OUTPUT chain.</p>
<p>When using Shorewall's built-in traffic shaping tool, the <i>major</i> class is the device number (the first device in <b>shorewall-tcdevices</b>[6](5) is major class 1, the second device is major class 2, and so on) and the <i>minor</i> class is the class's MARK value in <b>shorewall-tcclasses</b>[7](5) preceded by the number 1 (MARK 1 corresponds to minor class 11, MARK 5 corresponds to minor class 15, MARK 22 corresponds to minor class 122, etc.).</p> <p><b>?COMMENT</b></p>
<p>The rest of the line will be attached as a comment to the Netfilter rule(s) generated by the following entries. The comment will appear delimited by &quot;/* ... */&quot; in the output of <b>shorewall show mangle</b></p><p>To stop the comment from being attached to further rules, simply include ?COMMENT on a line by itself.</p> <p><b>CONMARK({mark|range})</b></p>
<p>Identical to MARK with the exception that the mark is assigned to connection to which the packet belongs is marked rather than to the packet itself.</p>
<p><b>CONTINUE</b></p>
<p>Don't process any more marking rules in the table.</p><p>Currently, CONTINUE may not be used with <i>exclusion</i> (see the SOURCE and DEST columns below); that restriction will be removed when iptables/Netfilter provides the necessary support.</p> <p><b>DEL(</b><b></b><i>ipset</i><b>:</b><b></b><i>flags</i><b>)</b></p>
<p>Added in Shorewall 4.6.7. Causes an entry to be deleted from the named <i>ipset</i>. The <i>flags</i> specify the address or tuple to be deleted from the set and must match the type of ipset involved. For example, for an iphash ipset, either the SOURCE or DESTINATION address can be deleted using <i>flags</i> <b>src</b> or <b>dst</b> respectively (see the -D command in ipset (8)).</p><p>DEL is non-terminating. Even if a packet matches the rule, it is passed on to the next rule.</p> <p><b>DIVERT</b></p>
<p>Two DIVERT rule should precede the TPROXY rule and should select DEST PORT tcp 80 and SOURCE PORT tcp 80 respectively (assuming that tcp port 80 is being proxied). DIVERT avoids sending packets to the TPROXY target once a socket connection to Squid3 has been established by TPROXY. DIVERT marks the packet with a unique mark and exempts it from any rules that follow.</p>
<p><b>DIVERTHA</b></p>
<p>Added in Shorewall 5.0.4. To setup the HAProxy configuration described at <b>http://www.loadbalancer.org/blog/setting-up-haproxy-with-transparent-mode-on-centos-6-x</b>, place this entry in <b><a href="/docs/linux/man/5-shorewall-providers/">shorewall-providers</a>(5)</b>[8]:</p> <pre>#NAME    NUMBER   MARK    DUPLICATE  INTERFACE GATEWAY         OPTIONS               COPY
TProxy   1        -       -          lo        -               tproxy</pre> <p>and use this DIVERTHA entry:</p>
 <pre>#ACTION         SOURCE          DEST            PROTO   DPORT   SPORT   USER    TEST    LENGTH  TOS   CONNBYTES         HELPER    PROBABILITY DSCP
DIVERTHA        -               -               tcp</pre> <p><b>DROP</b></p>
<p>Causes matching packets to be discarded.</p>
<p><b>DSCP</b>(<i>dscp</i>)</p>
<p>Sets the Differentiated Services Code Point field in the IP header. The <i>dscp</i> value may be given as an even number (hex or decimal) or as the name of a DSCP class. Valid class names and their associated hex numeric values are:</p> <pre>    CS0  =&gt; 0x00
    CS1  =&gt; 0x08
    CS2  =&gt; 0x10
    CS3  =&gt; 0x18
    CS4  =&gt; 0x20
    CS5  =&gt; 0x28
    CS6  =&gt; 0x30
    CS7  =&gt; 0x38
    BE   =&gt; 0x00
    AF11 =&gt; 0x0a
    AF12 =&gt; 0x0c
    AF13 =&gt; 0x0e
    AF21 =&gt; 0x12
    AF22 =&gt; 0x14
    AF23 =&gt; 0x16
    AF31 =&gt; 0x1a
    AF32 =&gt; 0x1c
    AF33 =&gt; 0x1e
    AF41 =&gt; 0x22
    AF42 =&gt; 0x24
    AF43 =&gt; 0x26
    EF   =&gt; 0x2e</pre> <p>To indicate more than one class, add their hex values together and specify the result. By default, DSCP rules are placed in the POSTROUTING chain.</p> <p><b>ECN</b></p>
<p>Added in Shorewall 5.0.6 as an alternative to entries in <b><a href="/docs/linux/man/5-shorewall-ecn/">shorewall-ecn</a>(5)</b>[9]. If a PROTO is specified, it must be 'tcp' (6). If no PROTO is supplied, TCP is assumed. This action causes all ECN bits in the TCP header to be cleared.</p>
<p><b>IMQ</b>(<i>number</i>)</p>
<p>Specifies that the packet should be passed to the IMQ identified by <i>number</i>. Requires IMQ Target support in your kernel and iptables.</p>
<p><b>INLINE</b>[(<i>action</i>)]</p>
<p>Allows you to place your own ip[6]tables matches at the end of the line following a semicolon (&quot;;&quot;) (deprecated) or two semicolons (&quot;;;&quot;) (preferred since Shoreall 5.0.0). If an <i>action</i> is specified, the compiler proceeds as if that <i>action</i> had been specified in this column. If no action is specified, then you may include your own jump (&quot;-j <i>target</i> [<i>option</i>] ...&quot;) after any matches specified at the end of the rule. If the target is not one known to Shorewall, then it must be defined as a builtin action in <b>shorewall-actions</b>[10] (5).</p><p>The following rules are equivalent:</p>
 <pre>2:P                   eth0              -         tcp 22
INLINE(MARK(2)):P     eth0              -         tcp 22
INLINE(MARK(2)):P     eth0              -                 ;; -p tcp
INLINE                eth0              -         tcp 22  ;; -j MARK --set-mark 2
INLINE                eth0              -                 ;; -p tcp -j MARK --set-mark 2</pre> <p><b>IPMARK</b></p>
<p>Assigns a mark to each matching packet based on the either the source or destination IP address. By default, it assigns a mark value equal to the low-order 8 bits of the source address. Default values are:</p><p>src</p>
<p><i>mask1</i> = 0xFF</p>
<p><i>mask2</i> = 0x00</p>
<p><i>shift</i> = 0</p><p>'src' and 'dst' specify whether the mark is to be based on the source or destination address respectively. The selected address is first shifted to the right by <i>shift</i> bits. The result is then LANDed with <i>mask1</i> then LORed with <i>ma</i><i></i><i>s</i><i>k2</i>.</p><p>In a sense, the IPMARK target is more like an IPCLASSIFY target in that the mark value is later interpreted as a class ID. A packet mark is 32 bits wide; so is a class ID. The &lt;major&gt; class occupies the high-order 16 bits and the &lt;minor&gt; class occupies the low-order 16 bits. So the class ID 1:4ff (remember that class IDs are always in hex) is equivalent to a mark value of 0x104ff. Remember that Shorewall uses the interface number as the &lt;major&gt; number where the first interface in tcdevices has &lt;major&gt; number 1, the second has &lt;major&gt; number 2, and so on.</p>
<p>The IPMARK target assigns a mark to each matching packet based on the either the source or destination IP address. By default, it assigns a mark value equal to the low-order 8 bits of the source address. The syntax is as follows: <b>IPMARK</b>[([{<b>src</b>|<b>dst</b>}][,[<i>mask1</i>][,[<i>mask2</i>][,[<i>shift</i>]]]])] Default values are:</p>
<p><b>src</b></p>
<p><i>mask1</i> = 0xFF</p>
<p><i>mask2</i> = 0x00</p>
<p><i>shift</i> = 0</p><p><b>src</b> and <b>dst</b> specify whether the mark is to be based on the source or destination address respectively. The selected address is first shifted right by <i>shift</i>, then LANDed with <i>mask1</i> and then LORed with <i>mask2</i>. The <i>shift</i> argument is intended to be used primarily with IPv6 addresses.</p><p>Example: IPMARK(src,0xff,0x10100)</p>
<p>Suppose that the source IP address is 192.168.4.3
<br/> = 0xc0a80403; then</p>
<p>0xc0a80403 &gt;&gt; 0 = 0xc0a80403</p>
<p>0xc0a80403 LAND 0xFF = 0x03</p>
<p>0x03 LOR 0x10100 = 0x10103 or class ID
<br/> 1:103</p><p>It is important to realize that, while class IDs are composed of a <i>major</i> and a <i>minor</i> value, the set of values must be unique. That is, the same numeric value cannot be used as both a <i>major</i> and a <i>minor</i> number for the same interface unless class nesting occurs (which is not currently possible with Shorewall). You should keep this in mind when deciding how to map IP addresses to class IDs.</p><p>For example, suppose that your internal network is 192.168.1.0/29 (host IP addresses 192.168.1.1 - 192.168.1.6). Your first notion might be to use IPMARK(src,0xFF,0x10000) so as to produce class IDs 1:1 through 1:6. But 1:1 is an invalid class ID since the <i>major</i> and <i>minor</i> classes are equal. So you might choose instead to use IPMARK(src,0xFF,0x10100) as in the example above so that all of your <i>minor</i> classes will have a value &gt; 256.</p> <p><b>IP6TABLES({</b><b></b><i>target</i><b> [</b><b></b><i>option</i><b> ...])</b></p>
<p>IPv6 only.</p><p>This action allows you to specify an iptables target with options (e.g., 'IP6TABLES(MARK --set-xmark 0x01/0xff)'. If the target is not one recognized by Shorewall, the following error message will be issued:</p>
<p>ERROR: Unknown target
<br/> (<i>target</i>)</p><p>This error message may be eliminated by adding the <i>target</i> as a builtin action in <b><a href="/docs/linux/man/5-shorewall-actions/">shorewall-actions</a>(5)</b>[10].</p>
<p><b>IPTABLES({</b><b></b><i>target</i><b> [</b><b></b><i>option</i><b> ...])</b></p>
<p>IPv4 only.</p><p>This action allows you to specify an iptables target with options (e.g., 'IPTABLES(MARK --set-xmark 0x01/0xff)'. If the target is not one recognized by Shorewall, the following error message will be issued:</p>
<p>ERROR: Unknown target
<br/> (<i>target</i>)</p><p>This error message may be eliminated by adding the <i>target</i> as a builtin action in <b><a href="/docs/linux/man/5-shorewall-actions/">shorewall-actions</a>(5)</b>[10].</p>
<p><b>MARK({</b><b></b><i>mark</i><b>|</b><b></b><i>range</i><b>})</b></p>
<p>where <i>mark</i> is a packet mark value.</p><p>Normally will set the mark value. If preceded by a vertical bar (&quot;|&quot;), the mark value will be logically ORed with the current mark value to produce a new mark value. If preceded by an ampersand (&quot;&amp;&quot;), will be logically ANDed with the current mark value to produce a new mark value.</p>
<p>Both &quot;|&quot; and &quot;&amp;&quot; require Extended MARK Target support in your kernel and iptables.</p>
<p>The mark value may be optionally followed by &quot;/&quot; and a mask value (used to determine those bits of the connection mark to actually be set). When a mask is specified, the result of logically ANDing the mark value with the mask must be the same as the mark value.</p>
<p>A mark <i>range</i> is a pair of integers separated by a dash (&quot;-&quot;).</p>
<p>May be optionally followed by a slash (&quot;/&quot;) and a mask and requires the Statistics Match capability in iptables and kernel. Marks in the specified range are assigned to packets on a round-robin fashion.</p>
<p>When a mask is specified, the result of logically ANDing each mark value with the mask must be the same as the mark value. The least significant bit in the mask is used as an increment. For example, if '0x200-0x400/0xff00' is specified, then the assigned mark values are 0x200, 0x300 and 0x400 in equal proportions. If no mask is specified, then ( 2 ** MASK_BITS ) - 1 is assumed (MASK_BITS is set in <b>shorewall.conf</b>[4](5)).</p> <p><b>NFLOG</b>[(<i>nflog-parameters</i>)]</p>
<p>Added in Shorewall 5.0.9. Logs matching packets using NFLOG. The <i>nflog-parameters</i> are a comma-separated list of up to 3 numbers:</p>
<p>•The first number specifies the netlink group (0-65535). If omitted (e.g., NFLOG(,0,10)) then a value of 0 is assumed.</p>

<p>•The second number specifies the maximum number of bytes to copy. If omitted, 0 (no limit) is assumed.</p>

<p>•The third number specifies the number of log messages that should be buffered in the kernel before they are sent to user space. The default is 1.</p> <p><b>RESTORE</b>[(<i>mask</i>)]</p>
<p>Restore the packet's mark from the connection's mark using the supplied mask if any. Your kernel and iptables must include CONNMARK support.</p>
<p><b>SAME[(</b><b></b><i>timeout</i><b>)]</b></p>
<p>Some websites run applications that require multiple connections from a client browser. Where multiple 'balanced' providers are configured, this can lead to problems when some of the connections are routed through one provider and some through another. The SAME target allows you to work around that problem. SAME may be used in the PREROUTING and OUTPUT chains. When used in PREROUTING, it causes matching connections from an individual local system to all use the same provider. For example:</p> <pre>#ACTION           SOURCE         DEST         PROTO      DPORT
SAME:P            192.168.1.0/24 0.0.0.0/0    tcp        80,443</pre> <p>If a host in 192.168.1.0/24 attempts a connection on TCP port 80 or 443 and it has sent a packet on either of those ports in the last five minutes then the new connection will use the same provider as the connection over which that last packet was sent.</p>
<p>When used in the OUTPUT chain, it causes all matching connections to an individual remote system to all use the same provider. For example:</p>
 <pre>#ACTION           SOURCE         DEST         PROTO      DPORT
SAME              $FW            0.0.0.0/0    tcp        80,443</pre> <p>The optional <i>timeout</i> parameter was added in Shorewall 4.6.7 and specifies a number of seconds . When not specified, a value of 300 seconds (5 minutes) is assumed. If the firewall attempts a connection on TCP port 80 or 443 and it has sent a packet on either of those ports in the last <i>timeout</i> seconds to the same remote system then the new connection will use the same provider as the connection over which that last packet was sent.</p> <p><b>SAVE[(</b><b></b><i></i><i>mask</i><i>)</i><b>] </b></p>
<p>Save the packet's mark to the connection's mark using the supplied mask if any. Your kernel and iptables must include CONNMARK support.</p>
<p><b>TCPMSS</b>([<i>mss</i>[,<i>ipsec</i>]])</p>
<p>Added in Shorewall 5.1.9. This target only applies to TCP traffic and alters the MSS value in SYN packets. It may be used in the FORWARD and POSTROUTING chains; the default is FORWARD.</p><p>The <i>mss</i> parameter may be either <b>pmtu</b> or an integer in the range 500:65533. The value <b>pmtu</b> automatically clamps the MSS value to (path_MTU - 40 for IPv4; -60 for IPv6). This may not function as desired where asymmetric routes with differing path MTU exist — the kernel uses the path MTU which it would use to send packets from itself to the source and destination IP addresses. Prior to Linux 2.6.25, only the path MTU to the destination IP address was considered by this option; subsequent kernels also consider the path MTU to the source IP address. If an integer is given, the MSS option is set to the specified value. If the MSS of the packet is already lower than <i>mss</i>, it will not be increased (from Linux 2.6.25 onwards) to avoid more problems with hosts relying on a proper MSS. If <i>mss</i> is omitted, <b>pmtu</b> is assumed.</p>
<p>The <i>ipsec</i> parameter determines whether the rule applies to IPSEC traffic (<b>ipsec</b> is passed), non-IPSEC traffic (<b>none</b> is passed) or both (<b>all</b> is passed). If omitted, <b>all</b> is assumed.</p> <p><b>TOS</b>(<i>tos</i>[/<i>mask</i>])</p>
<p>Sets the Type of Service field in the IP header. The <i>tos</i> value may be given as an number (hex or decimal) or as the name of a TOS type. Valid type names and their associated hex numeric values are:</p> <pre>Minimize-Delay       =&gt; 0x10,
Maximize-Throughput  =&gt; 0x08,
Maximize-Reliability =&gt; 0x04,
Minimize-Cost        =&gt; 0x02,
Normal-Service       =&gt; 0x00</pre> <p>To indicate more than one class, add their hex values together and specify the result.</p>
<p>When <i>tos</i> is given as a number, it may be optionally followed by '/' and a <i>mask</i>. When no <i>mask</i> is given, the value 0xff is assumed. When <i>tos</i> is given as a type name, the <i>mask</i> 0x3f is assumed.</p>
<p>The action performed is to zero out the bits specified by the <i>mask</i>, then set the bits specified by <i>tos</i>.</p> <p><b>TPROXY</b>([<i>port</i>[,<i>address</i>]])</p>
<p>Transparently redirects a packet without altering the IP header. Requires a tproxy provider to be defined in <b>shorewall-providers</b>[8](5).</p><p>There are three parameters to TPROXY - neither is required:</p>

<p>•<i>port</i> - the port on which the proxy server is listening. If omitted, the original destination port.</p>

<p>•<i>address</i> - a local (to the firewall) IP address on which the proxy server is listening. If omitted, the IP address of the interface on which the request arrives.</p> <p><b>TTL</b>([<b>-</b>|<b>+</b>]<i>number</i>)</p>
<p>If <b>+</b> is included, packets matching the rule will have their TTL incremented by <i>number</i>. Similarly, if <b>-</b> is included, matching packets have their TTL decremented by <i>number</i>. If neither <b>+</b> nor <b>-</b> is given, the TTL of matching packets is set to <i>number</i>. The valid range of values for <i>number</i> is 1-255.</p> <p><b>SOURCE - {-|</b><b></b><i>source-spec</i><b>[,...]}</b></p>
<p>where <i>source-spec</i> is one of:</p><p>[!]<i>interface</i></p>
<p>where <i>interface</i> is the logical name of an <i>interface</i> defined in <b>shorewall-interfaces</b>[11](5). Matches packets entering the firewall from the named interface. May not be used in CLASSIFY rules or in rules using the :T chain qualifier.</p><p>Beginning with Shorweall 5.2.1, the <i>interface</i> may be preceded with '!' which matches all interfaces except the one specified.</p> <p><i>address</i>[,...][<i>exclusion</i>]</p>
<p>where <i>address</i> is: A host or network IP address.</p><p>The name of an ipset preceded by a plus sign (&quot;+&quot;).</p>
<p>A MAC address in Shorewall format (preceded by a tilde (&quot;~&quot;) and using dash (&quot;-&quot;) as a separator (e.g., ~00-A0-C9-15-39-78). Matches traffic whose source IP address matches one of the listed addresses and that does not match an address listed in the <i>exclusion</i> (see <b>shorewall-exclusion</b>[12](5)).</p>
<p><b>This form will not match traffic that originates on the firewall itself unless either &lt;major&gt;&lt;minor&gt; or the :T chain qualifier is used in the ACTION column.</b></p> <p>[!]<i>interface</i>:<i>address</i>,[...][<i>exclusion</i>]</p>
<p>This form combines the preceding two forms and matches when both the incoming interface and source IP address match.</p><p>Beginning with Shorweall 5.2.1, the <i>interface</i> may be preceded with '!' which matches all interfaces except the one specified.</p> <p>[!]<i>interface</i>:<i>exclusion</i></p>
<p>This form matches packets arriving through the named <i>interface</i> and whose source IP address does not match any of the addresses in the <i>exclusion</i>.</p><p>Beginning with Shorweall 5.2.1, the <i>interface</i> may be preceded with '!' which matches all interfaces except the one specified.</p> <p>$FW</p>
<p>Matches packets originating on the firewall system. May not be used with a chain qualifier (:P, :F, etc.) in the ACTION column.</p>
<p>$FW:<i>address</i>[,...][<i>exclusion</i>]</p>
<p>where <i>address</i> is as above (MAC addresses are not permitted). Matches packets originating on the firewall and whose source IP address matches one of the listed addresses and does not match any address listed in the <i>exclusion</i>. May not be used with a chain qualifier (:P, :F, etc.) in the ACTION column.</p>
<p>$FW:<i>exclusion</i></p>
<p>Matches traffic originating on the firewall, provided that the source IP address does not match any address listed in the <i>exclusion</i>.</p>
<p>Beginning with Shorewall 5.1.0, multiple <i>source_spec</i>s, separated by commas, may be given provided that the following alternative forms are used: (<i>address</i>[,...][<i>exclusion</i>])</p>
<p><i>interface</i>:(<i>address</i>[,...][<i>exclusion</i>])</p>
<p><i>interface</i>:(<i>exclusion</i>)</p>
<p>$FW:(<i>address</i>[,...][<i>exclusion</i>])</p>
<p>$FW:(<i>exclusion</i>)</p> <p><b>DEST - {-|</b><b></b><i>dest-spec</i><b>[,...]}</b></p>
<p>where <i>dest-spec</i> is one of:</p><p><i>interface</i></p>
<p>where <i>interface</i> is the logical name of an interface defined in <b>shorewall-interfaces</b>[11](5). Matches packets leaving the firewall through the named interface. May not be used in the PREROUTING chain (:P in the mark column or no chain qualifier and MARK_IN_FORWARD_CHAIN=No in <b>shorewall.conf</b> (5)).</p>
<p><i>address</i>[,...][<i>exclusion</i>]</p>
<p>where <i>address</i> is: A host or network IP address.</p><p>The name of an ipset preceded by a plus sign (&quot;+&quot;).</p>
<p>A MAC address in Shorewall format (preceded by a tilde (&quot;~&quot;) and using dash (&quot;-&quot;) as a separator (e.g., ~00-A0-C9-15-39-78). Matches traffic whose destination IP address matches one of the listed addresses and that does not match an address listed in the <i>exclusion</i> (see <b>shorewall-exclusion</b>[12](5)).</p> <p><i>interface</i>:<i>address</i>,[...][<i>exclusion</i>]</p>
<p>This form combines the preceding two forms and matches when both the outgoing interface and destination IP address match. May not be used in the PREROUTING chain (:P in the mark column or no chain qualifier and MARK_IN_FORWARD_CHAIN=No in <b>shorewall.conf</b> (5)).</p>
<p><i>interface</i>:<i>exclusion</i></p>
<p>This form matches packets leaving through the named <i>interface</i> and whose destination IP address does not match any of the addresses in the <i>exclusion</i>. May not be used in the PREROUTING chain (:P in the mark column or no chain qualifier and MARK_IN_FORWARD_CHAIN=No in <b>shorewall.conf</b> (5)).</p>
<p>$FW</p>
<p>Matches packets originating on the firewall system. May not be used with a chain qualifier (:P, :F, etc.) in the ACTION column.</p>
<p>$FW:<i>address</i>[,...][<i>exclusion</i>]</p>
<p>where <i>address</i> is as above (MAC addresses are not permitted). Matches packets destined for the firewall and whose destination IP address matches one of the listed addresses and does not match any address listed in the <i>exclusion</i>. May not be used with a chain qualifier (:P, :F, etc.) in the ACTION column.</p>
<p>$FW:<i>exclusion</i></p>
<p>Matches traffic destined for the firewall, provided that the destination IP address does not match any address listed in the <i>exclusion</i>.</p>
<p>Beginning with Shorewall 5.1.0, multiple <i>dest_spec</i>s, separated by commas, may be given provided that the following alternative forms are used: (<i>address</i>[,...][<i>exclusion</i>])</p>
<p><i>interface</i>:(<i>address</i>[,...][<i>exclusion</i>])</p>
<p><i>interface</i>:(<i>exclusion</i>)</p>
<p>$FW:(<i>address</i>[,...][<i>exclusion</i>])</p>
<p>$FW:(<i>exclusion</i>)</p> <p><b>PROTO</b> - {<b>-</b>|<b>{tcp:[!]syn</b>|<b>ipp2p</b>|<b>ipp2p:udp</b>|<b>ipp2p:all</b>|<i>protocol-number</i>|<i>protocol-name</i>|<b>all}[,...]}</b></p>
<p>See <b><a href="/docs/linux/man/5-shorewall-rules/">shorewall-rules</a>(5)</b>[2] for details.</p><p>Beginning with Shorewall 4.5.12, this column can accept a comma-separated list of protocols.</p> <p><b>DPORT</b>- {<b>-</b>|<i>port-name-number-or-range</i>[<b>,</b><i>port-name-number-or-range</i>]...|+<i>ipset</i>}</p>
<p>Optional destination Ports. A comma-separated list of Port names (from <a href="/docs/linux/man/5-services/">services</a>(5)), <i>port number</i>s or <i>port range</i>s; if the protocol is <b>icmp</b>, this column is interpreted as the destination icmp-type(s). ICMP types may be specified as a numeric type, a numeric type and code separated by a slash (e.g., 3/4), or a typename. See <b>https://shorewall.org/configuration_file_basics.htm#ICMP</b>[13].</p><p>If the protocol is <b>ipp2p</b>, this column is interpreted as an ipp2p option without the leading &quot;--&quot; (example <b>bit</b> for bit-torrent). If no PORT is given, <b>ipp2p</b> is assumed.</p>
<p>An entry in this field requires that the PROTO column specify icmp (1), tcp (6), udp (17), sctp (132) or udplite (136). Use '-' if any of the following field is supplied.</p>
<p>Beginning with Shorewall 4.6.0, an <i>ipset</i> name can be specified in this column. This is intended to be used with bitmap:port ipsets.</p>
<p>This column was formerly named DEST PORT(S).</p> <p><b>SPORT</b> - {<b>-</b>|<i>port-name-number-or-range</i>[<b>,</b><i>port-name-number-or-range</i>]...|+<i>ipset</i>}</p>
<p>Optional source port(s). If omitted, any source port is acceptable. Specified as a comma-separated list of port names, port numbers or port ranges.</p><p>An entry in this field requires that the PROTO column specify tcp (6), udp (17), sctp (132) or udplite (136). Use '-' if any of the following fields is supplied.</p>
<p>Beginning with Shorewall 4.5.15, you may place '=' in this column, provided that the DPORT column is non-empty. This causes the rule to match when either the source port or the destination port in a packet matches one of the ports specified in DEST PORTS(S). Use of '=' requires multi-port match in your iptables and kernel.</p>
<p>Beginning with Shorewall 4.6.0, an <i>ipset</i> name can be specified in this column. This is intended to be used with bitmap:port ipsets.</p>
<p>This column was formerly labelled SOURCE PORT(S).</p> <p><b>USER</b> - [<b>!</b>][<i>user-name-or-number</i>][<b>:</b><i>group-name-or-number</i>][<b>+</b><i>program-name</i>]</p>
<p>This optional column may only be non-empty if the SOURCE is the firewall itself.</p><p>When this column is non-empty, the rule applies only if the program generating the output is running under the effective <i>user</i> and/or <i>group</i> specified (or is NOT running under that id if &quot;!&quot; is given).</p>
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
The ability to specify a program name was removed from Netfilter in kernel version 2.6.14.</p> <p><b>TEST</b> - [<b>!</b>]<i>value</i>[/<i>mask</i>][<b>:C</b>]</p>
<p>Optional - Defines a test on the existing packet or connection mark. The rule will match only if the test returns true.</p><p>If you don't want to define a test but need to specify anything in the following columns, place a &quot;-&quot; in this field.</p>
<p>!</p>
<p>Inverts the test (not equal)</p>
<p><i>value</i></p>
<p>Value of the packet or connection mark.</p>
<p><i>mask</i></p>
<p>A mask to be applied to the mark before testing.</p>
<p><b>:C</b></p>
<p>Designates a connection mark. If omitted, the packet mark's value is tested.</p> <p><b>LENGTH</b> - [<i>length</i>|[<i>min</i>]<b>:</b>[<i>max</i>]]</p>
<p>Optional - packet payload length. This field, if present allow you to match the length of a packet payload (Layer 4 data ) against a specific value or range of values. You must have iptables length support for this to work. A range is specified in the form <i>min</i>:<i>max</i> where either <i>min</i> or <i>max</i> (but not both) may be omitted. If <i>min</i> is omitted, then 0 is assumed; if <i>max</i> is omitted, than any packet that is <i>min</i> or longer will match.</p>
<p><b>TOS</b> - <i>tos</i></p>
<p>Type of service. Either a standard name, or a numeric value to match.</p> <pre>         <b>Minimize-Delay</b> (16)
         <b>Maximize-Throughput</b> (8)
         <b>Maximize-Reliability</b> (4)
         <b>Minimize-Cost</b> (2)
         <b>Normal-Service</b> (0)</pre> <p><b>CONNBYTES</b> - [!]<i>min</i>:[<i>max</i>[:{<b>O</b>|<b>R</b>|<b>B</b>}[:{<b>B</b>|<b>P</b>|<b>A</b>}]]]</p>
<p>Optional connection Bytes; defines a byte or packet range that the connection must fall within in order for the rule to match.</p><p>A packet matches if the the packet/byte count is within the range defined by <i>min</i> and <i>max</i> (unless ! is given in which case, a packet matches if the packet/byte count is not within the range). <i>min</i> is an integer which defines the beginning of the byte/packet range. <i>max</i> is an integer which defines the end of the byte/packet range; if omitted, only the beginning of the range is checked. The first letter gives the direction which the range refers to:<b>O</b> - The original direction of the connection. .sp - The opposite direction from the original connection. .sp <b>B</b> - The total of both directions.</p>
<p>If omitted, <b>B</b> is assumed.</p>
<p>The second letter determines what the range refers to.<b>B</b> - Bytes .sp <b>P</b> - Packets .sp <b>A</b> - Average packet size.If omitted, <b>B</b> is assumed.</p> <p><b>HELPER - </b><i>helper</i></p>
<p>Names a Netfilter protocol helper module such as <b>ftp</b>, <b>sip</b>, <b>amanda</b>, etc. A packet will match if it was accepted by the named helper module.</p><p>Example: Mark all FTP data connections with mark 4:</p>
 <pre>#ACTION   SOURCE    DEST      PROTO   DPORT      SPORT   USER TEST LENGTH TOS CONNBYTES HELPER
4:T       0.0.0.0/0 0.0.0.0/0 TCP     -          -       -    -    -      -   -         ftp</pre> <p><b>PROBABILITY</b> - [<i>probability</i>]</p>
<p>Added in Shorewall 4.5.0. When non-empty, requires the Statistics Match capability in your kernel and ip6tables and causes the rule to match randomly but with the given <i>probability</i>. The <i>probability</i> is a number 0 &lt; <i>probability</i> &lt;= 1 and may be expressed at up to 8 decimal points of precision.</p>
<p><b>DSCP -</b> [[!]<i>dscp</i>]</p>
<p>Added in Shorewall 4.5.1. When non-empty, match packets whose Differentiated Service Code Point field matches the supplied value (when '!' is given, the rule matches packets whose DSCP field does not match the supplied value). The <i>dscp</i> value may be given as an even number (hex or decimal) or as the name of a DSCP class. Valid class names and their associated hex numeric values are:</p> <pre>    CS0  =&gt; 0x00
    CS1  =&gt; 0x08
    CS2  =&gt; 0x10
    CS3  =&gt; 0x18
    CS4  =&gt; 0x20
    CS5  =&gt; 0x28
    CS6  =&gt; 0x30
    CS7  =&gt; 0x38
    BE   =&gt; 0x00
    AF11 =&gt; 0x0a
    AF12 =&gt; 0x0c
    AF13 =&gt; 0x0e
    AF21 =&gt; 0x12
    AF22 =&gt; 0x14
    AF23 =&gt; 0x16
    AF31 =&gt; 0x1a
    AF32 =&gt; 0x1c
    AF33 =&gt; 0x1e
    AF41 =&gt; 0x22
    AF42 =&gt; 0x24
    AF43 =&gt; 0x26
    EF   =&gt; 0x2e</pre> <p><b>STATE</b> -- {<b>NEW</b>|<b>RELATED</b>|<b>ESTABLISHED</b>|<b>INVALID</b>} [,...]</p>
<p>The rule will only match if the packet's connection is in one of the listed states.</p>
<p><b>TIME</b> - <i>timeelement</i>[&amp;<i>timeelement</i>...]</p>
<p>Added in Shorewall 4.6.2.</p><p>May be used to limit the rule to a particular time period each day, to particular days of the week or month, or to a range defined by dates and times. Requires time match support in your kernel and ip6tables.</p>
<p><i>timeelement</i> may be:</p>
<p>timestart=<i>hh</i>:<i>mm</i>[:<i>ss</i>]</p>
<p>Defines the starting time of day.</p>
<p>timestop=<i>hh</i>:<i>mm</i>[:<i>ss</i>]</p>
<p>Defines the ending time of day.</p>
<p>contiguous</p>
<p>Added in Shoreawll 5.0.12. When <b>timestop</b> is smaller than <b>timestart</b> value, match this as a single time period instead of distinct intervals.</p>
<p>utc</p>
<p>Times are expressed in Greenwich Mean Time.</p>
<p>localtz</p>
<p>Deprecated by the Netfilter team in favor of <b>kerneltz</b>. Times are expressed in Local Civil Time (default).</p>
<p>kerneltz</p>
<p>Added in Shorewall 4.5.2. Times are expressed in Local Kernel Time (requires iptables 1.4.12 or later).</p>
<p>weekdays=ddd[,ddd]...</p>
<p>where <i>ddd</i> is one of <b>Mon</b>, <b>Tue</b>, <b>Wed</b>, <b>Thu</b>, <b>Fri</b>, <b>Sat</b> or <b>Sun</b></p>
<p>monthdays=dd[,dd],...</p>
<p>where <i>dd</i> is an ordinal day of the month</p>
<p>datestart=<i>yyyy</i>[-<i>mm</i>[-<i>dd</i>[<b>T</b><i>hh</i>[:<i>mm</i>[:<i>ss</i>]]]]]</p>
<p>Defines the starting date and time.</p>
<p>datestop=<i>yyyy</i>[-<i>mm</i>[-<i>dd</i>[<b>T</b><i>hh</i>[:<i>mm</i>[:<i>ss</i>]]]]]</p>
<p>Defines the ending date and time.</p> <p><b>SWITCH - [!]</b><b></b><i>switch-name</i><b>[={0|1}]</b></p>
<p>Added in Shorewall 5.1.0 and allows enabling and disabling the rule without requiring <b>shorewall reload</b>.</p><p>The rule is enabled if the value stored in /proc/net/nf_condition/<i>switch-name</i> is 1. The rule is disabled if that file contains 0 (the default). If '!' is supplied, the test is inverted such that the rule is enabled if the file contains 0.</p>
<p>Within the <i>switch-name</i>, '@0' and '@{0}' are replaced by the name of the chain to which the rule is a added. The <i>switch-name</i> (after '@...' expansion) must begin with a letter and be composed of letters, decimal digits, underscores or hyphens. Switch names must be 30 characters or less in length.</p>
<p>Switches are normally <b>off</b>. To turn a switch <b>on</b>:</p>
<p><b>echo 1 &gt;</b>
<br/>
<b> /proc/net/nf_condition/</b><b></b><i>switch-name</i></p><p>To turn it <b>off</b> again:</p><p><b>echo 0 &gt;</b>
<br/>
<b> /proc/net/nf_condition/</b><b></b><i>switch-name</i></p><p>Switch settings are retained over <b>shorewall reload</b>.</p><p>When the <i>switch-name</i> is followed by <b>=0</b> or <b>=1</b>, then the switch is initialized to off or on respectively by the <b>start</b> command. Other commands do not affect the switch setting.</p> <h2>EXAMPLE</h2>
<p>IPv4 Example 1:</p>
<p>Mark all ICMP echo traffic with packet mark 1. Mark all peer to peer traffic with packet mark 4.</p><p>This is a little more complex than otherwise expected. Since the ipp2p module is unable to determine all packets in a connection are P2P packets, we mark the entire connection as P2P if any of the packets are determined to match.</p>
<p>We assume packet/connection mark 0 means unclassified.</p>
 <pre>       #ACTION    SOURCE    DEST         PROTO   DPORT         SPORT   USER    TEST
       MARK(1):T  0.0.0.0/0 0.0.0.0/0    icmp    echo-request
       MARK(1):T  0.0.0.0/0 0.0.0.0/0    icmp    echo-reply
       RESTORE:T  0.0.0.0/0 0.0.0.0/0    all     -             -       -       0
       CONTINUE:T 0.0.0.0/0 0.0.0.0/0    all     -             -       -       !0
       MARK(4):T  0.0.0.0/0 0.0.0.0/0   ipp2p:all
       SAVE:T     0.0.0.0/0 0.0.0.0/0   all     -             -       -       !0</pre> <p>If a packet hasn't been classified (packet mark is 0), copy the connection mark to the packet mark. If the packet mark is set, we're done. If the packet is P2P, set the packet mark to 4. If the packet mark has been set, save it to the connection mark.</p> <p>IPv4 Example 2:</p>
<p>SNAT outgoing connections on eth0 from 192.168.1.0/24 in round-robin fashion between addresses 1.1.1.1, 1.1.1.3, and 1.1.1.9 (Shorewall 4.5.9 and later).</p> <pre>/etc/shorewall/mangle:
       #ACTION            SOURCE         DEST         PROTO   DPORT         SPORT   USER    TEST
       CONNMARK(1-3):F    192.168.1.0/24 eth0 ; state=NEW
/etc/shorewall/snat:
       #ACTION          SOURCE              DEST     ...
       SNAT(1.1.1.1)    eth0:192.168.1.0/24 - { mark=1:C }
       SNAT(1.1.1.3)    eth0:192.168.1.0/24 - { mark=2:C }
       SNAT(1.1.1.4)    eth0:192.168.1.0/24 - { mark=3:C }</pre> <p>IPv6 Example 1:</p>
<p>Mark all ICMP echo traffic with packet mark 1. Mark all peer to peer traffic with packet mark 4.</p><p>This is a little more complex than otherwise expected. Since the ipp2p module is unable to determine all packets in a connection are P2P packets, we mark the entire connection as P2P if any of the packets are determined to match.</p>
<p>We assume packet/connection mark 0 means unclassified.</p>
 <pre>       #ACTION    SOURCE    DEST         PROTO   DPORT         SPORT   USER    TEST
       MARK(1):T  ::/0      ::/0         icmp    echo-request
       MARK(1):T  ::/0      ::/0         icmp    echo-reply
       RESTORE:T  ::/0      ::/0         all     -             -       -       0
       CONTINUE:T ::/0      ::/0         all     -             -       -       !0
       MARK(4):T  ::/0      ::/0         ipp2p:all
       SAVE:T     ::/0      ::/0         all     -             -       -       !0</pre> <p>If a packet hasn't been classified (packet mark is 0), copy the connection mark to the packet mark. If the packet mark is set, we're done. If the packet is P2P, set the packet mark to 4. If the packet mark has been set, save it to the connection mark.</p> <h2>FILES</h2>
<p>/etc/shorewall/mangle</p>
<p>/etc/shorewall6/mangle</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/traffic_shaping.htm</b>[14]</p>
<p><b>https://shorewall.org/MultiISP.html</b>[3]</p>
<p><b>https://shorewall.org/PacketMarking.html</b>[15]</p>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[16]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-tcrules/">shorewall-tcrules</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tcrules.html</p>
<dl> 
<dt> 2.</dt> 
<dd>shorewall-rules</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-rules.html</p>
<dl> 
<dt> 3.</dt> 
<dd>https://shorewall.org/MultiISP.html</dd>
</dl>
<p>https://shorewall.org/MultiISP.html</p>
<dl> 
<dt> 4.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-conf/">shorewall.conf</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
<dl> 
<dt> 5.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-actions/">shorewall-actions</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-actions.html</p>
<dl> 
<dt> 6.</dt> 
<dd>shorewall-tcdevices</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tcdevices.html</p>
<dl> 
<dt> 7.</dt> 
<dd>shorewall-tcclasses</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tcclasses.html</p>
<dl> 
<dt> 8.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-providers/">shorewall-providers</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-providers.html</p>
<dl> 
<dt> 9.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-ecn/">shorewall-ecn</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-ecn.html</p>
<dl> 
<dt>10.</dt> 
<dd>shorewall-actions</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-actions.html</p>
<dl> 
<dt>11.</dt> 
<dd>shorewall-interfaces</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-interfaces.html</p>
<dl> 
<dt>12.</dt> 
<dd>shorewall-exclusion</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-exclusion.html</p>
<dl> 
<dt>13.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#ICMP</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#ICMP</p>
<dl> 
<dt>14.</dt> 
<dd>https://shorewall.org/traffic_shaping.htm</dd>
</dl>
<p>https://shorewall.org/traffic_shaping.htm</p>
<dl> 
<dt>15.</dt> 
<dd>https://shorewall.org/PacketMarking.html</dd>
</dl>
<p>https://shorewall.org/PacketMarking.html</p>
<dl> 
<dt>16.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
