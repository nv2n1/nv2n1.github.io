---
title: "shorewall6-rules(5)"
name: "shorewall6-rules"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-rules/"
description: "rules – Shorewall rules file"
---

<p>rules – Shorewall rules file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/rules</code></pre><h2>DESCRIPTION</h2>
<p>Entries in this file govern connection establishment by defining exceptions to the policies laid out in <b>shorewall-policy</b>[1](5). By default, subsequent requests and responses are automatically allowed using connection tracking. For any particular (source,dest) pair of zones, the rules are evaluated in the order in which they appear in this file and the first terminating match is the one that determines the disposition of the request. All rules are terminating except LOG and COUNT rules.</p>

<p><br/>
<b>Warning</b>
</p><p>If you masquerade or use SNAT from a local system to the internet, you cannot use an ACCEPT rule to allow traffic from the internet to that system. You <b>must</b> use a DNAT rule instead.</p>
 <p>The rules file is divided into sections. Each section is introduced by a &quot;Section Header&quot; which is a line beginning with ?SECTION and followed by the section name.</p>
<p>Sections are as follows and must appear in the order listed:</p>
<p><b>ALL</b></p>
<p>This section was added in Shorewall 4.4.23. Rules in this section are applied, regardless of the connection tracking state of the packet and are applied before rules in the other sections.</p>
<p><b>ESTABLISHED</b></p>
<p>Packets in the ESTABLISHED state are processed by rules in this section.</p><p>The only ACTIONs allowed in this section are ACCEPT, DROP, REJECT, LOG, NFLOG, NFQUEUE and QUEUE</p>
<p>There is an implicit ACCEPT rule inserted at the end of this section.</p> <p><b>RELATED</b></p>
<p>Packets in the RELATED state are processed by rules in this section.</p><p>The only ACTIONs allowed in this section are ACCEPT, DROP, REJECT, LOG, NFLOG, NFQUEUE and QUEUE</p>
<p>There is an implicit rule added at the end of this section that invokes the RELATED_DISPOSITION (<b>shorewall.conf</b>[2](5)).</p> <p><b>INVALID</b></p>
<p>Added in Shorewall 4.5.13. Packets in the INVALID state are processed by rules in this section.</p><p>The only Actions allowed in this section are ACCEPT, DROP, REJECT, LOG, NFLOG, NFQUEUE and QUEUE.</p>
<p>There is an implicit rule added at the end of this section that invokes the INVALID_DISPOSITION (<b>shorewall.conf</b>[2](5)).</p> <p><b>UNTRACKED</b></p>
<p>Added in Shorewall 4.5.13. Packets in the UNTRACKED state are processed by rules in this section.</p><p>The only Actions allowed in this section are ACCEPT, DROP, REJECT, LOG, NFLOG, NFQUEUE and QUEUE.</p>
<p>There is an implicit rule added at the end of this section that invokes the UNTRACKED_DISPOSITION (<b>shorewall.conf</b>[2](5)).</p> <p><b>NEW</b></p>
<p>Packets in the NEW state are processed by rules in this section. If the INVALID and/or UNTRACKED sections are empty or not included, then the packets in the corresponding state(s) are also processed in this section.</p>

<p><br/>
<b>Note</b>
</p><p>If you are not familiar with Netfilter to the point where you are comfortable with the differences between the various connection tracking states, then it is suggested that you place all of your rules in the NEW section (That's after the line that reads ?SECTION NEW').</p>
 
<p><br/>
<b>Warning</b>
</p><p>If you specify FASTACCEPT=Yes in <b>shorewall.conf</b>[2](5) then the <b>ALL, ESTABLISHED</b> and <b>RELATED</b> sections must be empty.</p>
<p>An exception is made if you are running Shorewall 4.4.27 or later and you have specified a non-default value for RELATED_DISPOSITION or RELATED_LOG_LEVEL. In that case, you may have rules in the RELATED section of this file.</p>
 <p>You may omit any section that you don't need. If no Section Headers appear in the file then all rules are assumed to be in the NEW section.</p>
<p>When defining rules that rewrite the destination IP address and/or port number (namely DNAT and REDIRECT rules), it is important to keep straight which columns in the file specify the packet before rewriting and which specify how the packet will look after rewriting.</p>

<p>•The DEST column specifies the final destination for the packet after rewriting and can include the final IP address and/or port number.</p>

<p>•The remaining columns specify characteristics of the packet before rewriting. In particular, the ORIGDEST column gives the original destination IP address of the packet and the DPORT column give the original destination port(s).</p>
<p>The columns in the file are as follows (where the column name is followed by a different name in parentheses, the different name is used in the alternate specification syntax).</p>
<p><b>ACTION</b> - <b></b><i>target</i><b>[:</b>{<i>log-level</i>|<b>none</b>}[<b></b><b>!</b>][<b>:</b><i>tag</i>]]</p>
<p>Specifies the action to be taken if the connection request matches the rule. <i>target</i> must be one of the following.</p><p><b>ACCEPT</b></p>
<p>Allow the connection request.</p>
<p><b>ACCEPT+</b></p>
<p>like ACCEPT but also excludes the connection from any subsequent matching <b>DNAT</b>[<b>-</b>] or <b>REDIRECT</b>[<b>-</b>] rules. Use with IPv6 requires Shorewall 4.5.14 or later.</p>
<p><b>ACCEPT!</b></p>
<p>like ACCEPT but exempts the rule from being suppressed by OPTIMIZE=1 in <b>shorewall.conf</b>[2](5).</p>
<p><i>action</i></p>
<p>The name of an <i>action</i> declared in <b>shorewall-actions</b>[3](5) or in /usr/share/shorewall[6]/actions.std.</p>
<p><b>ADD(</b><b></b><i>ipset</i><b>:</b><b></b><i>flags</i><b>[:</b><b></b><i>timeout</i><b>])</b></p>
<p>Added in Shorewall 4.4.12. Causes addresses and/or port numbers to be added to the named <i>ipset</i>. The <i>flags</i> specify the address or tuple to be added to the set and must match the type of ipset involved. For example, for an iphash ipset, either the SOURCE or DESTINATION address can be added using <i>flags</i> <b>src</b> or <b>dst</b> respectively (see the -A command in ipset (8)).</p><p>Beginning with Shorewall 5.0.3, an optional <i>timeout</i> can be specified. This is the number of seconds that the new entry in the ipset is to remain valid and overrides any timeout specified when the ipset was created.</p>
<p>ADD is non-terminating. Even if a packet matches the rule, it is passed on to the next rule.</p> <p><b>AUDIT</b>[(accept|drop|reject)]</p>
<p>Added in Shorewall 4.5.10. Audits the packet with the specified type; if the type is omitted, then <b>drop</b> is assumed. Require AUDIT_TARGET support in the kernel and iptables.</p>
<p><b>A_ACCEPT</b>, <b>A_ACCEPT</b><b>+</b> and <b>A_ACCEPT</b><b>!</b></p>
<p>Added in Shorewall 4.4.20. Audited versions of ACCEPT, ACCEPT+ and ACCEPT! respectively. Require AUDIT_TARGET support in the kernel and iptables. A_ACCEPT+ with IPv6 requires Shorewall 4.5.14 or later.</p>
<p><b>A_DROP</b> and<b> A_DROP!</b></p>
<p>Added in Shorewall 4.4.20. Audited versions of DROP and DROP! respectively. Require AUDIT_TARGET support in the kernel and iptables.</p>
<p><b>A_REJECT</b> AND <b>A_REJECT!</b></p>
<p>Added in Shorewall 4.4.20. Audited versions of REJECT and REJECT! respectively. Require AUDIT_TARGET support in the kernel and iptables.</p>
<p><b>?COMMENT</b></p>
<p>the rest of the line will be attached as a comment to the Netfilter rule(s) generated by the following entries. The comment will appear delimited by &quot;/* ... */&quot; in the output of &quot;shorewall show &lt;chain&gt;&quot;. To stop the comment from being attached to further rules, simply include ?COMMENT on a line by itself.</p>
<p><b>CONMARK({</b><b></b><i>mark</i><b>})</b></p>
<p>Added in Shorewall 5.0.7, CONNMARK is identical to MARK with the exception that the mark is assigned to connection to which the packet belongs is marked rather than to the packet itself.</p>
<p><b>CONTINUE</b></p>
<p>For experts only.</p><p>Do not process any of the following rules for this (source zone,destination zone). If the source and/or destination IP address falls into a zone defined later in <b>shorewall-zones</b>[4](5) or in a parent zone of the source or destination zones, then this connection request will be passed to the rules defined for that (those) zone(s). See <b>shorewall-nesting</b>[5](5) for additional information.</p> <p><b>CONTINUE!</b></p>
<p>like CONTINUE but exempts the rule from being suppressed by OPTIMIZE=1 in <b>shorewall.conf</b>[2](5).</p>
<p><b>COUNT</b></p>
<p>Simply increment the rule's packet and byte count and pass the packet to the next rule.</p>
<p><b>DEL(</b><b></b><i>ipset</i><b>:</b><b></b><i>flags</i><b>)</b></p>
<p>Added in Shorewall 4.4.12. Causes an entry to be deleted from the named <i>ipset</i>. The <i>flags</i> specify the address or tuple to be deleted from the set and must match the type of ipset involved. For example, for an iphash ipset, either the SOURCE or DESTINATION address can be deleted using <i>flags</i> <b>src</b> or <b>dst</b> respectively (see the -D command in ipset (8)).</p><p>DEL is non-terminating. Even if a packet matches the rule, it is passed on to the next rule.</p> <p><b>DNAT</b></p>
<p>Forward the request to another system (and optionally another port). Use with IPv6 requires Shorewall 4.5.14 or later.</p>
<p><b>DNAT-</b></p>
<p>Advanced users only.</p><p>Like <b>DNAT</b> but only generates the <b>DNAT</b> iptables rule and not the companion <b>ACCEPT</b> rule. Use with IPv6 requires Shorewall 4.5.14 or later.</p> <p><b>DROP</b></p>
<p>Ignore the request.</p>
<p><b>DROP!</b></p>
<p>like DROP but exempts the rule from being suppressed by OPTIMIZE=1 in <b>shorewall.conf</b>[2](5).</p>
<p><b>HELPER</b></p>
<p>Added in Shorewall 4.5.7. This action requires that the HELPER column contains the name of the Netfilter helper to be associated with connections matching this connection. May only be specified in the NEW section and is useful for being able to specify a helper when the applicable policy is ACCEPT. No destination zone should be specified in HELPER rules.</p>
<p><b>INLINE</b>[(<i>action</i>)]</p>
<p>Added in Shorewall 4.5.16. This action allows you to construct most of the rule yourself using iptables syntax. The part that you specify must follow two semicolons (';;') and is completely free-form. If the target of the rule (the part following 'j') is something that Shorewall supports in the ACTION column, then you may enclose it in parentheses (e.g., INLINE(ACCEPT)). Otherwise, you can include it after the semicolon(s). In this case, you must declare the target as a builtin action in <b>shorewall-actions</b>[3](5).</p><p>Some considerations when using INLINE:</p>

<p>•The <b>p</b>, <b>s</b>, <b>d</b>, <b>i</b>, <b>o</b>, <b>policy</b>, and state match (<b>state</b> or <b>conntrack --ctstate</b>) matches will always appear in the front of the rule in that order.</p>

<p>•When multiple matches are specified, the compiler will keep them in the order in which they appear (excluding the above listed ones), but they will not necessarily be at the end of the generated rule. For example, if addresses are specified in the SOURCE and/or DEST columns, their generated matches will appear after those specified using ';;' or ';'.</p> <p><b>IPTABLES</b>({<i>iptables-target</i> [<i>option</i> ...])</p>
<p>IPv4 only. This action allows you to specify an iptables target with options (e.g., 'IPTABLES(MARK --set-xmark 0x01/0xff)'. If the <i>iptables-target</i> is not one recognized by Shorewall, the following error message will be issued:</p> <pre>    ERROR: Unknown target (<i>iptables-target</i>)</pre> <p>This error message may be eliminated by adding the <i>iptables-</i><i>target</i> as a builtin action in <b>shorewall-actions</b>[3](5).</p>

<p><br/>
<b>Important</b>
<br/>
If you specify REJECT as the <i>iptables-target</i>, the target of the rule will be the iptables REJECT target and not Shorewall's builtin 'reject' chain which is used when REJECT (see below) is specified as the <i>target</i> in the ACTION column.</p> <p><b>IP6TABLES</b>({<i>ip6tables-target</i> [<i>option</i> ...])</p>
<p>IPv6 only. This action allows you to specify an ip6tables target with options (e.g., 'IPTABLES(MARK --set-xmark 0x01/0xff)'. If the <i>ip6tables-target</i> is not one recognized by Shorewall, the following error message will be issued:</p> <pre>    ERROR: Unknown target (<i>ip6tables-target</i>)</pre> <p>This error message may be eliminated by adding the<i> ip6tables-</i><i>target</i> as a builtin action in <b>shorewall-actions</b>[3](5).</p>

<p><br/>
<b>Important</b>
<br/>
If you specify REJECT as the <i>ip6tables-target</i>, the target of the rule will be the i6ptables REJECT target and not Shorewall's builtin 'reject' chain which is used when REJECT (see below) is specified as the <i>target</i> in the ACTION column.</p> <p><b>LOG:</b><b></b><i>level</i></p>
<p>Simply log the packet and continue with the next rule.</p>
<p><i>macro</i><b>[(</b><b></b><i>macrotarget</i><b>)]</b></p>
<p>The name of a macro defined in a file named macro.<i>macro</i>. If the macro accepts an action parameter (Look at the macro source to see if it has PARAM in the TARGET column) then the <i>macro</i> name is followed by the parenthesized <i>macrotarget</i> (<b>ACCEPT</b>, <b>DROP</b>, <b>REJECT</b>, ...) to be substituted for the parameter.</p><p>Example: FTP(ACCEPT).</p>
<p>The older syntax where the macro name and the target are separated by a slash (e.g. FTP/ACCEPT) is still allowed but is deprecated.</p> <p><b>MARK({</b><b></b><i>mark</i><b>})</b></p>
<p>where <i>mark</i> is a packet mark value.</p><p>Added in Shorewall 5.0.7, MARK requires &quot;Mark in filter table&quot; support in your kernel and iptables.</p>
<p>Normally will set the mark value of the current packet. If preceded by a vertical bar (&quot;|&quot;), the mark value will be logically ORed with the current mark value to produce a new mark value. If preceded by an ampersand (&quot;&amp;&quot;), will be logically ANDed with the current mark value to produce a new mark value.</p>
<p>Both &quot;|&quot; and &quot;&amp;&quot; require Extended MARK Target support in your kernel and iptables.</p>
<p>The mark value may be optionally followed by &quot;/&quot; and a mask value (used to determine those bits of the connection mark to actually be set). When a mask is specified, the result of logically ANDing the mark value with the mask must be the same as the mark value.</p> <p><b>NFLOG</b>[(<i>nflog-parameters</i>)]</p>
<p>Added in Shorewall 4.5.9.3. Queues matching packets to a back end logging daemon via a netlink socket then continues to the next rule. See <b>https://shorewall.org/shorewall_logging.html</b>[6].</p><p>The <i>nflog-parameters</i> are a comma-separated list of up to 3 numbers:</p>

<p>•The first number specifies the netlink group (0-65535). If omitted (e.g., NFLOG(,0,10)) then a value of 0 is assumed.</p>

<p>•The second number specifies the maximum number of bytes to copy. If omitted, 0 (no limit) is assumed.</p>

<p>•The third number specifies the number of log messages that should be buffered in the kernel before they are sent to user space. The default is 1.</p>
<p>NFLOG is similar to<b> LOG:NFLOG</b>[(<i>nflog-parameters</i>)], except that the log level is not changed when this ACTION is used in an action or macro body and the invocation of that action or macro specifies a log level.</p> <p><b>NFQUEUE</b>[([<i>queuenumber</i>1[:<i>queuenumber2</i>[c]][,bypass]]|bypass)]</p>
<p>Queues the packet to a user-space application using the nfnetlink_queue mechanism. If a <i>queuenumber</i>1 is not specified, queue zero (0) is assumed. Beginning with Shorewall 4.6.10, the keyword <b>bypass</b> can be given. By default, if no userspace program is listening on an NFQUEUE, then all packets that are to be queued are dropped. When this option is used, the NFQUEUE rule behaves like ACCEPT instead. Also beginning in Shorewall 4.6.10, a second queue number (<i>queuenumber2</i>) may be specified. This specifies a range of queues to use. Packets are then balanced across the given queues. This is useful for multicore systems: start multiple instances of the userspace program on queues x, x+1, .. x+n and use &quot;x:x+n&quot;. Packets belonging to the same connection are put into the same nfqueue.</p><p>Beginning with Shorewall 5.1.0, queuenumber2 may be followed by the letter 'c' to indicate that the CPU ID will be used as an index to map packets to the queues. The idea is that you can improve performance if there's a queue per CPU. Requires the NFQUEUE CPU Fanout capability in your kernel and iptables.</p> <p><b></b><b>NFQUEUE!</b><b>[([</b><b></b><i>queuenumber1</i><b>[:</b><b></b><i>queuenumber2</i><b>[c]][,bypass]]|bypass)]</b></p>
<p>like NFQUEUE but exempts the rule from being suppressed by OPTIMIZE=1 in <b>shorewall.conf</b>[2](5).</p>
<p><b>NONAT</b></p>
<p>Excludes the connection from any subsequent <b>DNAT</b>[-] or <b>REDIRECT</b>[-] rules but doesn't generate a rule to accept the traffic. Use with IPv6 requires Shorewall 4.5.14 or later.</p>
<p><b>QUEUE</b></p>
<p>Queue the packet to a user-space application such as ftwall (http://p2pwall.sf.net). The application may reinsert the packet for further processing.</p>
<p><b>QUEUE!</b></p>
<p>like QUEUE but exempts the rule from being suppressed by OPTIMIZE=1 in <b>shorewall.conf</b>[2](5).</p>
<p><b>REJECT[(</b><b></b><i>option</i><b>)]</b></p>
<p>disallow the request and return an icmp-unreachable or an RST packet. If no option is passed, Shorewall selects the appropriate option based on the protocol of the packet.</p><p>Beginning with Shorewall 5.0.8, the type of reject may be specified in the <i>option</i> paramater. Valid IPv4 <i>option</i> values are:</p>
<p><b>icmp-net-unreachable</b></p>
<p><b>icmp-host-unreachable</b></p>
<p><b>i</b><b>cmp-port-unreachable</b></p>
<p><b>icmp-proto-unreachable</b></p>
<p><b>icmp-net-prohibited</b></p>
<p><b>icmp-host-prohibited</b></p>
<p><b>icmp-admin-prohibited</b></p>
<p><b>icmp-tcp-reset</b> (the PROTO column
<br/> must specify TCP). Beginning with Shorewall 5.1.3, this
<br/> option may also be specified as
<br/> <b>tcp-reset</b>.</p><p>Valid IPv6 <i>option</i> values are:</p><p><b>icmp6-no-route</b></p>
<p><b>no-route</b></p>
<p><b>i</b><b>cmp6-adm-prohibited</b></p>
<p><b>adm-prohibited</b></p>
<p><b>icmp6-addr-unreachable</b></p>
<p><b>addr-unreach</b></p>
<p><b>icmp6-port-unreachable</b></p>
<p><b>tcp-reset</b> (the PROTO column must
<br/> specify TCP)</p> <p><b>REJECT!</b></p>
<p>like REJECT but exempts the rule from being suppressed by OPTIMIZE=1 in <b>shorewall.conf</b>[2](5).</p>
<p><b>REDIRECT</b></p>
<p>Redirect the request to a server running on the firewall. Use with IPv6 requires Shorewall 4.5.14 or later.</p>
<p><b>REDIRECT-</b></p>
<p>Advanced users only.</p><p>Like <b>REDIRECT</b> but only generates the <b>REDIRECT</b> iptables rule and not the companion <b>ACCEPT</b> rule. Use with IPv6 requires Shorewall 4.5.14 or later.</p> <p><b>TARPIT</b> [(<b>tarpit</b> | <b>honeypot</b> | <b>reset</b>)]</p>
<p>Added in Shorewall 4.6.6.</p><p>TARPIT captures and holds incoming TCP connections using no local per-connection resources.</p>
<p>TARPIT only works with the PROTO column set to tcp (6), and is totally application agnostic. This module will answer a TCP request and play along like a listening server, but aside from sending an ACK or RST, no data is sent. Incoming packets are ignored and dropped. The attacker will terminate the session eventually. This module allows the initial packets of an attack to be captured by other software for inspection. In most cases this is sufficient to determine the nature of the attack.</p>
<p>This offers similar functionality to LaBrea &lt;http://www.hackbusters.net/LaBrea/&gt; but does not require dedicated hardware or IPs. Any TCP port that you would normally DROP or REJECT can instead become a tarpit.</p>
<p>The target accepts a single optional parameter:</p>
<p>tarpit</p>
<p>This mode is the default and completes a connection with the attacker but limits the window size to 0, thus keeping the attacker waiting long periods of time. While he is maintaining state of the connection and trying to continue every 60-240 seconds, we keep none, so it is very lightweight. Attempts to close the connection are ignored, forcing the remote side to time out the connection in 12-24 minutes.</p>
<p>honeypot</p>
<p>This mode completes a connection with the attacker, but signals a normal window size, so that the remote side will attempt to send data, often with some very nasty exploit attempts. We can capture these packets for decoding and further analysis. The module does not send any data, so if the remote expects an application level response, the game is up.</p>
<p>reset</p>
<p>This mode is handy because we can send an inline RST (reset). It has no other function.</p> <p><b>ULOG</b>[(<i>ulog-parameters</i>)]</p>
<p>IPv4 only. Added in Shorewall 4.5.10. Queues matching packets to a back end logging daemon via a netlink socket then continues to the next rule. See <b>shorewall-logging(5)</b>[7].</p><p>Similar to<b> LOG:ULOG</b>[(<i>ulog-parameters</i>)], except that the log level is not changed when this ACTION is used in an action or macro body and the invocation of that action or macro specifies a log level.</p> <p>The <i>target</i> may optionally be followed by &quot;:&quot; and a syslog log level (e.g, REJECT:info or Web(ACCEPT):debug). This causes the packet to be logged at the specified level. Note that if the <b>ACTION</b> involves destination network address translation (DNAT, REDIRECT, etc.) then the packet is logged <b>before</b> the destination address is rewritten.</p>
<p>If the <b>ACTION</b> names an <i>action</i> declared in <b>shorewall-actions</b>[3](5) or in /usr/share/shorewall/actions.std then:</p>

<p>•If the log level is followed by &quot;!' then all rules in the action are logged at the log level.</p>

<p>•If the log level is not followed by &quot;!&quot; then only those rules in the action that do not specify logging are logged at the specified level.</p>

<p>•The special log level <b>none!</b> suppresses logging by the action.</p>
<p>You may also specify <b>ULOG</b> (IPv4 only) or <b>NFLOG</b> (must be in upper case) as a log level.This will log to the ULOG or NFLOG target for routing to a separate log through use of ulogd (<b>shorewall-logging(5)</b>[7]).</p>
<p>Actions specifying logging may be followed by a log tag (a string of alphanumeric characters) which is appended to the string generated by the LOGPREFIX (in <b>shorewall.conf</b>[2](5)).</p>
<p>Example: ACCEPT:info:ftp would include 'ftp ' at the end of the log prefix generated by the LOGPREFIX setting.</p> <p><b>SOURCE - </b><b></b><i>source-spec</i><b>[,...]</b></p>
<p>Source hosts to which the rule applies.</p><p><i>source-spec</i> is one of the following:</p>
<p><b></b><i>zone</i><b>[,...[+]]</b></p>
<p>The name of a zone defined in <b>shorewall-zones</b>[4](5). When only the zone name is specified, the packet source may be any host in that zone.</p><p>zone may also be one of the following:</p>
<p>all[+]</p>
<p><b>all</b>, without the &quot;-&quot; means &quot;All Zones, including the firewall zone&quot;. Normally all omits intra-zone traffic, but intra-zone traffic can be included specifying &quot;+&quot;.</p>
<p>any[+]</p>
<p><b>any</b> is equivalent to <b>all</b> when there are no nested zones. When there are nested zones, <b>any</b> only refers to top-level zones (those with no parent zones). Note that <b>any</b> excludes all vserver zones, since those zones are nested within the firewall zone.</p>
<p>none</p>
<p>When <b>none</b> is used either in the <b>SOURCE</b> or <b>DEST</b> column, the rule is ignored.</p>
<p>Similar to with <b>all</b> and <b>any</b>, intra-zone traffic is normally excluded when multiple zones are listed. Intra-zone traffic may be included by following the list with a plus sign (&quot;+&quot;).</p>
<p><b>all</b> and <b>any</b> may be followed by an exclamation point (&quot;!&quot;) and a comma-separated list of zone names to be omitted.</p> <p><i>zone</i>:[!]<i>interface</i></p>
<p>When this form is used, <i>interface</i> must be the name of an interface associated with the named <i>zone</i> in either <b>shorewall-interfaces</b>[8](5) or <b>shorewall-hosts</b>[9](5). Only packets from hosts in the <i>zone</i> that arrive through the named interface will match the rule.</p><p>Beginning with Shorweall 5.2.1, the <i>interface</i> may be preceded with '!' which matches all interfaces associated with the zone except the one specified.</p> <p><i>zone</i>:<i>address</i>[,...]</p>
<p>where address can be:</p>
<p>•A host or network IP address. A network address may be followed by exclusion (see <b>shorewall-exclusion</b>[10](5)).</p>

<p>•An address range, specified using the syntax <i>lowaddress</i>-<i>highaddress</i>.</p>

<p>•+<i>ipset</i> where <i>ipset</i> is the name of an ipset and must be preceded by a plus sign (&quot;+&quot;).</p>

<p>•A MAC address in Shorewall format (preceded by a tilde (&quot;~&quot;) and with the hex byte values separated by dashes (e.g., &quot;~00-0a-f6-04-9c-7d&quot;).</p>

<p>•^<i>country-code</i> where country-code is a two-character ISO-3661 country code preceded by a caret (&quot;^&quot;).</p>

<p>•^<i>country-code-list</i> where <i>country-code-list</i> is a comma-separated list of up to 15 ISO-3661 country codes enclosed in square brackets (&quot;[...]&quot;).</p>

<p>•The primary IP address of a firewall interface can be specified by an ampersand ('&amp;') followed by the logical name of the interface as found in the INTERFACE column of <b>shorewall-interfaces</b>[8] (5).</p> <p><i>zone</i>:<i>interface</i>:<i>address</i>[,...]</p>
<p>This form combines the preceding two and requires that both the incoming interface and source address match.</p>
<p><i>zone</i>:<i>exclusion</i></p>
<p>This form matches if the host IP address does not match any of the entries in the exclusion (see <b>shorewall-exclusion</b>[10](5)).</p>
<p><i>zone</i>:<i>interface</i>:<i>exclusion</i></p>
<p>This form matches packets from the named <i>zone</i> entering through the specified <i>interface</i> where the source address does not match any entry in the <i>exclusion</i>.</p>
<p>Beginning with Shorewall 5.1.0, multiple <i>source-spec</i>s may be listed, provided that extended forms of the source-spec are used: <i>zone</i>:(<i>interface</i>)</p>
<p><i>zone</i>:(<i>address</i>[,...])</p>
<p>zone:(interface:address[,...])</p>
<p><i>zone</i>:(<i>exclusion</i>)</p>
<p><i>zone</i>:(<i>interface</i>:<i>exclusion</i>) Examples:</p>
<p>dmz:192.168.2.2</p>
<p>Host 192.168.2.2 in the DMZ</p>
<p>net:155.186.235.0/24</p>
<p>Subnet 155.186.235.0/24 on the Internet</p>
<p>loc:192.168.1.1,192.168.1.2</p>
<p>Hosts 192.168.1.1 and 192.168.1.2 in the local zone.</p>
<p>loc:~00-A0-C9-15-39-78</p>
<p>Host in the local zone with MAC address 00:A0:C9:15:39:78.</p>
<p>net:192.0.2.11-192.0.2.17</p>
<p>Hosts 192.0.2.11-192.0.2.17 in the net zone.</p>
<p>net:!192.0.2.11-192.0.2.17</p>
<p>All hosts in the net zone except for 192.0.2.11-192.0.2.17.</p>
<p>net:155.186.235.0/24!155.186.235.16/28</p>
<p>Subnet 155.186.235.0/24 on the Internet except for 155.186.235.16/28</p>
<p>$FW:&amp;eth0</p>
<p>The primary IP address of eth0 in the firewall zone.</p>
<p>loc,dmz</p>
<p>Both the <b>loc</b> and <b>dmz</b> zones.</p>
<p>all!dmz</p>
<p>All but the <b>dmz</b> zone.</p>
<p>all+!$FW</p>
<p>All but the firewall zone and applies to intrazone traffic.</p>
<p>net:^CN</p>
<p>China.</p>
<p>loc:(eth1:1.2.3.4,2.3.4.5),dmz:(eth2:5.6.7.8,9.10.11.12),net</p>
<p>Hosts 1.2.3.4 and 2.3.4.5 in the loc zone when the packet arrives through eth1 plus hosts 5.6.7.8 and 9.10.11.12 in the dmz zone when the packet arrives through eth2 plus all of the net zone.</p>
<p>dmz:[2002:ce7c:2b4:1::2]</p>
<p>Host 2002:ce7c:92b4:1::2 in the DMZ</p>
<p>net:2001:4d48:ad51:24::/64</p>
<p>Subnet 2001:4d48:ad51:24::/64 on the Internet</p>
<p>loc:[2002:cec792b4:1::2],[2002:cec792b4:1::44]</p>
<p>Hosts 2002:cec792b4:1::2 and 2002:cec792b4:1::44 in the local zone.</p>
<p>loc:~00-A0-C9-15-39-78</p>
<p>Host in the local zone with MAC address 00:A0:C9:15:39:78.</p>
<p>net:[2001:4d48:ad51:24::]/64![2001:4d48:ad51:24:6::]/80</p>
<p>Subnet 2001:4d48:ad51:24::/64 on the Internet except for 2001:4d48:ad51:24:6::/80.</p> <p><b>DEST - </b><b></b><i>dest-spec</i><b>[,...]</b></p>
<p>Destination hosts to which the rule applies.</p><p><i>dest-spec</i> is one of the following:</p>
<p><b></b><i>zone</i><b>[,...[+]]</b></p>
<p>The name of a zone defined in <b>shorewall-zones</b>[4](5). When only the zone name is specified, the packet destination may be any host in that zone.</p><p>zone may also be one of the following:</p>
<p>all[+]</p>
<p><b>all</b>, without the &quot;-&quot; means &quot;All Zones, including the firewall zone&quot;. Normally all omits intra-zone traffic, but intra-zone traffic can be included specifying &quot;+&quot;.</p>
<p>any[+]</p>
<p><b>any</b> is equivalent to <b>all</b> when there are no nested zones. When there are nested zones, <b>any</b> only refers to top-level zones (those with no parent zones). Note that <b>any</b> excludes all vserver zones, since those zones are nested within the firewall zone.</p>
<p>none</p>
<p>When <b>none</b> is used either in the <b>SOURCE</b> or <b>DEST</b> column, the rule is ignored.</p>
<p>Similar to with <b>all</b> and <b>any</b>, intra-zone traffic is normally excluded when multiple zones are listed. Intra-zone traffic may be included by following the list with a plus sign (&quot;+&quot;).</p>
<p><b>all</b> and <b>any</b> may be followed by an exclamation point (&quot;!&quot;) and a comma-separated list of zone names to be omitted.</p> <p><i>zone</i>:[!]<i>interface</i></p>
<p>When this form is used, <i>interface</i> must be the name of an interface associated with the named <i>zone</i> in either <b>shorewall-interfaces</b>[8](5) or <b>shorewall-hosts</b>[11](5). Only packets to hosts in the <i>zone</i> that are sent through the named interface will match the rule.</p><p>Beginning with Shorweall 5.2.1, the <i>interface</i> may be preceded with '!' which matches all interfaces associated with the zone except the one specified.</p> <p><i>zone</i>:<i>address</i>[,...]</p>
<p>where address can be:</p>
<p>•A host or network IP address. A network address may be followed by exclusion (see <b>shorewall-exclusion</b>[10](5)).</p>

<p>•An address range, specified using the syntax <i>lowaddress</i>-<i>highaddress</i>.</p>

<p>•+<i>ipset</i> where <i>ipset</i> is the name of an ipset and must be preceded by a plus sign (&quot;+&quot;).</p>

<p>•^<i>country-code</i> where country-code is a two-character ISO-3661 country code preceded by a caret (&quot;^&quot;).</p>

<p>•^<i>country-code-list</i> where <i>country-code-list</i> is a comma-separated list of up to 15 ISO-3661 country codes enclosed in square brackets (&quot;[...]&quot;).</p>

<p>•The primary IP address of a firewall interface can be specified by an ampersand ('&amp;') followed by the logical name of the interface as found in the INTERFACE column of <b>shorewall-interfaces</b>[8] (5).</p> <p><i>zone</i>:[!]<i>interface</i>:<i>address</i>[,...]</p>
<p>This form combines the preceding two and requires that both the outgoing interface and destinationaddress match.</p><p>Beginning with Shorweall 5.2.1, the <i>interface</i> may be preceded with '!' which matches all interfaces associated with the zone except the one specified.</p> <p><i>zone</i>:<i>exclusion</i></p>
<p>This form matches if the host IP address does not match any of the entries in the exclusion (see <b>shorewall-exclusion</b>[10](5)).</p>
<p><i>zone</i>:[!]<i>interface</i>:<i>exclusion</i></p>
<p>This form matches packets to the named <i>zone</i> leaving through the specified <i>interface</i> where the destination address does not match any entry in the <i>exclusion</i>.</p><p>Beginning with Shorweall 5.2.1, the <i>interface</i> may be preceded with '!' which matches all interfaces associated with the zone except the one specified.</p> <p>[<i>zone</i>]:[<i>server-IP</i>][:<i>port-or-port-range</i>[:random]]</p>
<p>This form applies when the ACTION is DNAT[-] or REDIRECT[-]. The zone may be omitted in REDIRECT rules ($FW is assumed) and must be omitted in DNAT-, REDIRECT- and NONAT rules.</p><p><i>server-IP</i> is not allowed in REDIRECT rules and may be omitted in DNAT[-] rules provided that <i>port-or-port-range</i> is included.</p>

<p>•The IP address of the server to which the packet is to be sent.</p>

<p>•A range of IP address with the low and high address separated by a dash (:&quot;-&quot;). Connections are distributed among the IP addresses in the range.</p>
<p>If <i>server-IP </i>is omitted in a DNAT[-] rule, only the destination port number is modified by the rule.</p>
<p>port-or-port-range may be:</p>

<p>•An integer port number in the range 1 - 65535.</p>

<p>•The name of a service from /etc/services.</p>

<p>•A port range with the low and high integer port numbers separated by a dash (&quot;-&quot;). Connections are distributed among the ports in the range.</p>
<p>If <b>random</b> is specified, port mapping will be randomized.</p> <p>If the DEST <i>zone</i> is a bport zone, then either:</p>

<p>1.the SOURCE must be <b>all[+]</b>, or</p>

<p>2.the SOURCE <i>zone</i> must be another bport zone associated with the same bridge, or</p>

<p>3.the SOURCE <i>zone</i> must be an ipv4 zone that is associated with only the same bridge.</p>
<p>Beginning with Shorewall 5.1.0, multiple <i>dest-spec</i>s may be listed, provided that extended forms of the source-spec are used: <i>zone</i>:(<i>interface</i>)</p>
<p><i>zone</i>:(<i>address</i>[,...])</p>
<p>zone:(interface:address[,...])</p>
<p><i>zone</i>:(<i>exclusion</i>)</p>
<p><i>zone</i>:(<i>interface</i>:<i>exclusion</i>) Multiple <i>dest-spec</i>s are not permitted in DNAT[-] and REDIRECT[-] rules.</p>
<p>Examples:</p>
<p>dmz:192.168.2.2</p>
<p>Host 192.168.2.2 in the DMZ</p>
<p>net:155.186.235.0/24</p>
<p>Subnet 155.186.235.0/24 on the Internet</p>
<p>loc:192.168.1.1,192.168.1.2</p>
<p>Hosts 192.168.1.1 and 192.168.1.2 in the local zone.</p>
<p>net:192.0.2.11-192.0.2.17</p>
<p>Hosts 192.0.2.11-192.0.2.17 in the net zone.</p>
<p>net:!192.0.2.11-192.0.2.17</p>
<p>All hosts in the net zone except for 192.0.2.11-192.0.2.17.</p>
<p>net:155.186.235.0/24!155.186.235.16/28</p>
<p>Subnet 155.186.235.0/24 on the Internet except for 155.186.235.16/28</p>
<p>$FW:&amp;eth0</p>
<p>The primary IP address of eth0 in the firewall zone.</p>
<p>loc,dmz</p>
<p>Both the <b>loc</b> and <b>dmz</b> zones.</p>
<p>all!dmz</p>
<p>All but the <b>dmz</b> zone.</p>
<p>net:^CN</p>
<p>China.</p>
<p>dmz:192.168.10.4:25</p>
<p>Port 25 on server 192.168.10.4 in the dmz zone (DNAT rule).</p>
<p>loc:(eth1:1.2.3.4,2.3.4.5),dmz:(eth2:5.6.7.8,9.10.11.12),net</p>
<p>Hosts 1.2.3.4 and 2.3.4.5 in the loc zone when the packet arrives through eth1 plus hosts 5.6.7.8 and 9.10.11.12 in the dmz zone when the packet arrives through eth2 plus all of the net zone.</p> <p><b>PROTO</b>- {<b>-</b>|<b>tcp:[!]syn</b>|<b>ipp2p</b>|<b>ipp2p:udp</b>|<b>ipp2p:all</b>|<i>protocol-number</i>|<i>protocol-name</i>|<b>all}</b></p>
<p>Optional Protocol - <b>ipp2p</b>* requires ipp2p match support in your kernel and iptables. <b>tcp:syn</b> implies <b>tcp</b> plus the SYN flag must be set and the RST, ACK and FIN flags must be reset. Beginning with Shorewall 5.1.3, you may also specify <b>tcp:!syn</b>, which matches if SYN is not set or if RST, ACK or FIN is set.</p><p>Beginning with Shorewall 4.4.19, this column can contain a comma-separated list of protocol-numbers and/or protocol names.</p> <p><b>DPORT</b> - {<b>-</b>|<i>port-name-number-or-range</i>[<b>,</b><i>port-name-number-or-range</i>]...|+<i>ipset</i>}</p>
<p>Optional destination Ports. A comma-separated list of Port names (from <a href="/docs/linux/man/5-services/">services</a>(5)), port numbers or port ranges; if the protocol is <b>icmp</b>, this column is interpreted as the destination icmp-type(s). ICMP types may be specified as a numeric type, a numeric type and code separated by a slash (e.g., 3/4), or a typename. See <b>https://shorewall.org/configuration_file_basics.htm#ICMP</b>[12]. Note that prior to Shorewall 4.4.19, only a single ICMP type may be listed.</p><p>If the protocol is <b>ipp2p</b>, this column is interpreted as an ipp2p option without the leading &quot;--&quot; (example <b>bit</b> for bit-torrent). If no port is given, <b>ipp2p</b> is assumed.</p>
<p>A port range is expressed as <i>lowport</i>:<i>highport</i>.</p>
<p>This column is ignored if <b>PROTO</b> = <b>all</b> but must be entered if any of the following columns are supplied. In that case, it is suggested that this field contain a dash (<b>-</b>).</p>
<p>If your kernel contains multi-port match support, then only a single Netfilter rule will be generated if in this list and the <b>SPORT</b> list below:</p>
<p>1. There are 15 or less ports listed.</p>
<p>2. No port ranges are included or your kernel and iptables contain extended multi-port match support.</p>
<p>Beginning with Shorewall 4.6.0, an <i>ipset</i> name can be specified in this column. This is intended to be used with bitmap:port ipsets.</p>
<p>This column was formerly labelled DEST PORT(S).</p> <p><b>SPORT</b> - {<b>-</b>|<i>port-name-number-or-range</i>[<b>,</b><i>port-name-number-or-range</i>]...|+<i>ipset</i>}</p>
<p>Optional port(s) used by the client. If omitted, any source port is acceptable. Specified as a comma- separated list of port names, port numbers or port ranges.</p><p>Beginning with Shorewall 4.5.15, you may place '=' in this column, provided that the DPORT column is non-empty. This causes the rule to match when either the source port or the destination port in a packet matches one of the ports specified in DEST PORTS(S). Use of '=' requires multi-port match in your iptables and kernel.</p>

<p><br/>
<b>Warning</b>
<br/>
Unless you really understand IP, you should leave this column empty or place a dash (<b>-</b>) in the column. Most people who try to use this column get it wrong.</p>
<p>If you don't want to restrict client ports but need to specify an <b>ORIGDEST</b> in the next column, then place &quot;-&quot; in this column.</p><p>If your kernel contains multi-port match support, then only a single Netfilter rule will be generated if in this list and the <b>DPORT</b> list above:</p>
<p>1. There are 15 or less ports listed.</p>
<p>2. No port ranges are included or your kernel and iptables contain extended multi-port match support.</p>
<p>Beginning with Shorewall 4.6.0, an <i>ipset</i> name can be specified in this column. This is intended to be used with bitmap:port ipsets.</p>
<p>This column was formerly labelled SOURCE PORT(S).</p> <p><b>ORIGDEST</b> - [<b>-</b>|<i>address</i>[,<i>address</i>]...[<i>exclusion</i>]|<i>exclusion</i>]</p>
<p>Optional. If ACTION is <b>DNAT</b>[<b>-</b>] or <b>REDIRECT</b>[<b>-</b>] then if this column is included and is different from the IP address given in the <b>DEST</b> column, then connections destined for that address will be forwarded to the IP and port specified in the <b>DEST</b> column.</p><p>A comma-separated list of addresses may also be used. This is most useful with the <b>REDIRECT</b> target where you want to redirect traffic destined for particular set of hosts. Finally, if the list of addresses begins with &quot;!&quot; (<i>exclusion</i>) then the rule will be followed only if the original destination address in the connection request does not match any of the addresses listed.</p>
<p>Beginning with Shorewall 4.4.17, the primary IP address of a firewall interface can be specified by an ampersand ('&amp;') followed by the logical name of the interface as found in the INTERFACE column of <b>shorewall-interfaces</b>[8] (5).</p>
<p>For other actions, this column may be included and may contain one or more addresses (host or network) separated by commas. Address ranges are not allowed. When this column is supplied, rules are generated that require that the original destination address matches one of the listed addresses. This feature is most useful when you want to generate a filter rule that corresponds to a <b>DNAT-</b> or <b>REDIRECT-</b> rule. In this usage, the list of addresses should not begin with &quot;!&quot;.</p>
<p>It is also possible to specify a set of addresses then exclude part of those addresses. For example, <b>192.168.1.0/24!192.168.1.16/28</b> specifies the addresses 192.168.1.0-182.168.1.15 and 192.168.1.32-192.168.1.255. See <b>shorewall-exclusion</b>[10](5).</p>
<p>See <b>https://shorewall.org/PortKnocking.html</b>[13] for an example of using an entry in this column with a user-defined action rule.</p>
<p>This column was formerly labelled ORIGINAL DEST.</p> <p><b>RATE</b> - <i>limit</i></p>
<p>where <i>limit</i> is one of:</p><p>[<b>-</b>|[{<b>s</b>|<b>d</b>}[/<i>vlsm</i>]:[<i>name</i>[(<i>ht-buckets</i>,<i>ht-max</i>)]:]<i>rate</i><b>/</b>{<b>sec</b>|<b>min</b>|<b>hour</b>|<b>day</b>}[:<i>burst</i>]</p>
<p>[<b>s</b>[/<i>vlsm1</i>]:][<i>name</i>1[(<i>ht-buckets1</i>,<i>ht-max1</i>)]:]<i>rate1</i><b>/</b>{<b>sec</b>|<b>min</b>|<b>hour</b>|<b>day</b>}[:<i>burst1</i>],[<b>d</b>[/<i>vlsm2</i>:][<i>name</i>2[(<i>ht-buckets2</i>,<i>ht-max2</i>)]:]<i>rate2</i><b>/</b>{<b>sec</b>|<b>min</b>|<b>hour</b>|<b>day</b>}[:<i>burst2</i>]</p><p>You may optionally rate-limit the rule by placing a value in this column:</p><p><i>rate*</i> is the number of connections per interval (<b>sec</b> or <b>min</b>) and <i>burst</i>* is the largest burst permitted. If no <i>burst</i> is given, a value of 5 is assumed. There may be no no white-space embedded in the specification.</p>
<p>Example: <b>10/sec:20</b></p>
<p>When <b>s:</b> or <b>d:</b> is specified, the rate applies per source IP address or per destination IP address respectively. The <i>name</i>s may be chosen by the user and specify a hash table to be used to count matching connections. If not given, the name <b>shorewallN</b> (where N is a unique integer) is assumed. Where more than one rule or POLICY specifies the same name, the connections counts for the rules are aggregated and the individual rates apply to the aggregated count. Beginning with Shorewall 5.2.1, the <b>s</b> or <b>d</b> may be followed by a slash (&quot;/&quot;) and an integer <i>vlsm</i>. When a <i>vlsm</i> is specified, all source or destination addresses encountered will be grouped according to the given prefix length and the so-created subnet will be subject to the rate limit.</p>
<p>Example: <b>s/24::10/sec</b></p>
<p>Beginning with Shorewall 4.6.5, two<i> limit</i>s may be specified, separated by a comma. In this case, the first limit (<i>name1</i>, <i>rate1</i>, burst1) specifies the per-source IP limit and the second limit specifies the per-destination IP limit.</p>
<p>Example: <b>client:10/sec:20,:60/sec:100</b></p>
<p>In this example, the 'client' hash table will be used to enforce the per-source limit and the compiler will pick a unique name for the hash table that tracks the per-destination limit.</p>
<p>Beginning with Shorewall 5.2.1, the table name, if any, may be followed by two integers separated by commas and enclosed in parentheses. The first integer (<i>ht-buckets</i>) specifies the number of buckets in the generated hash table. The second integer (<i>ht-max</i>) specifies the maximum number of entries in the hash table.</p>
<p>Example: <b>s:netfw(1024,65536):10/sec</b></p>
<p>This column was formerly labelled RATE LIMIT.</p> <p><b>USER</b> - [<b>!</b>][<i>user-name-or-number</i>][<b>:</b><i>group-name-or-number</i>][,...]</p>
<p>This optional column may only be non-empty if the SOURCE is the firewall itself.</p><p>When this column is non-empty, the rule applies only if the program generating the output is running under the effective <i>user</i> and/or <i>group</i> specified (or is NOT running under that id if &quot;!&quot; is given).</p>
<p>Beginning with Shorewall 4.5.8, multiple user or group names/ids separated by commas may be specified.</p>
<p>Examples:</p>
<p>joe</p>
<p>program must be run by joe</p>
<p>:kids</p>
<p>program must be run by a member of the 'kids' group</p>
<p>!:kids</p>
<p>program must not be run by a member of the 'kids' group</p>
<p>2001-2099</p>
<p>UIDs 2001 through 2099 (Shorewall 4.5.6 and later)</p>
<p>This column was formerly labelled USER/GROUP.</p> <p><b>MARK</b> - [<b>!</b>]<i>value</i>[/<i>mask</i>][<b>:C</b>]</p>
<p>Defines a test on the existing packet or connection mark. The rule will match only if the test returns true.</p><p>If you don't want to define a test but need to specify anything in the following columns, place a &quot;-&quot; in this field.</p>
<p>!</p>
<p>Inverts the test (not equal)</p>
<p><i>value</i></p>
<p>Value of the packet or connection mark.</p>
<p><i>mask</i></p>
<p>A mask to be applied to the mark before testing.</p>
<p><b>:C</b></p>
<p>Designates a connection mark. If omitted, the packet mark's value is tested.</p> <p><b>CONNLIMIT</b> - [d:][<b>!</b>]<i>limit</i>[:<i>mask</i>]</p>
<p>May be used to limit the number of simultaneous connections to/from each individual host or network to <i>limit</i> connections. Requires connlimit match in your kernel and iptables. While the limit is only checked on rules specifying CONNLIMIT, the number of current connections is calculated over all current connections from the SOURCE or DESTINATION host. By default, limiting is done by SOURCE host or net, but if the specification begins with <b>d:</b>, then limiting will be donw by destination host or net.</p><p>By default, the limit is applied to each host but can be made to apply to networks of hosts by specifying a <i>mask</i>. The <i>mask</i> specifies the width of a VLSM mask to be applied to the source address; the number of current connections is then taken over all hosts in the subnet <i>source-address</i>/<i>mask</i>. When<b> !</b> is specified, the rule matches when the number of connection exceeds the <i>limit</i>.</p> <p><b>TIME</b> - <i>timeelement</i>[&amp;<i>timeelement</i>...]</p>
<p>May be used to limit the rule to a particular time period each day, to particular days of the week or month, or to a range defined by dates and times. Requires time match support in your kernel and iptables.</p><p><i>timeelement</i> may be:</p>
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
<p>where <i>dd</i> is an ordinal day of the month</p> <p>datestart=<i>yyyy</i>[-<i>mm</i>[-<i>dd</i>[<b>T</b><i>hh</i>[:<i>mm</i>[:<i>ss</i>]]]]]</p>
<p>Defines the starting date and time.</p>
<p>datestop=<i>yyyy</i>[-<i>mm</i>[-<i>dd</i>[<b>T</b><i>hh</i>[:<i>mm</i>[:<i>ss</i>]]]]]</p>
<p>Defines the ending date and time.</p> <p><b>HEADERS - [!][any:|exactly:]</b><i>header-list </i>(Optional - Added in Shorewall 4.4.15)</p>
<p>This column is only used in IPv6. In IPv4, supply &quot;-&quot; in this column if you with to place a value in one of the following columns.</p><p>The <i>header-list</i> consists of a comma-separated list of headers from the following list.</p>
<p><b>auth</b>, <b>ah</b>, or <b>51</b></p>
<p>Authentication Headers extension header.</p>
<p><b>esp</b>, or <b>50</b></p>
<p>Encrypted Security Payload extension header.</p>
<p><b>hop</b>, <b>hop-by-hop</b> or <b>0</b></p>
<p>Hop-by-hop options extension header.</p>
<p><b>route</b>, <b>ipv6-route</b> or <b>43</b></p>
<p>IPv6 Route extension header.</p>
<p><b>frag</b>, <b>ipv6-frag</b> or <b>44</b></p>
<p>IPv6 fragmentation extension header.</p>
<p><b>none</b>, <b>ipv6-nonxt</b> or <b>59</b></p>
<p>No next header</p>
<p><b>proto</b>, <b>protocol</b> or <b>255</b></p>
<p>Any protocol header.</p>
<p>If <b>any:</b> is specified, the rule will match if any of the listed headers are present. If <b>exactly:</b> is specified, the will match packets that exactly include all specified headers. If neither is given, <b>any:</b> is assumed.</p>
<p>If <b>!</b> is entered, the rule will match those packets which would not be matched when <b>!</b> is omitted.</p> <p><b>SWITCH - [!]</b><b></b><i>switch-name</i><b>[={0|1}]</b></p>
<p>Added in Shorewall 4.4.24 and allows enabling and disabling the rule without requiring <b>shorewall reload</b>.</p><p>The rule is enabled if the value stored in /proc/net/nf_condition/<i>switch-name</i> is 1. The rule is disabled if that file contains 0 (the default). If '!' is supplied, the test is inverted such that the rule is enabled if the file contains 0.</p>
<p>Within the <i>switch-name</i>, '@0' and '@{0}' are replaced by the name of the chain to which the rule is a added. The <i>switch-name</i> (after '@...' expansion) must begin with a letter and be composed of letters, decimal digits, underscores or hyphens. Switch names must be 30 characters or less in length.</p>
<p>Switches are normally <b>off</b>. To turn a switch <b>on</b>:</p>
<p><b>echo 1 &gt;</b>
<br/>
<b> /proc/net/nf_condition/</b><b></b><i>switch-name</i></p><p>To turn it <b>off</b> again:</p><p><b>echo 0 &gt;</b>
<br/>
<b> /proc/net/nf_condition/</b><b></b><i>switch-name</i></p><p>Switch settings are retained over <b>shorewall reload</b>.</p><p>Beginning with Shorewall 4.5.10, when the <i>switch-name</i> is followed by <b>=0</b> or <b>=1</b>, then the switch is initialized to off or on respectively by the <b>start</b> command. Other commands do not affect the switch setting.</p> <p><b>HELPER</b> - [helper]</p>
<p>Added in Shorewall 4.5.7.</p><p>In the NEW section, causes the named conntrack <i>helper</i> to be associated with this connection; the contents of this column are ignored unless ACTION is ACCEPT*, DNAT* or REDIRECT*.</p>
<p>In the RELATED section, will only match if the related connection has the named <i>helper</i> associated with it.</p>
<p>The <i>helper</i> may be one of:</p>
<p><b>amanda</b></p>
<p><b>ftp</b></p>
<p><b>irc</b></p>
<p><b>netbios-ns</b></p>
<p><b>pptp</b></p>
<p><b>Q.931</b></p>
<p><b>RAS</b></p>
<p><b>sane</b></p>
<p><b>sip</b></p>
<p><b>snmp</b></p>
<p><b>tftp</b></p><p>If the HELPERS option is specified in <b>shorewall.conf</b>[2](5), then any module specified in this column must be listed in the HELPERS setting.</p> <h2>EXAMPLES</h2>
<p>Example 1:</p>
<p>Accept SMTP requests from the DMZ to the internet</p> <pre>         #ACTION SOURCE  DEST      PROTO      DPORT   SPORT   ORIGDEST
         ACCEPT  dmz     net       tcp        smtp</pre> <p>Example 2:</p>
<p>Forward all ssh and http connection requests from the internet to local system 192.168.1.3</p> <pre>        #ACTION SOURCE  DEST            PROTO   DPORT   SPORT   ORIGDEST
        DNAT    net     loc:192.168.1.3 tcp     ssh,http</pre> <p>Example 3:</p>
<p>Forward all http connection requests from the internet to local system 192.168.1.3 with a limit of 3 per second and a maximum burst of 10</p> <pre>        #ACTION SOURCE DEST             PROTO  DPORT SPORT   ORIGDEST RATE
        DNAT    net    loc:192.168.1.3  tcp    http  -       -        3/sec:10</pre> <p>Example 4:</p>
<p>Redirect all locally-originating www connection requests to port 3128 on the firewall (Squid running on the firewall system) except when the destination address is 192.168.2.2</p> <pre>        #ACTION  SOURCE DEST      PROTO DPORT   SPORT   ORIGDEST
        REDIRECT loc    3128      tcp   www      -      !192.168.2.2</pre> <p>Example 5:</p>
<p>All http requests from the internet to address 130.252.100.69 are to be forwarded to 192.168.1.3</p> <pre>        #ACTION  SOURCE DEST            PROTO   DPORT   SPORT   ORIGDEST
        DNAT      net   loc:192.168.1.3 tcp     80      -       130.252.100.69</pre> <p>Example 6:</p>
<p>You want to accept SSH connections to your firewall only from internet IP addresses 130.252.100.69 and 130.252.100.70</p> <pre>        #ACTION  SOURCE DEST            PROTO   DPORT   SPORT   ORIGDEST
        ACCEPT   net:130.252.100.69,130.252.100.70 \
                        $FW             tcp     22</pre> <p>Example 7:</p>
<p>You wish to accept connections from the internet to your firewall on port 2222 and you want to forward them to local system 192.168.1.3, port 22</p> <pre>        #ACTION  SOURCE DEST                PROTO   DPORT   SPORT   ORIGDEST
        DNAT     net    loc:192.168.1.3:22  tcp     2222</pre> <p>Example 8:</p>
<p>You want to redirect connection requests to port 80 randomly to the port range 81-90.</p> <pre>        #ACTION  SOURCE DEST                PROTO DPORT   SPORT   ORIGDEST
        REDIRECT net    $FW::81-90:random   tcp   www</pre> <p>Example 9:</p>
<p>Shorewall does not impose as much structure on the Netfilter rules in the 'nat' table as it does on those in the filter table. As a consequence, when using Shorewall versions before 4.1.4, care must be exercised when using DNAT and REDIRECT rules with zones defined with wildcard interfaces (those ending with '+'. Here is an example:</p><p><b>shorewall-zones</b>[4](5):</p>
 <pre>        #ZONE       TYPE    OPTIONS
        fw          firewall
        net         ipv4
        dmz         ipv4
        loc         ipv4</pre> <p><b>shorewall-interfaces</b>[8](5):</p>
 <pre>        #ZONE       INTERFACE       BROADCAST      OPTIONS
        net         ppp0
        loc         eth1            detect
        dmz         eth2            detect
        -           ppp+                           # Addresses are assigned from 192.168.3.0/24</pre> <p><b>shorewall-host</b>[11](5):</p>
 <pre>        #ZONE       HOST(S)              OPTIONS
        loc         ppp+:192.168.3.0/24</pre> <p>rules:</p>
 <pre>        #ACTION     SOURCE          DEST       PROTO       DPORT
        REDIRECT    loc             3128       tcp         80                                                   </pre> <p>Note that it would have been tempting to simply define the loc zone entirely in shorewall-interfaces(8):</p>
 <pre>        #******************* INCORRECT *****************
        #ZONE       INTERFACE       BROADCAST      OPTIONS
        net         ppp0
        loc         eth1            detect
        loc         ppp+
        dmz         eth2</pre> <p>This would have made it impossible to run a internet-accessible web server in the DMZ because all traffic entering ppp+ interfaces would have been redirected to port 3128 on the firewall and there would have been no net-&gt;fw ACCEPT rule for that traffic.</p> <p>Example 10:</p>
<p>Add the tuple (source IP, dest port, dest IP) of an incoming SSH connection to the ipset S:</p> <pre>        #ACTION                       SOURCE           DEST           PROTO       DPORT
        ADD(+S:dst,src,dst)           net              fw             tcp         22</pre> <p>Example 11:</p>
<p>You wish to limit SSH connections from remote systems to 1/min with a burst of three (to allow for limited retry):</p> <pre>        #ACTION     SOURCE          DEST       PROTO       DPORT        SPORT     ORIGDEST         RATE
        SSH(ACCEPT) net             all        -           -            -         -                s:1/min:3</pre> <p>Example 12:</p>
<p>Forward port 80 to dmz host $BACKUP if switch 'primary_down' is on.</p> <pre>        #ACTION     SOURCE          DEST        PROTO       DPORT        SPORT     ORIGDEST   RATE      USER      MARK    CONNLIMIT     TIME     HEADERS    SWITCH
        DNAT        net             dmz:$BACKUP tcp         80           -         -          -         -         -       -             -        -          primary_down</pre> <p>Example 13:</p>
<p>Drop all email from the <i>Anonymous Proxy</i> and <i>Satellite Provider</i> address ranges:</p> <pre>        #ACTION                       SOURCE           DEST           PROTO       DPORT
        DROP                          net:^A1,A2       fw             tcp         25</pre> <p>Example 14:</p>
<p>You want to generate your own rule involving iptables targets and matches not supported by Shorewall.</p> <pre>        #ACTION                       SOURCE           DEST           PROTO       DPORT
        INLINE                        $FW              net ; -p 6 -m mickey-mouse --name test -m set --match-set set1 src -m mickey-mouse --name test2 -j SECCTX --name test3</pre> <p>The above will generate the following iptables-restore input:</p>
 <pre>        -A fw2net -p 6 -m mickey-mouse --name test -m set --match-set set1 src -m mickey-mouse --name test2 -j SECCTX --name test3</pre> <p>Note that SECCTX must be defined as a builtin action in <b>shorewall-actions</b>[3](5):</p>
 <pre>        #ACTION            OPTIONS
        SECCTX             builtin</pre> <p>Example 15:</p>
<p>You want to accept SSH connections to your firewall only from internet IP addresses 2002:ce7c::92b4:1::2 and 2002:ce7c::92b4:1::22</p> <pre>        #ACTION  SOURCE DEST            PROTO   DPORT   SPORT   ORIGDEST
        ACCEPT   net:&lt;2002:ce7c::92b4:1::2,2002:ce7c::92b4:1::22&gt; \
                        $FW              tcp     22</pre> <h2>FILES</h2>
<p>/etc/shorewall/rules</p>
<p>/etc/shorewall6/rules</p> <h2>SEE ALSO</h2>
<p><b>shorewall-logging(5)</b>[7]</p>
<p><b>https://shorewall.org/ipsets.html</b>[14]</p>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[15]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall-policy</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-policy.html</p>
<dl> 
<dt> 2.</dt> 
<dd>shorewall.conf</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
<dl> 
<dt> 3.</dt> 
<dd>shorewall-actions</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-actions.html</p>
<dl> 
<dt> 4.</dt> 
<dd>shorewall-zones</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-zones.html</p>
<dl> 
<dt> 5.</dt> 
<dd>shorewall-nesting</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-nesting.html</p>
<dl> 
<dt> 6.</dt> 
<dd>https://shorewall.org/shorewall_logging.html</dd>
</dl>
<p>https://shorewall.org/shorewall_logging.html</p>
<dl> 
<dt> 7.</dt> 
<dd>shorewall-logging(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-logging.html</p>
<dl> 
<dt> 8.</dt> 
<dd>shorewall-interfaces</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-interfaces.html</p>
<dl> 
<dt> 9.</dt> 
<dd>shorewall-hosts</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.hosts.html</p>
<dl> 
<dt>10.</dt> 
<dd>shorewall-exclusion</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-exclusion.html</p>
<dl> 
<dt>11.</dt> 
<dd>shorewall-hosts</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-hosts.html</p>
<dl> 
<dt>12.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#ICMP</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#ICMP</p>
<dl> 
<dt>13.</dt> 
<dd>https://shorewall.org/PortKnocking.html</dd>
</dl>
<p>https://shorewall.org/PortKnocking.html</p>
<dl> 
<dt>14.</dt> 
<dd>https://shorewall.org/ipsets.html</dd>
</dl>
<p>https://shorewall.org/ipsets.html</p>
<dl> 
<dt>15.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
