---
title: "shorewall-files(5)"
name: "shorewall-files"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall-files/"
description: "files – Shorewall Configuration Files"
---

<p>files – Shorewall Configuration Files</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/*</code></pre><h2>DESCRIPTION</h2>
<p>The following are the Shorewall[6] configuration files:</p>

<p>•<b>/etc/shorewall/shorewall.conf and /etc/shorewall6/shorewall6.conf</b>[1] - used to set global firewall parameters.</p>

<p>•<b>/etc/shorewall[6]/params</b>[2] - use this file to set shell variables that you will expand in other files. It is always processed by /bin/sh or by the shell specified through SHOREWALL_SHELL in /etc/shorewall/shorewall.conf.</p>

<p>•<b>/etc/shorewall[6]/zones</b>[3] - partition the firewall's view of the world into zones.</p>

<p>•<b>/etc/shorewall[6]/policy</b>[4] - establishes firewall high-level policy.</p>

<p>•/etc/shorewall[6]/initdone - An optional Perl script that will be invoked by the Shorewall rules compiler when the compiler has finished it's initialization.</p>

<p>•<b>/etc/shorewall[6]/interfaces</b>[5] - describes the interfaces on the firewall system.</p>

<p>•<b>/etc/shorewall[6]/hosts</b>[6] - allows defining zones in terms of individual hosts and subnetworks.</p>

<p>•<b>/etc/shorewall[6]/masq</b>[7] - directs the firewall where to use many-to-one (dynamic) Network Address Translation (a.k.a. Masquerading) and Source Network Address Translation (SNAT). Superseded by /etc/shorewall[6]/snat in Shorewall 5.0.14 and not supported in Shorewall 5.1.0 and later versions.</p>

<p>•<b>/etc/shorewall[6]/mangle</b>[8] - supersedes /etc/shorewall/tcrules in Shorewall 4.6.0. Contains rules for packet marking, TTL, TPROXY, etc.</p>

<p>•<b>/etc/shorewall[6]/rules</b>[9] - defines rules that are exceptions to the overall policies established in /etc/shorewall/policy.</p>

<p>•<b>/etc/shorewall[6]/nat</b>[10] - defines one-to-one NAT rules.</p>

<p>•<b>/etc/shorewall6/proxyarp</b>[11] - defines use of Proxy ARP.</p>

<p>•<b>/etc/shorewall6/proxyndp</b>[12] - defines use of Proxy NDP.</p>

<p>•/etc/shorewall[6]/routestopped - defines hosts accessible when Shorewall is stopped. Superseded in Shorewall 4.6.8 by /etc/shorewall/stoppedrules. Not supported in Shorewall 5.0.0 and later versions.</p>

<p>•<b>/etc/shorewall[6]/tcrules</b>[13]- The file has a rather unfortunate name because it is used to define marking of packets for later use by both traffic control/shaping and policy routing. This file is superseded by /etc/shorewall/mangle in Shorewall 4.6.0. Not supported in Shorewall 5.0.0 and later releases.</p>

<p>•<b>/etc/shorewall[6]/tos</b>[14] - defines rules for setting the TOS field in packet headers. Superseded in Shorewall 4.5.1 by the TOS target in /etc/shorewall/tcrules (which file has since been superseded by /etc/shorewall/mangle). Not supported in Shorewall 5.0.0 and later versions.</p>

<p>•<b>/etc/shorewall[6]/tunnels</b>[15] - defines tunnels (VPN) with end-points on the firewall system.</p>

<p>•<b>/etc/shorewall[6]/blacklist</b>[16] - Deprecated in favor of /etc/shorewall/blrules. Lists blacklisted IP/subnet/MAC addresses. Not supported in Shorewall 5.0.0 and later releases.</p>

<p>•/etc/shorewall[6]/blrules — Added in Shorewall 4.5.0. Define blacklisting and whitelisting. Supersedes /etc/shorewall/blacklist.</p>

<p>•/etc/shorewall[6]/init - shell commands that you wish to execute at the beginning of a “shorewall start”, &quot;shorewall reload&quot; or “shorewall restart”.</p>

<p>•/etc/shorewall[6]/start - shell commands that you wish to execute near the completion of a “shorewall start”, &quot;shorewall reload&quot; or “shorewall restart”</p>

<p>•/etc/shorewall[6]/started - shell commands that you wish to execute after the completion of a “shorewall start”, &quot;shorewall reload&quot; or “shorewall restart”</p>

<p>•/etc/shorewall[6]/stop- commands that you wish to execute at the beginning of a “shorewall stop”.</p>

<p>•/etc/shorewall[6]/stopped - shell commands that you wish to execute at the completion of a “shorewall stop”.</p>

<p>•<b>/etc/shorewall/ecn</b>[17] - disable Explicit Congestion Notification (ECN - RFC 3168) to remote hosts or networks. Superseded by ECN entries in /etc/shorewall/mangle in Shorewall 5.0.6.</p>

<p>•<b>/etc/shorewall/accounting</b>[18] - define IP traffic accounting rules</p>

<p>•<b>/etc/shorewall[6]/actions</b>[19] and /usr/share/shorewall[6]/action.template allow user-defined actions.</p>

<p>•<b>/etc/shorewall[6]/providers</b>[20] - defines alternate routing tables.</p>

<p>•<b>/etc/shorewall[6]/rtrules</b>[21] - Defines routing rules to be used in conjunction with the routing tables defined in /etc/shorewall/providers.</p>

<p>•<b>/etc/shorewall[6]/tcdevices</b>[22], <b>/etc/shorewall[6]/tcclasses</b>[23], <b>/etc/shorewall[6]/tcfilters</b>[24] - Define complex traffic shaping.</p>

<p>•<b>/etc/shorewall[6]/tcrules</b>[13] - Mark or classify traffic for traffic shaping or multiple providers. Deprecated in Shorewall 4.6.0 in favor of /etc/shorewall/mangle. Not supported in Shorewall 5.0.0 and later releases.</p>

<p>•<b>/etc/shorewall[6]/tcinterfaces</b>[25] and <b>/etc/shorewall[6]/tcpri</b>[26] - Define simple traffic shaping.</p>

<p>•<b>/etc/shorewall[6]/secmarks</b>[27] - Added in Shorewall 4.4.13. Attach an SELinux context to selected packets.</p>

<p>•<b>/etc/shorewall[6]/vardir</b>[28] - Determines the directory where Shorewall maintains its state.</p>

<p>•<b>/etc/shorewall/arprules</b>[29] — Added in Shorewall 4.5.12. Allows specification of arptables rules.</p>

<p>•<b>/etc/shorewall/mangle</b>[8] -- Added in Shorewall 4.6.0. Supersedes/etc/shorewall/tcrules.</p>

<p>•<b>/etc/shorewall[6]/snat</b>[30] - directs the firewall where to use many-to-one (dynamic) Network Address Translation (a.k.a. Masquerading) and Source Network Address Translation (SNAT). Superseded /etc/shorewall[6]/masq in Shorewall 5.0.14</p>

<p>•/usr/share/shorewall[6]/actions.std - Actions defined by Shorewall.</p>

<p>•/usr/share/shorewall[6]/action.* - Details of actions defined by Shorewall.</p>

<p>•/usr/share/shorewall[6]/macro.* - Details of macros defined by Shorewall.</p>

<p>•/usr/share/shorewall[6]/modules — Specifies the kernel modules to be loaded during shorewall start/restart.</p>

<p>•/usr/share/shorewall[6]/helpers — Added in Shorewall 4.4.7. Specifies the kernel modules to be loaded during shorewall start/restart when LOAD_HELPERS_ONLY=Yes in shorewall.conf.</p> <h2>CONFIG_PATH</h2>
<p>The CONFIG_PATH option in <b>shorewall[6].conf(5)</b>[20] determines where the compiler searches for configuration files. The default setting is CONFIG_PATH=/etc/shorewall:/usr/share/shorewall which means that the compiler first looks in /etc/shorewall and if it doesn't find the file, it then looks in /usr/share/shorewall.</p>
<p>You can change this setting to have the compiler look in different places. For example, if you want to put your own versions of standard macros in /etc/shorewall/Macros, then you could set CONFIG_PATH=/etc/shorewall:/etc/shorewall/Macros:/usr/share/shorewall and the compiler will use your versions rather than the standard ones.</p> <h2>COMMENTS</h2>
<p>You may place comments in configuration files by making the first non-whitespace character a pound sign (“#”). You may also place comments at the end of any line, again by delimiting the comment from the rest of the line with a pound sign.</p>
<p><b>Example 1. Comments in a Configuration File</b></p>
 <pre># This is a comment
ACCEPT  net     $FW      tcp     www     #This is an end-of-line comment</pre> 
<p><br/>
<b>Important</b>
</p><p>Except in <b><a href="/docs/linux/man/5-shorewall-conf/">shorewall.conf</a>(5)</b>[1] and <b>params(5)</b>[2], if a comment ends with a backslash (&quot;\&quot;), the next line will also be treated as a comment. See Line Continuation below.</p>
 <h2>BLANK LINES</h2>
<p>Most of the configuration files are organized into space-separated columns. If you don't want to supply a value in a column but want to supply a value in a following column, simply enter '-' to make the column appear empty.</p>
<p>Example:</p>
 <pre>#INTERFACE         BROADCAST            OPTIONS
br0                -                    routeback</pre> <h2>LINE CONTINUATION</h2>
<p>Lines may be continued using the usual backslash (“\”) followed immediately by a new line character (Enter key).</p>
 <pre>ACCEPT  net     $FW      tcp \↵
smtp,www,pop3,imap  #Services running on the firewall</pre> 

<p><br/>
<b>Important</b>
</p><p>What follows does NOT apply to <b><a href="/docs/linux/man/5-shorewall-params/">shorewall-params</a>(5)</b>[31] and <b><a href="/docs/linux/man/5-shorewall-conf/">shorewall.conf</a>(5)</b>[1].</p>
 <p>In certain cases, leading white space is ignored in continuation lines:</p>

<p>1.The continued line ends with a colon (&quot;:&quot;)</p>

<p>2.The continued line ends with a comma (&quot;,&quot;)</p>
<p>Example (/etc/shorewall/rules):</p>
 <pre>#ACTION     SOURCE          DEST            PROTO           DPORT
ACCEPT      net:\
            206.124.146.177,\
            206.124.146.178,\
            206.124.146.180\
                            dmz             tcp             873</pre> <p>The leading white space on the first through third continuation lines is ignored so the SOURCE column effectively contains &quot;net:206.124.146.177,206.124.147.178,206.124.146.180&quot;. Because the third continuation line does not end with a comma or colon, the leading white space in the last line is not ignored.</p>

<p><br/>
<b>Important</b>
</p><p>A trailing backslash is not ignored in a comment. So the continued rule above can be commented out with a single '#' as follows:</p>
 <pre>#ACTION     SOURCE          DEST            PROTO           DPORT
<b>#</b>ACCEPT     net:\
            206.124.146.177,\
            206.124.146.178,\
            206.124.146.180\
                            dmz             tcp             873</pre>  <h2>ALTERNATIVE SPECIFICATION OF COLUMN VALUES</h2>
<p>Some of the configuration files now have a large number of columns. That makes it awkward to specify a value for one of the right-most columns as you must have the correct number of intervening '-' columns.</p>
<p>This problem is addressed by allowing column values to be specified as <i>column-name</i>/<i>value</i> pairs.</p>
<p>There is considerable flexibility in how you specify the pairs:</p>

<p>•At any point, you can enter a left curly bracket ('{') followed by one or more specifications of the following forms:</p><p><i>column-name</i>=<i>value</i></p>
<p><i>column-name</i>=<i>&gt;value</i></p>
<p><i>column-name</i>:<i>value</i></p><p>The pairs must be followed by a right curly bracket (&quot;}&quot;).</p><p>The value may optionally be enclosed in double quotes.</p>
<p>The pairs must be separated by white space, but you can add a comma adjacent to the <i>values</i> for readability as in:</p>
<p><b>{ proto=&gt;udp, port=1024</b>
<br/>
<b> }</b></p> 
<p>•You can also separate the pairs from columns by using a semicolon:</p><p><b>; proto:udp,</b>
<br/>
<b> port:1024</b></p> <p>In Shorewall 5.0.3, the sample configuration files and the man pages were updated to use the same column names in both the column headings and in the alternate specification format. The following table shows the column names for each of the table-oriented configuration files.</p>

<p><br/>
<b>Note</b>
</p><p>Column names are <b>case-insensitive</b>.</p>
 <table border="1" style="border-style: solid;"> <tr> <td><b>File</b></td> <td><b>Column names</b></td> </tr> <tr> <td>accounting</td> <td>action,chain, source, dest, proto, dport, sport, user, mark, ipsec, headers</td> </tr> <tr> <td>conntrack</td> <td>action,source,dest,proto,dport,sport,user,switch</td> </tr> <tr> <td>blacklist</td> <td>networks,proto,port,options</td> </tr> <tr> <td>blrules</td> <td>action,source,dest,proto,dport,sport,origdest,rate,user,mark,connlimit,time,headers,switch,helper</td> </tr> <tr> <td>ecn</td> <td>interface,hosts. Beginning with Shorewall 4.5.4, 'host' is a synonym for 'hosts'.</td> </tr> <tr> <td>hosts</td> <td>zone,hosts,options. Beginning with Shorewall 4.5.4, 'host' is a synonym for 'hosts'.</td> </tr> <tr> <td>interfaces</td> <td>zone,interface,broadcast,options</td> </tr> <tr> <td>maclist</td> <td>disposition,interface,mac,addresses</td> </tr> <tr> <td>mangle</td> <td>action,source,dest,proto,dport,sport,user,test,length,tos,connbytes,helper,headers</td> </tr> <tr> <td>masq</td> <td>interface,source,address,proto,port,ipsec,mark,user,switch</td> </tr> <tr> <td>nat</td> <td>external,interface,internal,allints,local</td> </tr> <tr> <td>netmap</td> <td>type,net1,interface,net2,net3,proto,dport,sport</td> </tr> <tr> <td>notrack</td> <td>source,dest,proto,dport,sport,user</td> </tr> <tr> <td>policy</td> <td>source,dest,policy,loglevel,limit,connlimit</td> </tr> <tr> <td>providers</td> <td>table,number,mark,duplicate,interface,gateway,options,copy</td> </tr> <tr> <td>proxyarp and proxyndp</td> <td>address,interface,external,haveroute,persistent</td> </tr> <tr> <td>rtrules</td> <td>source,dest,provider,priority</td> </tr> <tr> <td>routes</td> <td>provider,dest,gateway,device</td> </tr> <tr> <td>routestopped</td> <td>interface,hosts,options,proto,dport,sport</td> </tr> <tr> <td>rules</td> <td>action,source,dest,proto,dport,sport,origdest,rate,user,mark,connlimit,time,headers,switch,helper</td> </tr> <tr> <td>secmarks</td> <td>secmark,chain,source,dest,proto,dport,sport,user,mark</td> </tr> <tr> <td>tcclasses</td> <td>interface,mark,rate,ceil,prio,options</td> </tr> <tr> <td>tcdevices</td> <td>interface,in_bandwidth,out_bandwidth,options,redirect</td> </tr> <tr> <td>tcfilters</td> <td>class,source,dest,proto,dport,sport,tos,length</td> </tr> <tr> <td>tcinterfaces</td> <td>interface,type,in_bandwidth,out_bandwidth</td> </tr> <tr> <td>tcpri</td> <td>band,proto,port,address,interface,helper</td> </tr> <tr> <td>tcrules</td> <td>mark,source,dest,proto,dport,sport,user,test,length,tos,connbytes,helper,headers. Beginning with Shorewall 4.5.3, 'action' is a synonym for 'mark'.</td> </tr> <tr> <td>tos</td> <td>source,dest,proto,dport,sport,tos,mark</td> </tr> <tr> <td>tunnels</td> <td>type,zone,gateway,gateway_zone. Beginning with Shorewall 4.5.3, 'gateways' is a synonym for 'gateway'. Beginning with Shorewall 4.5.4, 'gateway_zones' is a synonym for 'gateway_zone'.</td> </tr> <tr> <td>zones</td> <td>zone,type,options,in_options,out_options</td> </tr>
</table>

<p>Example (rules file):</p>
 <pre>#ACTION         SOURCE            DEST            PROTO   DPORT
DNAT            net               loc:10.0.0.1    tcp     80    ; mark=&quot;88&quot;</pre> <p>Here's the same line in several equivalent formats:</p>
 <pre>{ action=&gt;DNAT, source=&gt;net, dest=&gt;loc:10.0.0.1, proto=&gt;tcp, dport=&gt;80, mark=&gt;88 }
; action:&quot;DNAT&quot; source:&quot;net&quot;  dest:&quot;loc:10.0.0.1&quot; proto:&quot;tcp&quot; dport:&quot;80&quot; mark:&quot;88&quot;
DNAT { source=net dest=loc:10.0.0.1 proto=tcp dport=80 mark=88 }</pre> <p>Beginning with Shorewall 5.0.11, ip[6]table comments can be attached to individual rules using the <b>comment</b> keyword.</p>
<p>Example from the rules file:</p>
 <pre>        ACCEPT net $FW { proto=tcp, dport=22, comment=&quot;Accept \&quot;SSH\&quot;&quot; }</pre> <p>As shown in that example, when the comment contains whitespace, it must be enclosed in double quotes and any embedded double quotes must be escaped using a backslash (&quot;\&quot;).</p> <h2>TIME COLUMNS</h2>
<p>Several of the files include a TIME column that allows you to specify times when the rule is to be applied. Contents of this column is a list of <i>timeelement</i>s separated by apersands (&amp;).</p>
<p>Each <i>timeelement</i> is one of the following:</p>
<p>timestart=<i>hh</i>:<i>mm</i>[:<i>ss</i>]</p>
<p>Defines the starting time of day.</p>
<p>timestop=<i>hh</i>:<i>mm</i>[:<i>ss</i>]</p>
<p>Defines the ending time of day.</p>
<p>contiguous</p>
<p>Added in Shoreawll 5.0.12. When <b>timestop</b> is smaller than <b>timestart</b> value, match this as a single time period instead of distinct intervals. See the Examples below.</p>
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
<p>Defines the ending date and time.</p>
<p>Examples:</p>
<p>To match on weekends, use:</p> <p>weekdays=Sat,Sun</p> <p>Or, to match (once) on a national holiday block:</p> <p>datestart=2016-12-24&amp;datestop=2016-12-27</p> <p>Since the stop time is actually inclusive, you would need the following stop time to not match the first second of the new day:</p> <p>datestart=2016-12-24T17:00&amp;datestop=2016-12-27T23:59:59</p> <p>During Lunch Hour</p>

<p>The fourth Friday in the month:</p> <p>weekdays=Fri&amp;monthdays=22,23,24,25,26,27,28</p> <p>Matching across days might not do what is expected. For instance,</p> <p>weekdays=Mon&amp;timestart=23:00&amp;timestop=01:00</p>
<p>Will match Monday, for one hour from midnight to 1 a.m., and then again for another hour from 23:00 onwards. If this is unwanted, e.g. if you would like 'match for two hours from Montay 23:00 onwards' you need to also specify the <b>contiguous</b> option in the example above.</p> <h2>SWITCHES</h2>
<p>here are times when you would like to enable or disable one or more rules in the configuration without having to do a <b>shorewall reload</b> or <b>shorewall restart</b>. This may be accomplished using the SWITCH column in <b>shorewall-rules</b>[32] (5) or <b>shorewall6-rules</b>[32] (5). Using this column requires that your kernel and iptables include Condition Match Support and you must be running Shorewall 4.4.24 or later. See the output of <b>shorewall show capabilities</b> and <b>shorewall version</b> to determine if you can use this feature.</p>
<p>The SWITCH column contains the name of a switch. Each switch is initially in the <b>off</b> position. You can turn on the switch named <i>switch1</i> by:</p>
<p><b>echo 1 &gt;</b>
<br/>
<b> /proc/net/nf_condition/switch1</b></p>
<p>You can turn it off again by:</p>
<p><b>echo 0 &gt;</b>
<br/>
<b> /proc/net/nf_condition/switch1</b></p>
<p>If you simply include the switch name in the SWITCH column, then the rule is enabled only when the switch is <b>on</b>. If you precede the switch name with ! (e.g., !switch1), then the rule is enabled only when the switch is <b>off</b>. Switch settings are retained over <b>shorewall reload</b>.</p>
<p>Shorewall requires that switch names:</p>

<p>•begin with a letter and be composed of letters, digits, underscore ('_') or hyphen ('-'); and</p>

<p>•be 30 characters or less in length.</p>
<p>Multiple rules can be controlled by the same switch.</p>
<p>Example:</p>
<p>Forward port 80 to dmz host $BACKUP if switch 'primary_down' is on.</p>
 <pre>#ACTION     SOURCE          DEST        PROTO       DPORT        SPORT     ORIGDEST   RATE      USER      MARK    CONNLIMIT     TIME     HEADERS    SWITCH
DNAT        net             dmz:$BACKUP tcp         80           -         -          -         -         -       -             -        -          <b>primary_down</b>  </pre> <h2>FILES</h2>
<p>/etc/shorewall[6]/*</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>/etc/shorewall/shorewall.conf <br/> and /etc/shorewall6/shorewall6.conf</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
<dl> 
<dt> 2.</dt> 
<dd>/etc/shorewall[6]/params</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-params.html</p>
<dl> 
<dt> 3.</dt> 
<dd>/etc/shorewall[6]/zones</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-zones.html</p>
<dl> 
<dt> 4.</dt> 
<dd>/etc/shorewall[6]/policy</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-policy.html</p>
<dl> 
<dt> 5.</dt> 
<dd>/etc/shorewall[6]/interfaces</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-interfaces.html</p>
<dl> 
<dt> 6.</dt> 
<dd>/etc/shorewall[6]/hosts</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-hosts.html</p>
<dl> 
<dt> 7.</dt> 
<dd>/etc/shorewall[6]/masq</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-masq.html</p>
<dl> 
<dt> 8.</dt> 
<dd>/etc/shorewall[6]/mangle</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-mangle.html</p>
<dl> 
<dt> 9.</dt> 
<dd>/etc/shorewall[6]/rules</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-rules.html</p>
<dl> 
<dt>10.</dt> 
<dd>/etc/shorewall[6]/nat</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-nat.html</p>
<dl> 
<dt>11.</dt> 
<dd>/etc/shorewall6/proxyarp</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-proxyarp.html</p>
<dl> 
<dt>12.</dt> 
<dd>/etc/shorewall6/proxyndp</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-proxyndp.html</p>
<dl> 
<dt>13.</dt> 
<dd>/etc/shorewall[6]/tcrules</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tcrules.html</p>
<dl> 
<dt>14.</dt> 
<dd>/etc/shorewall[6]/tos</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tos.html</p>
<dl> 
<dt>15.</dt> 
<dd>/etc/shorewall[6]/tunnels</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tunnels.html</p>
<dl> 
<dt>16.</dt> 
<dd>/etc/shorewall[6]/blacklist</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-blacklist.html</p>
<dl> 
<dt>17.</dt> 
<dd>/etc/shorewall/ecn</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-ecn.html</p>
<dl> 
<dt>18.</dt> 
<dd>/etc/shorewall/accounting</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-accounting.html</p>
<dl> 
<dt>19.</dt> 
<dd>/etc/shorewall[6]/actions</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-actions.html</p>
<dl> 
<dt>20.</dt> 
<dd>/etc/shorewall[6]/providers</dd>
</dl>
<p>https://shorewall.org/manpages/???</p>
<dl> 
<dt>21.</dt> 
<dd>/etc/shorewall[6]/rtrules</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-rtrules.html</p>
<dl> 
<dt>22.</dt> 
<dd>/etc/shorewall[6]/tcdevices</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tcdevices.html</p>
<dl> 
<dt>23.</dt> 
<dd>/etc/shorewall[6]/tcclasses</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tcclasses.html</p>
<dl> 
<dt>24.</dt> 
<dd>/etc/shorewall[6]/tcfilters</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tcfilters.html</p>
<dl> 
<dt>25.</dt> 
<dd>/etc/shorewall[6]/tcinterfaces</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tcinterfaces.html</p>
<dl> 
<dt>26.</dt> 
<dd>/etc/shorewall[6]/tcpri</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tcpri.html</p>
<dl> 
<dt>27.</dt> 
<dd>/etc/shorewall[6]/secmarks</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-secmarks.html</p>
<dl> 
<dt>28.</dt> 
<dd>/etc/shorewall[6]/vardir</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-vardir.html</p>
<dl> 
<dt>29.</dt> 
<dd>/etc/shorewall/arprules</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-arprules.html</p>
<dl> 
<dt>30.</dt> 
<dd>/etc/shorewall[6]/snat</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-snat.html</p>
<dl> 
<dt>31.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-params/">shorewall-params</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-params.html</p>
<dl> 
<dt>32.</dt> 
<dd>shorewall-rules</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-rules.html</p>
