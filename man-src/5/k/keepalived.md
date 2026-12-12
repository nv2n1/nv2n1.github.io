---
title: "keepalived(5)"
name: "keepalived"
section: "5"
letter: "k"
url: "/docs/linux/man/5-keepalived/"
description: "/etc/keepalived/keepalived.conf – configuration file for keepalived"
---

<p>/etc/keepalived/keepalived.conf &#8211; configuration file for keepalived</p>
<h2>Description</h2>
<p><code>keepalived.conf</code> is the configuration file which describes all the keepalived keywords. keywords are placed in hierachies of blocks (and subblocks), each layer being delimited by &#8216;{&#8216; and &#8216;}&#8217; pairs. </p>
<p> Comments start with &#8216;#&#8217; or &#8216;!&#8217; to the end of the line and can start anywhere in a line.</p>
<h2>Top Hierachy</h2>
<p><code>GLOBAL CONFIGURATION</code> </p>
<p> <code>VRRPD CONFIGURATION</code> </p>
<p> <code>LVS CONFIGURATION</code></p>
<h2>Global Configuration</h2>
<p>contains subblocks of <code>Global definitions</code> and <code>Static routes</code></p>
<h2>Global definitions</h2>
<p>&nbsp;global_defs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;Block id<br/>
&nbsp;{&nbsp;<br/>
&nbsp;notification_email&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;To:<br/>
&nbsp;&nbsp;{<br/>
&nbsp;&nbsp;admin [at] example1.com&nbsp;<br/>
&nbsp;&nbsp;&#8230;<br/>
&nbsp;&nbsp;}<br/>
&nbsp;#&nbsp;From: from address that will be in header<br/>
&nbsp;notification_email_from admin [at] example.com&nbsp;<br/>
&nbsp;smtp_server 127.0.0.1&nbsp;&nbsp;&nbsp;#&nbsp;IP<br/>
&nbsp;smtp_connect_timeout 30&nbsp;#&nbsp;integer, seconds<br/>
&nbsp;router_id my_hostname&nbsp;&nbsp;&nbsp;#&nbsp;string identifying the machine,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;(doesn&#8217;t have to be hostname).<br/>
&nbsp;}</p>
<h2>Static routes/addresses</h2>
<p>keepalived can configure static addresses and routes with <i>ip</i> (ie if addresses are not already on the machine). These addresses are <code>NOT</code> moved by vrrpd, they stay on the machine. If you already have IPs and routes on your machines and your machines can ping each other, you don&#8217;t need this section. </p>
<p> The whole string is fed to <i>ip addr add.</i> You can truncate the string anywhere you like and let <i>ip addr add </i> use defaults for the rest of the string. If you just feed the string &quot;192.168.1.1&quot;, the IP will be 192.168.1.1/32, which you probably don&#8217;t want. This is different to <i>ifconfig</i> which will configure the IP with the standard class, here 192.168.1.1/24. The minimum string then would be the IP/netmask, eg 192.168.1.1/24 </p>
<p>&nbsp;static_ipaddress<br/>
&nbsp;{<br/>
&nbsp;192.168.1.1/24 brd&nbsp;+&nbsp;dev eth0 scope global<br/>
&nbsp;&#8230;<br/>
&nbsp;} </p>
<p> The whole string is fed to <i>ip route add. </i> You can truncate the string allowing <i>ip route add </i> to use defaults. </p>
<p>&nbsp;static_routes<br/>
&nbsp;{<br/>
&nbsp;src&nbsp;$SRC_IP to&nbsp;$DST_IP dev&nbsp;$SRC_DEVICE&nbsp;<br/>
&nbsp;&#8230;<br/>
&nbsp;src&nbsp;$SRC_IP to&nbsp;$DST_IP via&nbsp;$GW dev&nbsp;$SRC_DEVICE<br/>
&nbsp;}</p>
<h2>Vrrpd Configuration</h2>
<p>contains subblocks of <code>VRRP synchronization group(s)</code> and <code>VRRP instance(s)</code></p>
<h2>VRRP synchronization group(s)</h2>
<p>&nbsp;#string, name of group of IPs that failover together<br/>
&nbsp;vrrp_sync_group VG_1&nbsp;{&nbsp;<br/>
&nbsp;group&nbsp;{<br/>
inside_network&nbsp;&nbsp;&nbsp;#&nbsp;name of vrrp_instance&nbsp;(below)&nbsp;<br/>
outside_network&nbsp;&nbsp;#&nbsp;One for each moveable IP.&nbsp;<br/>
&#8230;&nbsp;<br/>
&nbsp;}<br/>
&nbsp;<br/>
&nbsp;#&nbsp;notify scripts and alerts are optional<br/>
&nbsp;#<br/>
&nbsp;#&nbsp;filenames of scripts to run on transitions<br/>
&nbsp;#&nbsp;can be unquoted&nbsp;(if just filename)&nbsp;<br/>
&nbsp;#&nbsp;or quoted&nbsp;(if has parameters)<br/>
&nbsp;#&nbsp;to MASTER transition<br/>
&nbsp;notify_master&nbsp;/path/to_master.sh&nbsp;<br/>
&nbsp;#&nbsp;to BACKUP transition<br/>
&nbsp;notify_backup&nbsp;/path/to_backup.sh&nbsp;<br/>
&nbsp;#&nbsp;FAULT transition&nbsp;<br/>
&nbsp;notify_fault&nbsp;&quot;/path/fault.sh VG_1&quot;&nbsp;<br/>
&nbsp;#&nbsp;for ANY state transition.<br/>
&nbsp;#&nbsp;&quot;notify&quot;&nbsp;script is called AFTER the&nbsp;<br/>
&nbsp;#&nbsp;notify_*&nbsp;script(s)&nbsp;and is executed&nbsp;<br/>
&nbsp;#&nbsp;with 3 arguments provided by keepalived<br/>
&nbsp;#&nbsp;(ie don&#8217;t include parameters in the notify line).<br/>
&nbsp;#&nbsp;arguments<br/>
&nbsp;#&nbsp;$1&nbsp;=&nbsp;&quot;GROUP&quot;|&quot;INSTANCE&quot;<br/>
&nbsp;#&nbsp;$2&nbsp;=&nbsp;name of group or instance<br/>
&nbsp;#&nbsp;$3&nbsp;=&nbsp;target state of transition&nbsp;<br/>
&nbsp;#&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(&quot;MASTER&quot;|&quot;BACKUP&quot;|&quot;FAULT&quot;)<br/>
&nbsp;notify&nbsp;/path/notify.sh&nbsp;<br/>
&nbsp;#&nbsp;Send email notifcation during state transition,&nbsp;<br/>
&nbsp;#&nbsp;using addresses in global_defs above.<br/>
&nbsp;smtp_alert<br/>
&nbsp;}</p>
<h2>VRRP instance(s)</h2>
<p>describes the moveable IP for each instance of a group in vrrp_sync_group. Here are described two IPs (on inside_network and on outside_network), on machine &quot;my_hostname&quot;, which belong to the group VG_1 and which will transition together on any state change. </p>
<p>&nbsp;#You will need to write another block for outside_network.<br/>
&nbsp;vrrp_instance inside_network&nbsp;{<br/>
&nbsp;#&nbsp;Initial state, MASTER|BACKUP<br/>
&nbsp;#&nbsp;As soon as the other machine(s)&nbsp;come up,&nbsp;<br/>
&nbsp;#&nbsp;an election will be held and the machine&nbsp;<br/>
&nbsp;#&nbsp;with the highest&nbsp;&quot;priority&quot;&nbsp;will become MASTER.<br/>
&nbsp;#&nbsp;So the entry here doesn&#8217;t matter a whole lot.<br/>
&nbsp;state MASTER<br/>
&nbsp;#&nbsp;interface for inside_network, bound by vrrp<br/>
&nbsp;interface eth0<br/>
&nbsp;#&nbsp;Ignore VRRP interface faults&nbsp;(default unset)<br/>
&nbsp;dont_track_primary<br/>
&nbsp;#&nbsp;optional, monitor these as well.&nbsp;<br/>
&nbsp;#&nbsp;go to FAULT state if any of these go down.<br/>
&nbsp;track_interface&nbsp;{<br/>
eth0&nbsp;<br/>
eth1&nbsp;<br/>
&#8230;<br/>
&nbsp;}<br/>
&nbsp;#default IP for binding vrrpd is the primary IP&nbsp;<br/>
&nbsp;#on interface. If you want to hide location of vrrpd,&nbsp;<br/>
&nbsp;#use this IP as src_addr for multicast vrrp packets.<br/>
&nbsp;#(since it&#8217;s multicast, vrrpd will get the reply&nbsp;<br/>
&nbsp;#packet no matter what src_addr is used).<br/>
&nbsp;#optional<br/>
&nbsp;mcast_src_ip&nbsp;&lt;IPADDR&gt;&nbsp;<br/>
&nbsp;#&nbsp;Binding interface for lvs syncd<br/>
&nbsp;lvs_sync_daemon_interface eth1&nbsp;<br/>
&nbsp;#&nbsp;delay for gratuitous ARP after transition to MASTER<br/>
&nbsp;garp_master_delay 10&nbsp;#&nbsp;secs, default 5&nbsp;<br/>
&nbsp;#&nbsp;arbitary unique number 0..255<br/>
&nbsp;#&nbsp;used to differentiate multiple instances of vrrpd<br/>
&nbsp;#&nbsp;running on the same NIC&nbsp;(and hence same socket).<br/>
&nbsp;virtual_router_id 51<br/>
&nbsp;#&nbsp;for electing MASTER, highest priority wins.<br/>
&nbsp;#&nbsp;to be MASTER, make 50 more than other machines.<br/>
&nbsp;priority 100<br/>
&nbsp;#&nbsp;VRRP Advert interval, secs&nbsp;(use default)<br/>
&nbsp;advert_int 1<br/>
&nbsp;authentication&nbsp;{&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;Authentication block<br/>
&nbsp;&nbsp;#&nbsp;PASS||AH<br/>
&nbsp;&nbsp;#&nbsp;PASS &#8211; Simple Passwd&nbsp;(suggested)&nbsp;<br/>
&nbsp;&nbsp;#&nbsp;AH &#8211; IPSEC&nbsp;(not recommended))<br/>
&nbsp;&nbsp;auth_type PASS<br/>
&nbsp;&nbsp;#&nbsp;Password for accessing vrrpd.<br/>
&nbsp;&nbsp;#&nbsp;should be the same for all machines.<br/>
&nbsp;&nbsp;auth_pass 1234<br/>
&nbsp;#addresses add|del on change to MASTER, to BACKUP.<br/>
&nbsp;#With the same entries on other machines,<br/>
&nbsp;#the opposite transition will be occuring.<br/>
&nbsp;virtual_ipaddress&nbsp;{<br/>
&nbsp;&nbsp;&lt;IPADDR&gt;/&lt;MASK&gt;&nbsp;brd&nbsp;&lt;IPADDR&gt;&nbsp;dev&nbsp;&lt;STRING&gt;&nbsp;scope&nbsp;&lt;SCOPE&gt;&nbsp;label&nbsp;&lt;LABEL&gt;<br/>
&nbsp;&nbsp;192.168.200.17/24 dev eth1<br/>
&nbsp;&nbsp;192.168.200.18/24 dev eth2 label eth2:1<br/>
&nbsp;}<br/>
&nbsp;#VRRP IP excluded from VRRP<br/>
&nbsp;#optional.<br/>
&nbsp;#For cases with large numbers&nbsp;(eg 200)&nbsp;of IPs&nbsp;<br/>
&nbsp;#on the same interface. To decrease the number&nbsp;<br/>
&nbsp;#of packets sent in adverts, you can exclude&nbsp;<br/>
&nbsp;#most IPs from adverts.<br/>
&nbsp;#The IPs are add|del as for virtual_ipaddress.<br/>
&nbsp;virtual_ipaddress_excluded&nbsp;{&nbsp;<br/>
&nbsp;&nbsp;&lt;IPADDR&gt;/&lt;MASK&gt;&nbsp;brd&nbsp;&lt;IPADDR&gt;&nbsp;dev&nbsp;&lt;STRING&gt;&nbsp;scope&nbsp;&lt;SCOPE&gt;&nbsp;<br/>
&nbsp;&nbsp;&lt;IPADDR&gt;/&lt;MASK&gt;&nbsp;brd&nbsp;&lt;IPADDR&gt;&nbsp;dev&nbsp;&lt;STRING&gt;&nbsp;scope&nbsp;&lt;SCOPE&gt;<br/>
&nbsp;&nbsp;&#8230;<br/>
&nbsp;}<br/>
&nbsp;#&nbsp;routes add|del when changing to MASTER, to BACKUP<br/>
&nbsp;virtual_routes&nbsp;{<br/>
&nbsp;&nbsp;#&nbsp;src&nbsp;&lt;IPADDR&gt;&nbsp;[to]&nbsp;&lt;IPADDR&gt;/&lt;MASK&gt;&nbsp;via|gw&nbsp;&lt;IPADDR&gt;&nbsp;dev&nbsp;&lt;STRING&gt;&nbsp;scope&nbsp;&lt;SCOPE&gt;&nbsp;tab<br/>
&nbsp;&nbsp;src 192.168.100.1 to 192.168.109.0/24 via 192.168.200.254 dev eth1<br/>
&nbsp;&nbsp;192.168.110.0/24 via 192.168.200.254 dev eth1<br/>
&nbsp;&nbsp;192.168.111.0/24 dev eth2<br/>
&nbsp;&nbsp;192.168.112.0/24 via 192.168.100.254<br/>
&nbsp;}<br/>
&nbsp;#&nbsp;VRRP will normally preempt a lower priority<br/>
&nbsp;#&nbsp;machine when a higher priority machine comes<br/>
&nbsp;#&nbsp;online.&nbsp;&nbsp;&quot;nopreempt&quot;&nbsp;allows the lower priority<br/>
&nbsp;#&nbsp;machine to maintain the master role, even when<br/>
&nbsp;#&nbsp;a higher priority machine comes back online.<br/>
&nbsp;#&nbsp;NOTE: For this to work, the initial state of this<br/>
&nbsp;#&nbsp;entry must be BACKUP.<br/>
&nbsp;nopreempt<br/>
&nbsp;#&nbsp;Seconds after startup until preemption<br/>
&nbsp;#&nbsp;(if not disabled by&nbsp;&quot;nopreempt&quot;).<br/>
&nbsp;#&nbsp;Range: 0&nbsp;(default)&nbsp;to 1,000<br/>
&nbsp;#&nbsp;NOTE: For this to work, the initial state of this<br/>
&nbsp;#&nbsp;entry must be BACKUP.<br/>
&nbsp;preempt_delay 300&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;waits 5 minutes<br/>
&nbsp;#&nbsp;Debug level, not implemented yet.<br/>
&nbsp;debug<br/>
&nbsp;#&nbsp;notify scripts, alert as above<br/>
&nbsp;notify_master&nbsp;&lt;STRING&gt;|&lt;QUOTED-STRING&gt;<br/>
&nbsp;notify_backup&nbsp;&lt;STRING&gt;|&lt;QUOTED-STRING&gt;<br/>
&nbsp;notify_fault&nbsp;&lt;STRING&gt;|&lt;QUOTED-STRING&gt;&nbsp;<br/>
&nbsp;notify&nbsp;&lt;STRING&gt;|&lt;QUOTED-STRING&gt;&nbsp;<br/>
&nbsp;smtp_alert&nbsp;<br/>
&nbsp;}</p>
<h2>Lvs Configuration</h2>
<p>contains subblocks of <code>Virtual server group(s)</code> and <code>Virtual server(s)</code> </p>
<p> The subblocks contain arguments for <i><a href="/docs/linux/man/8-ipvsadm/">ipvsadm</a>(8). </i> A knowlege of <i><a href="/docs/linux/man/8-ipvsadm/">ipvsadm</a>(8)</i> will be helpful here.</p>
<h2>Virtual server group(s)</h2>
<p>&nbsp;#&nbsp;optional<br/>
&nbsp;#&nbsp;this groups allows a service on a real_server&nbsp;<br/>
&nbsp;#&nbsp;to belong to multiple virtual services&nbsp;<br/>
&nbsp;#&nbsp;and to be only health checked once.<br/>
&nbsp;#&nbsp;Only for very large LVSs.<br/>
&nbsp;virtual_server_group&nbsp;&lt;STRING&gt;&nbsp;{<br/>
&nbsp;&nbsp;#VIP port<br/>
&nbsp;&nbsp;&lt;IPADDR&gt;&nbsp;&lt;PORT&gt;&nbsp;<br/>
&nbsp;&nbsp;&lt;IPADDR&gt;&nbsp;&lt;PORT&gt;<br/>
&nbsp;&nbsp;&#8230;<br/>
&nbsp;&nbsp;#<br/>
&nbsp;&nbsp;#&nbsp;&lt;IPADDR RANGE&gt;&nbsp;has the form&nbsp;<br/>
&nbsp;&nbsp;#&nbsp;XXX.YYY.ZZZ.WWW-VVV eg 192.168.200.1-10&nbsp;<br/>
&nbsp;&nbsp;#&nbsp;range includes both .1 and .10 address<br/>
&nbsp;&nbsp;&lt;IPADDR RANGE&gt;&nbsp;&lt;PORT&gt;#&nbsp;VIP range VPORT<br/>
&nbsp;&nbsp;&lt;IPADDR RANGE&gt;&nbsp;&lt;PORT&gt;<br/>
&nbsp;&nbsp;&#8230;<br/>
&nbsp;&nbsp;fwmark&nbsp;&lt;INT&gt;&nbsp;&nbsp;#&nbsp;fwmark<br/>
&nbsp;&nbsp;fwmark&nbsp;&lt;INT&gt;<br/>
&nbsp;&nbsp;&#8230; }</p>
<h2>Virtual server(s)</h2>
<p>A virtual_server can be a declaration of one of</p>
<dl>
<dt><code>vip vport (IPADDR PORT pair)</code></dt>
<dt><code>fwmark &lt;INT&gt;</code></dt>
<dt><code>(virtual server) group &lt;STRING&gt;</code></dt>
<dd>&nbsp;#setup service<br/>
&nbsp;virtual_server IP port |<br/>
&nbsp;virtual_server fwmark int |<br/>
&nbsp;virtual_server group string<br/>
&nbsp;{<br/>
&nbsp;#&nbsp;delay timer for service polling<br/>
&nbsp;delay_loop&nbsp;&lt;INT&gt;&nbsp;<br/>
&nbsp;#&nbsp;LVS scheduler&nbsp;<br/>
&nbsp;lb_algo rr|wrr|lc|wlc|lblc|sh|dh&nbsp;<br/>
&nbsp;#&nbsp;LVS forwarding method<br/>
&nbsp;lb_kind NAT|DR|TUN&nbsp;<br/>
&nbsp;#&nbsp;LVS persistence timeout, sec<br/>
&nbsp;persistence_timeout&nbsp;&lt;INT&gt;&nbsp;<br/>
&nbsp;#&nbsp;LVS granularity mask&nbsp;(-M in ipvsadm)<br/>
&nbsp;persistence_granularity&nbsp;&lt;NETMASK&gt;&nbsp;<br/>
&nbsp;#&nbsp;Only TCP is implemented<br/>
&nbsp;protocol TCP&nbsp;<br/>
&nbsp;#&nbsp;If VS IP address is not set,&nbsp;<br/>
&nbsp;#&nbsp;suspend healthchecker&#8217;s activity<br/>
&nbsp;ha_suspend<br/>
&nbsp;<br/>
&nbsp;#&nbsp;VirtualHost string for HTTP_GET or SSL_GET<br/>
&nbsp;#&nbsp;eg virtualhost&nbsp;<a rel="nofollow" href="http://www.firewall.loc">www.firewall.loc</a><br/>
&nbsp;virtualhost&nbsp;&lt;STRING&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;#&nbsp;Assume silently all RSs down and healthchecks<br/>
&nbsp;#&nbsp;failed on start. This helps preventing false<br/>
&nbsp;#&nbsp;positive actions on startup. Alpha mode is<br/>
&nbsp;#&nbsp;disabled by default.<br/>
&nbsp;alpha<br/>
&nbsp;#&nbsp;On daemon shutdown, consider quorum and RS<br/>
&nbsp;#&nbsp;down notifiers for execution, where appropriate.<br/>
&nbsp;#&nbsp;Omega mode is disabled by default.<br/>
&nbsp;omega<br/>
&nbsp;#&nbsp;Minimum total weight of all live servers in<br/>
&nbsp;#&nbsp;the pool necessary to operate VS with no<br/>
&nbsp;#&nbsp;quality regression. Defaults to 1.<br/>
&nbsp;quorum&nbsp;&lt;INT&gt;<br/>
&nbsp;#&nbsp;Tolerate this much weight units compared to the<br/>
&nbsp;#&nbsp;nominal quorum, when considering quorum gain<br/>
&nbsp;#&nbsp;or loss. A flap dampener. Defaults to 0.<br/>
&nbsp;hysteresis&nbsp;&lt;INT&gt;<br/>
&nbsp;#&nbsp;Script to launch when quorum is gained.<br/>
&nbsp;quorum_up&nbsp;&lt;STRING&gt;|&lt;QUOTED-STRING&gt;<br/>
&nbsp;#&nbsp;Script to launch when quorum is lost.<br/>
&nbsp;quorum_down&nbsp;&lt;STRING&gt;|&lt;QUOTED-STRING&gt;<br/>
&nbsp;#&nbsp;setup realserver(s)<br/>
&nbsp;#&nbsp;RS to add when all realservers are down<br/>
&nbsp;sorry_server&nbsp;&lt;IPADDR&gt;&nbsp;&lt;PORT&gt;<br/>
&nbsp;<br/>
&nbsp;#&nbsp;one entry for each realserver&nbsp;<tt>&nbsp;&nbsp;&nbsp;&nbsp;</tt></dd>
<p>&nbsp;real_server&nbsp;&lt;IPADDR&gt;&nbsp;&lt;PORT&gt;&nbsp;<br/>
&nbsp;{<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;relative weight to use, default: 1<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;weight&nbsp;&lt;INT&gt;&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;Set weight to 0<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;when healthchecker detects failure<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;inhibit_on_failure&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;Script to launch when healthchecker<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;considers service as up.<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;notify_up&nbsp;&lt;STRING&gt;|&lt;QUOTED-STRING&gt;&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;Script to launch when healthchecker<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;considers service as down.<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;notify_down&nbsp;&lt;STRING&gt;|&lt;QUOTED-STRING&gt;&nbsp; </p>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;pick one healthchecker<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;HTTP_GET|SSL_GET|TCP_CHECK|SMTP_CHECK|MISC_CHECK </p>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;HTTP and SSL healthcheckers<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;HTTP_GET|SSL_GET&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;{&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;A url to test<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;can have multiple entries here<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;url&nbsp;{<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#eg path&nbsp;/&nbsp;, or path&nbsp;/mrtg2/<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;path&nbsp;&lt;STRING&gt;&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;healthcheck needs status_code<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;or status_code and digest<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;Digest computed with genhash<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;eg digest 9b3a0c85a887a256d6939da88aabd8cd<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;digest&nbsp;&lt;STRING&gt;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;status code returned in the HTTP header<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;eg status_code 200<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;status_code&nbsp;&lt;INT&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;}&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#IP, tcp port for service on realserver&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;connect_port&nbsp;&lt;PORT&gt;&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;bindto&nbsp;&lt;IPADDR&gt;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;Timeout connection, sec<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;connect_timeout&nbsp;&lt;INT&gt;&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;number of get retry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;nb_get_retry&nbsp;&lt;INT&gt;&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;delay before retry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;delay_before_retry&nbsp;&lt;INT&gt;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;}&nbsp;#HTTP_GET|SSL_GET </p>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#TCP healthchecker&nbsp;(bind to IP port)<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TCP_CHECK&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;{&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;connect_port&nbsp;&lt;PORT&gt;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;bindto&nbsp;&lt;IPADDR&gt;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;connect_timeout&nbsp;&lt;INT&gt;&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;}&nbsp;#TCP_CHECK<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;SMTP healthchecker<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;SMTP_CHECK<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;{<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;An optional host interface to check.<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;If no host directives are present, only<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;the ip address of the real server will<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;be checked.<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;host&nbsp;{<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;IP address to connect to<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;connect_ip&nbsp;&lt;IP ADDRESS&gt;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;Optional port to connect to if not<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;the default of 25<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;connect_port&nbsp;&lt;PORT&gt;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;Optional interface to use to<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;originate the connection<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;bindto&nbsp;&lt;IP ADDRESS&gt;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;}<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;Connection and read/write timeout<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;in seconds<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;connect_timeout&nbsp;&lt;INTEGER&gt;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;Number of times to retry a failed check<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;retry&nbsp;&lt;INTEGER&gt;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;Delay in seconds before retrying<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;delay_before_retry&nbsp;&lt;INTEGER&gt;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;Optional string to use for the smtp HELO request<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;helo_name&nbsp;&lt;STRING&gt;|&lt;QUOTED-STRING&gt;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;}&nbsp;#SMTP_CHECK<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#MISC healthchecker, run a program<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;MISC_CHECK&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;{<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;External system script or program<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;misc_path&nbsp;&lt;STRING&gt;|&lt;QUOTED-STRING&gt;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;Script execution timeout<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;misc_timeout&nbsp;&lt;INT&gt;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;If set, exit code from healthchecker is used<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;to dynamically adjust the weight as follows:<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;&nbsp;&nbsp;exit status 0: svc check success, weight<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;unchanged.<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;&nbsp;&nbsp;exit status 1: svc check failed.<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;&nbsp;&nbsp;exit status 2-255: svc check success, weight<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;changed to 2 less than exit status.<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;&nbsp;&nbsp;(for example: exit status of 255 would set<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;#&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;weight to 253)<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;misc_dynamic<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;}<br/>
&nbsp;}&nbsp;#&nbsp;realserver defn<br/>
&nbsp;}&nbsp;#&nbsp;virtual service</dl>
<h2>Author</h2>
<p>Joseph Mack.<br/>
 Information derived from doc/keepalived.conf.SYNOPSIS, doc/samples/keepalived.conf.* and Changelog by Alexandre Cassen for keepalived-1.1.4, and from HOWTOs by Adam Fletcher and Vince Worthington.</p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/8-ipvsadm/">ipvsadm</a>(8), ip &#8211;help. </p>
</p>