---
title: "shorewall6-policy(5)"
name: "shorewall6-policy"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-policy/"
description: "policy – Shorewall policy file"
---

<p>policy – Shorewall policy file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/policy</code></pre><h2>DESCRIPTION</h2>
<p>This file defines the high-level policy for connections between zones defined in <b>shorewall-zones</b>[1](5).</p>

<p><br/>
<b>Important</b>
</p><p>The order of entries in this file is important</p>
<p>This file determines what to do with a new connection request if we don't get a match from the <b>shorewall-blrules</b>[2](5) or <b>shorewall-rules</b>[3](5) files. For each source/destination pair, the file is processed in order until a match is found (&quot;all&quot; will match any source or destination).</p>
 
<p><br/>
<b>Important</b>
</p><p>Intra-zone policies are pre-defined</p>
<p>For $FW and for all of the zones defined in <b>shorewall-zones</b>[1](5), the POLICY for connections from the zone to itself is ACCEPT (with no logging or TCP connection rate limiting) but may be overridden by an entry in this file. The overriding entry must be explicit (specifying the zone name in both SOURCE and DEST) or it must use &quot;all+&quot; (Shorewall 4.5.17 or later).</p>
<p>Similarly, if you have IMPLICIT_CONTINUE=Yes in <b>shorewall.conf</b>[4](5), then the implicit policy to/from any sub-zone is CONTINUE. These implicit CONTINUE policies may also be overridden by an explicit entry in this file.</p>
 <p>The columns in the file are as follows (where the column name is followed by a different name in parentheses, the different name is used in the alternate specification syntax).</p>
<p><b>SOURCE</b> - <i>zone</i>[,...[+]]|<b>$FW</b>|<b>all[+][!</b><b></b><i>ezone</i><b>[,...]]</b></p>
<p>Source zone. Must be the name of a zone defined in <b>shorewall-zones</b>[1](5), $FW, &quot;all&quot; or &quot;all+&quot;.</p><p>Support for <b>all+</b> was added in Shorewall 4.5.17. <b>all</b> does not override the implicit intra-zone ACCEPT policy while <b>all+</b> does.</p>
<p>Beginning with Shorewall 5.0.12, multiple zones may be listed separated by commas. As above, if '+' is specified after two or more zone names, then the policy overrides the implicit intra-zone ACCEPT policy if the same <i>zone</i> appears in both the SOURCE and DEST columns.</p>
<p>Beginning with Shorewall 5.2.3, a comma-separated list of excluded zones preceded by &quot;!&quot; may follow <b>all</b> or <b>all+.</b></p> <p><b>DEST</b> - <i>zone</i>[,...[+]]|<b>$FW</b>|all[+][!<i>ezone</i>[,...]]</p>
<p>Destination zone. Must be the name of a zone defined in <b>shorewall-zones</b>[1](5), $FW, &quot;all&quot; or &quot;all+&quot;. If the DEST is a bport zone, then the SOURCE must be &quot;all&quot;, &quot;all+&quot;, another bport zone associated with the same bridge, or it must be an ipv4 zone that is associated with only the same bridge.</p><p>Support for &quot;all+&quot; was added in Shorewall 4.5.17. &quot;all&quot; does not override the implicit intra-zone ACCEPT policy while &quot;all+&quot; does.</p>
<p>Beginning with Shorewall 5.0.12, multiple zones may be listed separated by commas. As above, if '+' is specified after two or more zone names, then the policy overrides the implicit intra-zone ACCEPT policy if the same <i>zone</i> appears in both the SOURCE and DEST columns.</p>
<p>Beginning with Shorewall 5.2.3, a comma-separated list of excluded zones preceded by &quot;!&quot; may follow <b>all</b> or <b>all+</b>.</p> <p><b>POLICY</b> - {<b>ACCEPT</b>|<b>DROP</b>|<b>REJECT</b>|<b>BLACKLIST</b>|<b>CONTINUE</b>|<b>QUEUE</b>|<b>NFQUEUE</b>[([<i>queuenumber</i>1[:<i>queuenumber2</i>[c]][,bypass]]|bypass)]|<b>NONE</b>}[<b>:</b>{[+]<i>policy-action</i>[:level][,...]|<b>None</b>}]</p>
<p>Policy if no match from the rules file is found.</p><p>If the policy is neither CONTINUE nor NONE then the policy may be followed by &quot;:&quot; and one of the following:</p>

<p>1.The word &quot;None&quot; or &quot;none&quot;. This causes any default action defined in <b>shorewall.conf</b>[4](5) to be omitted for this policy.</p>

<p>2.The name of an action with optional parameters enclosed in parentheses. The action will be invoked before the policy is enforced.</p>
<p>Actions can have parameters specified.</p>
<p>Beginning with Shorewall 4.5.10, the action name can be followed optionally by a colon and a log level. The level will be applied to each rule in the action or body that does not already have a log level.</p>
<p>Beginning with Shorewall 5.1.2, multiple <i>action</i>[:<i>level</i>] specification may be listeded, separated by commas. The actions are invoked in the order listed. Also beginning with Shorewall 5.1.2, the policy-action list can be prefixed with a plus sign (&quot;+&quot;) indicating that the listed actions are in addition to those listed in the related _DEFAULT setting in <b>shorewall.conf</b>[4](5).</p>
<p>Possible policies are:</p>
<p><b>ACCEPT</b></p>
<p>Accept the connection.</p>
<p><b>DROP</b></p>
<p>Ignore the connection request.</p>
<p><b>REJECT</b></p>
<p>For TCP, send RST. For all other, send an &quot;unreachable&quot; ICMP.</p>
<p><b>BLACKLIST</b></p>
<p>Added in Shorewall 5.1.1 and requires that the DYNAMIC_BLACKLIST setting in <b>shorewall.conf</b>[4](5) specifies ipset-based dynamic blacklisting. The SOURCE IP address is added to the blacklist ipset and the connection request is ignored.</p>
<p><b>QUEUE</b></p>
<p>Queue the request for a user-space application such as Snort-inline.</p>
<p><b>NFQUEUE</b></p>
<p>Queue the request for a user-space application using the nfnetlink_queue mechanism. If a <i>queuenumber1</i> is not given, queue zero (0) is assumed. Beginning with Shorewall 4.6.10, a second queue number (queuenumber2) may be given. This specifies a range of queues to use. Packets are then balanced across the given queues. This is useful for multicore systems: start multiple instances of the userspace program on queues x, x+1, .. x+n and use &quot;x:x+n&quot;. Packets belonging to the same connection are put into the same nfqueue. Beginning with Shorewall 5.1.0, queuenumber2 may be followed by the letter 'c' to indicate that the CPU ID will be used as an index to map packets to the queues. The idea is that you can improve performance if there's a queue per CPU. Requires the NFQUEUE CPU Fanout capability in your kernel and iptables.</p><p>Beginning with Shorewall 4.6.10, the keyword <b>bypass</b> can be given. By default, if no userspace program is listening on an NFQUEUE, then all packets that are to be queued are dropped. When this option is used, the NFQUEUE rule behaves like ACCEPT instead.</p> <p><b>CONTINUE</b></p>
<p>Pass the connection request past any other rules that it might also match (where the source or destination zone in those rules is a superset of the SOURCE or DEST in this policy). See <b>shorewall-nesting</b>[5](5) for additional information.</p>
<p><b>NONE</b></p>
<p>Assume that there will never be any packets from this SOURCE to this DEST. Shorewall will not create any infrastructure to handle such packets and you may not have any rules with this SOURCE and DEST in the /etc/shorewall/rules file. If such a packet <b>is</b> received, the result is undefined. NONE may not be used if the SOURCE or DEST columns contain the firewall zone ($FW) or &quot;all&quot;.</p> <p><b>LOGLEVEL</b> (loglevel) - [<i>log-level</i>|<b>ULOG|NFLOG</b>]</p>
<p>Optional - if supplied, each connection handled under the default POLICY is logged at that level. If not supplied, no log message is generated. See syslog.conf(5) for a description of log levels.</p><p>You may also specify ULOG or NFLOG (must be in upper case). This will log to the ULOG or NFLOG target and will send to a separate log through use of ulogd (<b>http://www.netfilter.org/projects/ulogd/index.html</b>).</p>
<p>For a description of logging, see <b>shorewall-logging(5)</b>[6].</p>
<p>If you don't want to log but need to specify the following column, place &quot;-&quot; here.</p> <p><b>RATE</b> (rate) - [-|<i>limit</i>]</p>
<p>where limit is one of:</p><p>[<b>-</b>|[{<b>s</b>|<b>d</b>}[/<i>vlsm</i>]:[[<i>name</i>][(ht-buckets,ht-max)]:]]]<i>rate</i><b>/</b>{<b>sec</b>|<b>min</b>|<b>hour</b>|<b>day</b>}[:<i>burst</i>]</p>
<p>[<i>name</i>1:]<i>rate1</i><b>/</b>{<b>sec</b>|<b>min</b>|<b>hour</b>|<b>day</b>}[:<i>burst1</i>],[<i>name</i>2:]<i>rate2</i><b>/</b>{<b>sec</b>|<b>min</b>|<b>hour</b>|<b>day</b>}[:<i>burst2</i>]</p><p>If passed, specifies the maximum TCP connection <i>rate</i> and the size of an acceptable <i>burst</i>. If not specified, TCP connections are not limited. If the <i>burst</i> parameter is omitted, a value of 5 is assumed.</p><p>When <b>s:</b> or <b>d:</b> is specified, the rate applies per source IP address or per destination IP address respectively. The <i>name</i> may be chosen by the user and specifies a hash table to be used to count matching connections. If not give, the name <b>shorewall</b> is assumed. Where more than one POLICY or rule specifies the same name, the connections counts for the policies are aggregated and the individual rates apply to the aggregated count. Beginning with Shorewall 5.2.1, the <b>s</b> or <b>d</b> may be followed by a slash (&quot;/&quot;) and an integer <i>vlsm</i>. When a <i>vlsm</i> is specified, all source or destination addresses encountered will be grouped according to the given prefix length and the so-created subnet will be subject to the rate limit.</p>
<p>Beginning with Shorewall 4.6.5, two<i> limit</i>s may be specified, separated by a comma. In this case, the first limit (<i>name1</i>, <i>rate1</i>, burst1) specifies the per-source IP limit and the second limit specifies the per-destination IP limit.</p>
<p>Example: <b>client:10/sec:20,:60/sec:100</b></p>
<p>Beginning with Shorewall 5.2.1, the table name, if any, may be followed by two integers separated by commas and enclosed in parentheses. The first integer (<i>ht-buckets</i>) specifies the number of buckets in the generated hash table. The second integer (<i>ht-max</i>) specifies the maximum number of entries in the hash table.</p>
<p>Example: <b>s:client(1024,65536):10/sec</b></p> <p><b>CONNLIMIT</b> - <i>limit</i>[:<i>mask</i>]</p>
<p>May be used to limit the number of simultaneous connections from each individual host to <i>limit</i> connections. While the limit is only checked on connections to which this policy could apply, the number of current connections is calculated over all current connections from the SOURCE host. By default, the limit is applied to each host individually but can be made to apply to networks of hosts by specifying a <i>mask</i>. The <i>mask</i> specifies the width of a VLSM mask to be applied to the source address; the number of current connections is then taken over all hosts in the subnet <i>source-address</i>/<i>mask</i>.</p> <h2>EXAMPLE</h2>
<p>1.All connections from the local network to the internet are allowed</p>

<p>2.All connections from the internet are ignored but logged at syslog level KERNEL.INFO.</p>

<p>3.All other connection requests are rejected and logged at level KERNEL.INFO.</p>
 <pre>        #SOURCE         DEST            POLICY          LOG           BURST:LIMIT
        #                                               LEVEL
        loc             net             ACCEPT
        net             all             DROP            info
        #
        # THE FOLLOWING POLICY MUST BE LAST
        #
        all             all             REJECT          info</pre> <h2>FILES</h2>
<p>/etc/shorewall/policy</p>
<p>/etc/shorewall6/policy</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[7]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall-zones</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-zones.html</p>
<dl> 
<dt> 2.</dt> 
<dd>shorewall-blrules</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-blrules.html</p>
<dl> 
<dt> 3.</dt> 
<dd>shorewall-rules</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-rules.html</p>
<dl> 
<dt> 4.</dt> 
<dd>shorewall.conf</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
<dl> 
<dt> 5.</dt> 
<dd>shorewall-nesting</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-nesting.html</p>
<dl> 
<dt> 6.</dt> 
<dd>shorewall-logging(5)</dd>
</dl>
<p>https://shorewall.org/shorewall_logging.html</p>
<dl> 
<dt> 7.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
