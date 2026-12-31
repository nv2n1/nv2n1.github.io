---
title: "shorewall6-conntrack(5)"
name: "shorewall6-conntrack"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-conntrack/"
description: "conntrack – shorewall conntrack file"
---

<p>conntrack – shorewall conntrack file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/conntrack</code></pre><h2>DESCRIPTION</h2>
<p>The original intent of the <b>notrack</b> file was to exempt certain traffic from Netfilter connection tracking. Traffic matching entries in the file were not to be tracked.</p>
<p>The role of the file was expanded in Shorewall 4.4.27 to include all rules that can be added in the Netfilter <b>raw</b> table. In 4.5.7, the file's name was changed to <b>conntrack</b>.</p>
<p>The file supports three different column layouts: FORMAT 1, FORMAT 2, and FORMAT 3 with FORMAT 1 being the default. The three differ as follows:</p>

<p>•in FORMAT 2 and 3, there is an additional leading ACTION column.</p>

<p>•in FORMAT 3, the SOURCE column accepts no zone name; rather the ACTION column allows a SUFFIX that determines the chain(s) that the generated rule will be added to.</p>
<p>When an entry in the following form is encountered, the format of the following entries are assumed to be of the specified <i>format</i>.</p>
<p><b>?FORMAT</b>
<br/> <i>format</i></p>
<p>where <i>format</i> is either <b>1</b>,<b>2</b> or <b>3</b>.</p>
<p>Format 3 was introduced in Shorewall 4.5.10.</p>
<p>Comments may be attached to Netfilter rules generated from entries in this file through the use of ?COMMENT lines. These lines begin with ?COMMENT; the remainder of the line is treated as a comment which is attached to subsequent rules until another ?COMMENT line is found or until the end of the file is reached. To stop adding comments to rules, use a line containing only ?COMMENT.</p>
<p>The columns in the file are as follows (where the column name is followed by a different name in parentheses, the different name is used in the alternate specification syntax).</p>
<p><b>ACTION</b> - {<b>NOTRACK</b>|<b>CT</b>:<b>helper</b>:<i>name</i>[(<i>arg</i>=<i>val</i>[,...])|<b>CT:ctevents:</b><b></b><i>event</i><b>[,...]|CT:expevents:new</b><b>|CT:notrack</b>|DROP|LOG|ULOG(<i>ulog-parameters</i>):NFLOG(<i>nflog-parameters</i>)|IP[6]TABLES(<i>target</i>)}[<i>log-level</i>[:<i>log-tag</i>]][:<i>chain-designator</i>]</p>
<p>This column is only present when FORMAT &gt;= 2. Values other than NOTRACK or DROP require CT Targetsupport in your iptables and kernel.</p>
<p>•<b>NOTRACK</b> or <b>CT:notrack</b></p><p>Disables connection tracking for this packet. If a <i>log-level</i> is specified, the packet will also be logged at that level.</p> 
<p>•<b>CT:helper</b>:<i>name</i></p><p>Attach the helper identified by the <i>name</i> to this connection. This is more flexible than loading the conntrack helper with preset ports. If a <i>log-level</i> is specified, the packet will also be logged at that level. Beginning with Shorewall 4.6.10, the helper name is optional</p>
<p>At this writing, the available helpers are:</p>
<p>amanda</p>
<p>Requires that the amanda netfilter helper is present.</p>
<p>ftp</p>
<p>Requires that the FTP netfilter helper is present.</p>
<p>irc</p>
<p>Requires that the IRC netfilter helper is present.</p>
<p>netbios-ns</p>
<p>Requires that the netbios_ns (sic) helper is present.</p>
<p>RAS and Q.931</p>
<p>These require that the H323 netfilter helper is present.</p>
<p>pptp</p>
<p>Requires that the pptp netfilter helper is present.</p>
<p>sane</p>
<p>Requires that the SANE netfilter helper is present.</p>
<p>sip</p>
<p>Requires that the SIP netfilter helper is present.</p>
<p>snmp</p>
<p>Requires that the SNMP netfilter helper is present.</p>
<p>tftp</p>
<p>Requires that the TFTP netfilter helper is present.</p>
<p>May be followed by an option list of <i>arg</i>=<i>val</i> pairs in parentheses:</p>

<p>•<b>ctevents</b>=<i>event</i>[,...]</p><p>Only generate the specified conntrack events for this connection. Possible event types are: <b>new</b>, <b>related</b>, <b>destroy</b>, <b>reply</b>, <b>assured</b>, <b>protoinfo</b>, <b>helper</b>, <b>mark</b> (this is connection mark, not packet mark), <b>natseqinfo</b>, and <b>secmark</b>. If more than one <i>event</i> is listed, the <i>event</i> list must be enclosed in parentheses (e.g., ctevents=(new,related)).</p> 
<p>•<b>expevents</b><b>=new</b></p><p>Only generate a <b>new</b> expectation events for this connection.</p> 
<p>•ctevents:<i>event</i>[,...]</p><p>Added in Shorewall 4.6.10. Only generate the specified conntrack events for this connection. Possible event types are: <b>new</b>, <b>related</b>, <b>destroy</b>, <b>reply</b>, <b>assured</b>, <b>protoinfo</b>, <b>helper</b>, <b>mark</b> (this is connection mark, not packet mark), <b>natseqinfo</b>, and <b>secmark</b>.</p> 
<p>•expevents=new</p><p>Added in Shorewall 4.6.10. Only generate <b>new</b> expectation events for this connection.</p> 
<p>•<b>DROP</b></p><p>Added in Shorewall 4.5.10. Silently discard the packet. If a <i>log-level</i> is specified, the packet will also be logged at that level.</p> 
<p>•<b>IP6TABLES</b>(<i>target</i>)</p><p>IPv6 only.</p>
<p>Added in Shorewall 4.6.0. Allows you to specify any iptables <i>target</i> with target options (e.g., &quot;IP6TABLES(AUDIT --type drop)&quot;). If the target is not one recognized by Shorewall, the following error message will be issued:</p>
<p>ERROR: Unknown target
<br/> (<i>target</i>)</p><p>This error message may be eliminated by adding <i>target</i> as a builtin action in <b>shorewall-actions</b>[1](5).</p>

<p>•<b>IPTABLES</b>(<i>target</i>)</p><p>IPv4 only.</p>
<p>Added in Shorewall 4.6.0. Allows you to specify any iptables <i>target</i> with target options (e.g., &quot;IPTABLES(AUDIT --type drop)&quot;). If the target is not one recognized by Shorewall, the following error message will be issued:</p>
<p>ERROR: Unknown target
<br/> (<i>target</i>)</p><p>This error message may be eliminated by adding <i>target</i> as a builtin action in <b>shorewall-actions</b>[1](5).</p>

<p>•<b>LOG</b></p><p>Added in Shoreawll 4.6.0. Logs the packet using the specified <i>log-level</i> and<i> log-tag </i>(if any). If no log-level is specified, then 'info' is assumed.</p> 
<p>•<b>NFLOG</b></p><p>Added in Shoreawll 4.6.0. Queues the packet to a backend logging daemon using the NFLOG netfilter target with the specified <i>nflog-parameters</i>.</p> 
<p>•<b>ULOG</b></p><p>IPv4 only. Added in Shoreawll 4.6.0. Queues the packet to a backend logging daemon using the ULOG netfilter target with the specified <i>ulog-parameters</i>.</p> <p>When FORMAT = 1, this column is not present and the rule is processed as if NOTRACK had been entered in this column.</p>
<p>Beginning with Shorewall 4.5.10, when FORMAT = 3, this column can end with a colon followed by a <i>chain-designator</i>. The <i>chain-designator</i> can be one of the following:</p>
<p>P</p>
<p>The rule is added to the raw table PREROUTING chain. This is the default if no <i>chain-designator</i> is present.</p>
<p>O</p>
<p>The rule is added to the raw table OUTPUT chain.</p>
<p>PO or OP</p>
<p>The rule is added to the raw table PREROUTING and OUTPUT chains.</p> <p>SOURCE (formats 1 and 2) – {<i>zone</i>[:<i>interface</i>][:<i>address-list</i>]}</p>
<p>where <i>zone</i> is the name of a zone, <i>interface</i> is an interface to that zone, and <i>address-list</i> is a comma-separated list of addresses (may contain exclusion - see <b>shorewall-exclusion</b>[2] (5)).</p><p>Beginning with Shorewall 4.5.7, <b>all</b> can be used as the <i>zone</i> name to mean all zones.</p>
<p>Beginning with Shorewall 4.5.10, <b>all-</b> can be used as the <i>zone</i> name to mean all off-firewall zones.</p> <p>SOURCE (format 3 prior to Shorewall 5.1.0) – {-|<i>interface</i>[:<i>address-list</i>]|<i>address-list</i>}</p>
<p>Where <i>interface</i> is an interface to that zone, and <i>address-list</i> is a comma-separated list of addresses (may contain exclusion - see <b>shorewall-exclusion</b>[2] (5)).</p>
<p><b>SOURCE (format 3 on Shorewall 5.1.0 and later) - {-|[</b><b></b><i>source-spec</i><b>[,...]]}</b></p>
<p>where <i>source-spec</i> is one of the following:</p><p><i>interface</i></p>
<p>Where interface is the logical name of an interface defined in <b>shorewall-interface</b>[3](5).</p>
<p><i>address</i>[,...][<i>exclusion</i>]</p>
<p>where <i>address</i> may be:</p>
<p>•A host or network IP address.</p>

<p>•A MAC address in Shorewall format (preceded by a tilde (&quot;~&quot;) and using dash (&quot;-&quot;) as a separator.</p>

<p>•The name of an ipset preceded by a plus sign (&quot;+&quot;). See <b>shorewall-ipsets</b>[4](5).</p>
<p><i>exclusion</i> is described in <b>shorewall-exclusion</b>[2](5).</p> <p><i>interface</i>:<i>address</i>[,...][<i>exclusion</i>]</p>
<p>This form combines the preceding two and requires that both the incoming interface and source address match.</p>
<p><i>exclusion</i></p>
<p>See <b>shorewall-exclusion</b>[2] (5)</p>
<p>Beginning with Shorewall 5.1.0, multiple <i>source-spec</i>s separated by commas may be specified provided that the following alternative forms are used: (<i>address</i>[,...][<i>exclusion</i>])</p>
<p><i>interface</i>:(<i>address</i>[,...][<i>exclusion</i>])</p>
<p>(<i>exclusion</i>)</p> <p>DEST (Prior to Shorewall 5.1.0) – {-|<i>interface</i>[:<i>address-list</i>]|<i>address-list</i>}</p>
<p>where <i>address-list</i> is a comma-separated list of addresses (may contain exclusion - see <b>shorewall-exclusion</b>[2] (5)).</p>
<p><b>DEST (Shorewall 5.1.0 and later) - {-|</b><b></b><i>dest-spec</i><b>[,...]}</b></p>
<p>where <i>dest-spec</i> is one of the following:</p><p><i>interface</i></p>
<p>Where interface is the logical name of an interface defined in <b>shorewall-interface</b>[3](5).</p>
<p><i>address</i>[,...][<i>exclusion</i>]</p>
<p>where <i>address</i> may be:</p>
<p>•A host or network IP address.</p>

<p>•A MAC address in Shorewall format (preceded by a tilde (&quot;~&quot;) and using dash (&quot;-&quot;) as a separator.</p>

<p>•The name of an ipset preceded by a plus sign (&quot;+&quot;). See <b>shorewall-ipsets</b>[4](5).</p>
<p><i>exclusion</i> is described in <b>shorewall-exclusion</b>[2](5).</p> <p><i>interface</i>:<i>address</i>[,...][<i>exclusion</i>]</p>
<p>This form combines the preceding two and requires that both the outgoing interface and destination address match.</p>
<p><i>exclusion</i></p>
<p>See <b>shorewall-exclusion</b>[2] (5)</p>
<p>Beginning with Shorewall 5.1.0, multiple source-specs separated by commas may be specified provided that the following alternative forms are used: (<i>address</i>[,...][<i>exclusion</i>])</p>
<p><i>interface</i>:(<i>address</i>[,...][<i>exclusion</i>])</p>
<p>(<i>exclusion</i>)</p> <p>PROTO – <i>protocol-name-or-number</i>[,...]</p>
<p>A protocol name from /etc/protocols or a protocol number. tcp and 6 may be optionally followed by <b>:syn </b>to match only the SYN packet (first packet in the three-way handshake).</p><p>Beginning with Shorewall 4.5.12, this column can accept a comma-separated list of protocols and either <b>proto</b> or <b>protos</b> is accepted in the alternate input format.</p>
<p>Beginning with Shorewall 5.1.11, when <b>tcp</b> or <b>6</b> is specified and the ACTION is <b>CT</b>, the compiler will default to <b>:syn</b>. If you wish the rule to match packets with any valid combination of TCP flags, you may specify <b>tcp:all</b> or <b>6:all</b>.</p> <p>DPORT - port-number/service-name-list</p>
<p>A comma-separated list of port numbers and/or service names from /etc/services. May also include port ranges of the form <i>low-port</i>:<i>high-port</i> if your kernel and iptables include port range support.</p><p>This column was formerly labelled DEST PORT(S).</p> <p>SPORT - port-number/service-name-list</p>
<p>A comma-separated list of port numbers and/or service names from /etc/services. May also include port ranges of the form <i>low-port</i>:<i>high-port</i> if your kernel and iptables include port range support.</p><p>Beginning with Shorewall 4.5.15, you may place '=' in this column, provided that the DPORT column is non-empty. This causes the rule to match when either the source port or the destination port in a packet matches one of the ports specified in DPORT. Use of '=' requires multi-port match in your iptables and kernel.</p>
<p>This column was formerly labelled SOURCE PORT(S).</p> <p>USER – [<i>user</i>][:<i>group</i>]</p>
<p>This column was formerly named USER/GROUP and may only be specified if the SOURCE <i>zone</i> is $FW. Specifies the effective user id and or group id of the process sending the traffic.</p>
<p><b>SWITCH - [!]</b><b></b><i>switch-name</i><b>[={0|1}]</b></p>
<p>Added in Shorewall 4.5.10 and allows enabling and disabling the rule without requiring <b>shorewall restart</b>.</p><p>The rule is enabled if the value stored in /proc/net/nf_condition/<i>switch-name</i> is 1. The rule is disabled if that file contains 0 (the default). If '!' is supplied, the test is inverted such that the rule is enabled if the file contains 0.</p>
<p>Within the <i>switch-name</i>, '@0' and '@{0}' are replaced by the name of the chain to which the rule is a added. The <i>switch-name</i> (after '...' expansion) must begin with a letter and be composed of letters, decimal digits, underscores or hyphens. Switch names must be 30 characters or less in length.</p>
<p>Switches are normally <b>off</b>. To turn a switch <b>on</b>:</p>
<p><b>echo 1 &gt;</b>
<br/>
<b> /proc/net/nf_condition/</b><b></b><i>switch-name</i></p><p>To turn it <b>off</b> again:</p><p><b>echo 0 &gt;</b>
<br/>
<b> /proc/net/nf_condition/</b><b></b><i>switch-name</i></p><p>Switch settings are retained over <b>shorewall restart</b>.</p><p>When the <i>switch-name</i> is followed by <b>=0</b> or <b>=1</b>, then the switch is initialized to off or on respectively by the <b>start</b> command. Other commands do not affect the switch setting.</p> <h2>EXAMPLE</h2>
<p>IPv4 Example 1:</p>
 <pre>#ACTION                       SOURCE            DEST               PROTO            DPORT             SPORT               USER
CT:helper:ftp(expevents=new)  fw                -                  tcp              21              </pre> <p>IPv4 Example 2 (Shorewall 4.5.10 or later):</p>
<p>Drop traffic to/from all zones to IP address 1.2.3.4</p>
 <pre>?FORMAT 2
#ACTION                       SOURCE             DEST               PROTO           DPORT             SPORT               USER
DROP                          all-:1.2.3.4       -
DROP                          all                1.2.3.4</pre> <p>or</p>
 <pre>?FORMAT 3
#ACTION                       SOURCE             DEST               PROTO           DPORT             SPORT               USER
DROP:P                        1.2.3.4            -
DROP:PO                       -                  1.2.3.4</pre> <p>IPv6 Example 1:</p>
<p>Use the FTP helper for TCP port 21 connections from the firewall itself.</p>
 <pre>FORMAT 2
#ACTION                       SOURCE            DEST               PROTO            DPORT             SPORT               USER
CT:helper:ftp(expevents=new)  fw                -                  tcp              21              </pre> <p>IPv6 Example 2 (Shorewall 4.5.10 or later):</p>
<p>Drop traffic to/from all zones to IP address 2001:1.2.3::4</p>
 <pre>FORMAT 2
#ACTION                       SOURCE             DEST               PROTO            DPORT             SPORT               USER
DROP                          all-:2001:1.2.3::4 -
DROP                          all                2001:1.2.3::4</pre> <p>or</p>
 <pre>FORMAT 3
#ACTION                       SOURCE             DEST               PROTO            DPORT             SPORT               USER
DROP:P                        2001:1.2.3::4      -
DROP:PO                       -                  2001:1.2.3::4</pre> <h2>FILES</h2>
<p>/etc/shorewall/conntrack</p>
<p>/etc/shorewall6/conntrack</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[5]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall-actions</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-actions.html</p>
<dl> 
<dt> 2.</dt> 
<dd>shorewall-exclusion</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-exclusion.html</p>
<dl> 
<dt> 3.</dt> 
<dd>shorewall-interface</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-interfaces.html</p>
<dl> 
<dt> 4.</dt> 
<dd>shorewall-ipsets</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-ipsets.html</p>
<dl> 
<dt> 5.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
