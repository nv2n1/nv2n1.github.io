---
title: "shorewall6-accounting(5)"
name: "shorewall6-accounting"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-accounting/"
description: "accounting – Shorewall Accounting file"
---

<p>accounting – Shorewall Accounting file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/accounting</code></pre><h2>DESCRIPTION</h2>
<p>Accounting rules exist simply to count packets and bytes in categories that you define in this file. You may display these rules and their packet and byte counters using the <b>shorewall show accounting</b> command.</p>
<p>Beginning with Shorewall 4.4.18, the accounting structure can be created with three root chains:</p>

<p>•<b>accountin</b>: Rules that are valid in the <b>INPUT</b> chain (may not specify an output interface).</p>

<p>•<b>accountout</b>: Rules that are valid in the OUTPUT chain (may not specify an input interface or a MAC address).</p>

<p>•<b>accounting</b>: Other rules.</p>
<p>The new structure is enabled by sectioning the accounting file in a manner similar to the <b>rules file</b>[1]. The sections are <b>INPUT</b>, <b>OUTPUT</b> and <b>FORWARD</b> and must appear in that order (although any of them may be omitted). The first non-commentary record in the accounting file must be a section header when sectioning is used.</p>

<p><br/>
<b>Warning</b>
</p><p>If sections are not used, the Shorewall rules compiler cannot detect certain violations of netfilter restrictions. These violations can result in run-time errors such as the following:</p>
<p><b>iptables-restore v1.4.13: Can't use -o with INPUT</b></p>
 <p>Beginning with Shorewall 4.4.20, the ACCOUNTING_TABLE setting was added to shorewall.conf and shorewall6.conf. That setting determines the Netfilter table (filter or mangle) where the accounting rules are added. When ACCOUNTING_TABLE=mangle is specified, the available sections are <b>PREROUTING</b>, <b>INPUT</b>, <b>OUTPUT</b>, <b>FORWARD</b> and <b>POSTROUTING</b>.</p>
<p>Section headers have the form:</p>
<p><b>?SECTION</b> <i>section-name</i></p>
<p>When sections are enabled:</p>

<p>•A jump to a user-defined accounting chain must appear before entries that add rules to that chain. This eliminates loops and unreferenced chains.</p>

<p>•An output interface may not be specified in the <b>PREROUTING</b> and <b>INPUT</b> sections.</p>

<p>•In the <b>OUTPUT</b> and <b>POSTROUTING</b> sections:</p>
<p>•An input interface may not be specified</p>

<p>•Jumps to a chain defined in the <b>INPUT</b> or <b>PREROUTING</b> sections that specifies an input interface are prohibited</p>

<p>•MAC addresses may not be used</p>

<p>•Jump to a chain defined in the <b>INPUT</b> or <b>PREROUTING</b> section that specifies a MAC address are prohibited.</p> 
<p>•The default value of the CHAIN column is:</p>
<p>•<b>accountin</b> in the <b>INPUT</b> section</p>

<p>•<b>accountout</b> in the <b>OUTPUT</b> section</p>

<p>•<b>accountfwd</b> in the <b>FORWARD</b> section</p>

<p>•<b>accountpre</b> in the <b>PREROUTING</b> section</p>

<p>•<b>accountpost</b> in the <b>POSTROUTING</b> section</p> 
<p>•Traffic addressed to the firewall goes through the rules defined in the INPUT section.</p>

<p>•Traffic originating on the firewall goes through the rules defined in the OUTPUT section.</p>

<p>•Traffic being forwarded through the firewall goes through the rules from the FORWARD sections.</p>
<p>The columns in the file are as follows (where the column name is followed by a different name in parentheses, the different name is used in the alternate specification syntax):</p>
<p><b>ACTION</b> - {<b>COUNT</b>|<b>DONE</b>|<i>chain</i>[:<b>{COUNT</b>|JUMP}]|ACCOUNT(<i>table</i>,<i>network</i>)|[?]COMMENT <i>comment</i>}</p>
<p>What to do when a matching packet is found.</p><p><b>COUNT</b></p>
<p>Simply count the match and continue with the next rule</p>
<p><b>DONE</b></p>
<p>Count the match and don't attempt to match any other accounting rules in the chain specified in the <b>CHAIN</b> column.</p>
<p><i>chain</i>[<b>:</b><b>COUNT</b>]</p>
<p>Where <i>chain</i> is the name of a chain; shorewall will create the chain automatically if it doesn't already exist. If a second chain is mentioned in the CHAIN column, then a jump from this second chain to <i>chain</i> is created. If no chain is named in the CHAIN column, then a jump from the default chain to <i>chain</i> is created. If <b>:COUNT</b> is included, a counting rule matching this entry will be added to <i>chain</i>. The <i>chain</i> may not exceed 29 characters in length and may be composed of letters, digits, dash ('-') and underscore ('_').</p>
<p><i>chain</i>:JUMP</p>
<p>Like the previous option without the <b>:COUNT</b> part.</p>
<p><b>ACCOUNT(</b><i>table</i>,<i>network</i><b>)</b></p>
<p>This action implements per-IP accounting and was added in Shorewall 4.4.17. Requires the <i>ACCOUNT Target</i> capability in your iptables and kernel (see the output of <b>shorewall show capabilities</b>).</p><p><i>table</i></p>
<p>is the name of an accounting table (you choose the name). All rules specifying the same name will have their per-IP counters accumulated in the same table.</p>
<p><i>network</i></p>
<p>is an IPv4 <b>network</b> in CIDR notation (e.g., 192.168.1.0/24). The network can be as large as a /8 (class A).</p>
<p>One nice feature of per-IP accounting is that the counters survive <b>shorewall restart</b>. This has a downside, however. If you change the network associated with an accounting table, then you must <b>shorewall stop; shorewall start</b> to have a successful restart (counters will be cleared).</p>
<p>The counters in a <i>table</i> are printed using the <b>iptaccount</b> utility. For a command synopsis, type:</p>
<p><b>iptaccount --help</b></p>
<p>As of February 2011, the ACCOUNT Target capability and the iptaccount utility are only available when <b>xtables-addons</b>[2] is installed. See <b>https://shorewall.org/Accounting.html#perIP</b>[3] for additional information.</p> <p><b>INLINE</b></p>
<p>Added in Shorewall 4.5.16. Allows free form iptables matches to be specified following a ';'. In the generated iptables rule(s), the free form matches will follow any matches that are generated by the column contents.</p>
<p><b>NFACCT</b>({<i>object</i>[!]}[,...])</p>
<p>Added in Shorewall 4.5.7. Provides a form of accounting that survives <b>shorewall stop/shorewall</b> start and <b>shorewall restart</b>. Requires the NFaccnt Match capability in your kernel and iptables. <i>object</i> names an nfacct object (see man nfaccnt(8)). Multiple rules can specify the same <i>object</i>; all packets that match any of the rules increment the packet and bytes count of the object.</p><p>Prior to Shorewall 4.5.16, only one <i>object</i> could be specified. Beginning with Shorewall 4.5.16, an arbitrary number of objects may be given.</p>
<p>With Shorewall 4.5.16 or later, an nfacct <i>object</i> in the list may optionally be followed by <b>!</b> to indicate that the nfacct <i>object</i> will be incremented unconditionally for each packet. When <b>!</b> is omitted, the <i>object</i> will be incremented only if all of the matches in the rule succeed.</p> <p><b>NFLOG</b>[(nflog-parameters)] - Added in Shorewall-4.4.20.</p>
<p>Causes each matching packet to be sent via the currently loaded logging back-end (usually nfnetlink_log) where it is available to accounting daemons through a netlink socket.</p>
<p><b>?COMMENT</b></p>
<p>The remainder of the line is treated as a comment which is attached to subsequent rules until another COMMENT line is found or until the end of the file is reached. To stop adding comments to rules, use a line with only the word ?COMMENT.</p> <p><b>CHAIN</b> - {<b>-</b>|<i>chain</i>}</p>
<p>The name of a <i>chain</i>. If specified as <b>-</b> the <b>accounting</b> chain is assumed when the file is un-sectioned. When the file is sectioned, the default is one of accountin, accountout, etc. depending on the section. This is the chain where the accounting rule is added. The <i>chain</i> will be created if it doesn't already exist. The <i>chain</i> may not exceed 29 characters in length.</p>
<p><b>SOURCE</b> - {<b>-</b>|<b>any</b>|<b>all</b>|<i>interface</i>|<i>interface</i><b>:</b><i>address</i>|<i>address</i>}</p>
<p>Packet Source.</p><p>The name of an <i>interface</i>, an <i>address</i> (host or net) or an <i>interface</i> name followed by &quot;:&quot; and a host or net <i>address</i>. An ipset name is also accepted as an <i>address</i>.</p> <p><b>DEST</b> - {<b>-</b>|<b>any</b>|<b>all</b>|<i>interface</i>|<i>interface</i><b>:</b><i>address</i>|<i>address</i>}</p>
<p>This column was formerly named DESTINATION.</p><p>Packet Destination.</p>
<p>Format same as <b>SOURCE</b> column.</p> <p><b>PROTO</b> - {<b>-</b>|<b>{any</b>|<b>all</b>|<i>protocol-name</i>|<i>protocol-number</i>|<b>ipp2p</b>[<b>:</b>{<b>udp</b>|<b>all</b>}]}[,...]}</p>
<p>This column was formerly named PROTOCOL</p><p>A <i>protocol-name</i> (from <a href="/docs/linux/man/5-protocols/">protocols</a>(5)), a <i>protocol-number</i>, <b>ipp2p</b>, <b>ipp2p:udp</b> or <b>ipp2p:all</b></p>
<p>Beginning with Shorewall 4.5.12, this column can accept a comma-separated list of protocols.</p> <p><b>DPORT</b> - {<b>-</b>|<b>any</b>|<b>all</b>|<i>ipp2p-option</i>|<i>port-name-or-number</i>[,<i>port-name-or-number</i>]...}</p>
<p>Destination Port number. Service name from <a href="/docs/linux/man/5-services/">services</a>(5) or <i>port number</i>. May only be specified if the protocol is TCP (6), UDP (17), DCCP (33), SCTP (132) or UDPLITE (136).</p><p>You may place a comma-separated list of port names or numbers in this column if your kernel and iptables include multi-port match support.</p>
<p>If the PROTOCOL is <b>ipp2p</b> then this column must contain an <i>ipp2p-option</i> (&quot;iptables -m ipp2p --help&quot;) without the leading &quot;--&quot;. If no option is given in this column, <b>ipp2p</b> is assumed.</p>
<p>This column was formerly named DEST PORT(S).</p> <p><b>SPORT</b> - {<b>-</b>|<b>any</b>|<b>all</b>|<i>port-name-or-number</i>[,<i>port-name-or-number</i>]...}</p>
<p>Service name from <a href="/docs/linux/man/5-services/">services</a>(5) or <i>port number</i>. May only be specified if the protocol is TCP (6), UDP (17), DCCP (33), SCTP (132) or UDPLITE (136).</p><p>You may place a comma-separated list of port numbers in this column if your kernel and iptables include multi-port match support.</p>
<p>Beginning with Shorewall 4.5.15, you may place '=' in this column, provided that the DEST PORT(S) column is non-empty. This causes the rule to match when either the source port or the destination port in a packet matches one of the ports specified in DPORT. Use of '=' requires multi-port match in your iptables and kernel.</p>
<p>This column was formerly labelled SOURCE PORT(S).</p> <p><b>USER</b> - [<b>!</b>][<i>user-name-or-number</i>][<b>:</b><i>group-name-or-number</i>][<b>+</b><i>program-name</i>]</p>
<p>This column was formerly named USER/GROUP and may only be non-empty if the <b>CHAIN</b> is <b>OUTPUT</b>.</p><p>When this column is non-empty, the rule applies only if the program generating the output is running under the effective <i>user</i> and/or <i>group</i> specified (or is NOT running under that id if &quot;!&quot; is given).</p>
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
The ability to specify a program name was removed from Netfilter in kernel version 2.6.14.</p> <p><b>MARK</b> - [<b>!</b>]<i>value</i>[/<i>mask</i>][<b>:C</b>]</p>
<p>Defines a test on the existing packet or connection mark. The rule will match only if the test returns true.</p><p>If you don't want to define a test but need to specify anything in the following columns, place a &quot;-&quot; in this field.</p>
<p>!</p>
<p>Inverts the test (not equal)</p>
<p><i>value</i></p>
<p>Value of the packet or connection mark.</p>
<p><i>mask</i></p>
<p>A mask to be applied to the mark before testing.</p>
<p><b>:C</b></p>
<p>Designates a connection mark. If omitted, the packet mark's value is tested.</p> <p><b>IPSEC - </b><b></b><i>option-list</i><b> (Optional - Added in Shorewall 4.4.13 but broken until 4.5.4.1 )</b></p>
<p>The option-list consists of a comma-separated list of options from the following list. Only packets that will be encrypted or have been decrypted via an SA that matches these options will have their source address changed.</p><p><b>reqid=</b><i>number</i></p>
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
<p><b>yes</b> or <b>ipsec</b></p>
<p>When used by itself, causes all traffic that will be encrypted/encapsulated or has been decrypted/un-encapsulated to match the rule.</p>
<p><b>no</b> or <b>none</b></p>
<p>When used by itself, causes all traffic that will not be encrypted/encapsulated or has been decrypted/un-encapsulated to match the rule.</p>
<p><b>in</b></p>
<p>May only be used in the FORWARD section and must be the first or the only item the list. Indicates that matching packets have been decrypted in input.</p>
<p><b>out</b></p>
<p>May only be used in the FORWARD section and must be the first or the only item in the list. Indicates that matching packets will be encrypted on output.</p>
<p>If this column is non-empty and sections are not used, then:</p>

<p>•A chain NAME appearing in the ACTION column must be a chain branched either directly or indirectly from the <b>accipsecin</b> or <b>accipsecout</b> chain.</p>

<p>•The CHAIN column must contain either <b>accipsecin</b> or <b>accipsecout</b> or a chain branched either directly or indirectly from those chains.</p>

<p>•These rules will NOT appear in the <b>accounting</b> chain.</p> <p>In all of the above columns except <b>ACTION</b> and <b>CHAIN</b>, the values <b>-</b>, <b>any</b> and <b>all</b> may be used as wildcard'gs. Omitted trailing columns are also treated as wildcard'g.</p> <h2>FILES</h2>
<p>/etc/shorewall/accounting</p>
<p>/etc/shorewall6/accounting</p> <h2>SEE ALSO</h2>
<p><b>shorewall-logging(5)</b>[4]</p>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[5]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rules file</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-rules.html</p>
<dl> 
<dt> 2.</dt> 
<dd>xtables-addons</dd>
</dl>
<p>http://xtables-addons.sourceforge.net/</p>
<dl> 
<dt> 3.</dt> 
<dd>https://shorewall.org/Accounting.html#perIP</dd>
</dl>
<p>https://shorewall.org/Accounting.html#perIP</p>
<dl> 
<dt> 4.</dt> 
<dd>shorewall-logging(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-logging.htm</p>
<dl> 
<dt> 5.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
