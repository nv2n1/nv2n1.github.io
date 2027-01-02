---
title: "xtables-addons(8)"
name: "xtables-addons"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xtables-addons/"
description: "Xtables-addons – additional extensions for iptables, ip6tables, etc."
---

<p>Xtables-addons – additional extensions for iptables, ip6tables, etc.</p> <h2>Targets</h2> <h3>ACCOUNT</h3>
<p>The ACCOUNT target is a high performance accounting system for large local networks. It allows per-IP accounting in whole prefixes of IPv4 addresses with size of up to /8 without the need to add individual accounting rule for each IP address.</p>
<p>The ACCOUNT is designed to be queried for data every second or at least every ten seconds. It is written as kernel module to handle high bandwidths without packet loss.</p>
<p>The largest possible subnet size is 24 bit, meaning for example 10.0.0.0/8 network. ACCOUNT uses fixed internal data structures which speeds up the processing of each packet. Furthermore, accounting data for one complete 192.168.1.X/24 network takes 4 KB of memory. Memory for 16-bit or 24-bit networks is only allocated when needed.</p>
<p>To optimize the kernel&lt;-&gt;userspace data transfer a bit more, the kernel module only transfers information about IPs, where the src/dst packet counter is not 0. This saves precious kernel time.</p>
<p>There is no /proc interface as it would be too slow for continuous access. The read-and-flush query operation is the fastest, as no internal data snapshot needs to be created&amp;copied for all data. Use the &quot;read&quot; operation without flush only for debugging purposes!</p>
<p>Usage:</p>
<p>ACCOUNT takes two mandatory parameters:</p>
<dl> 
<dt><b>--addr</b> <i>network</i><b>/</b><i>netmask</i></dt> 
<dd>where <i>network</i><b>/</b><i>netmask</i> is the subnet to account for, in CIDR syntax</dd> 
<dt><b>--tname</b> <i>NAME</i></dt> 
<dd>where <i>NAME</i> is the name of the table where the accounting information should be stored</dd>
</dl>
<p>The subnet 0.0.0.0/0 is a special case: all data are then stored in the src_bytes and src_packets structure of slot &quot;0&quot;. This is useful if you want to account the overall traffic to/from your internet provider.</p>
<p>The data can be queried using the userspace libxt_ACCOUNT_cl library, and by the reference implementation to show usage of this library, the <b>iptaccount</b>(8) tool.</p>
<p>Here is an example of use:</p>
<p>iptables -A FORWARD -j ACCOUNT --addr 0.0.0.0/0 --tname all_outgoing; iptables -A FORWARD -j ACCOUNT --addr 192.168.1.0/24 --tname sales;</p>
<p>This creates two tables called &quot;all_outgoing&quot; and &quot;sales&quot; which can be queried using the userspace library/iptaccount tool.</p>
<p>Note that this target is non-terminating — the packet destined to it will continue traversing the chain in which it has been used.</p>
<p>Also note that once a table has been defined for specific CIDR address/netmask block, it can be referenced multiple times using -j ACCOUNT, provided that both the original table name and address/netmask block are specified.</p>
<p>For more information go to https://www.intra2net.com/en/developer/ipt_ACCOUNT/</p> <h3>CHAOS</h3>
<p>Causes confusion on the other end by doing odd things with incoming packets. CHAOS will randomly reply (or not) with one of its configurable subtargets:</p>
<dl> 
<dt><b>--delude</b></dt> 
<dd>Use the REJECT and DELUDE targets as a base to do a sudden or deferred connection reset, fooling some network scanners to return non-deterministic (randomly open/closed) results, and in case it is deemed open, it is actually closed/filtered.</dd> 
<dt><b>--tarpit</b></dt> 
<dd>Use the REJECT and TARPIT target as a base to hold the connection until it times out. This consumes conntrack entries when connection tracking is loaded (which usually is on most machines), and routers between you and the Internet may fail to do their connection tracking if they have to handle more connections than they can.</dd>
</dl>
<p>The randomness factor of not replying vs. replying can be set during load-time of the xt_CHAOS module or during runtime in /sys/modules/xt_CHAOS/parameters.</p>
<p>See https://inai.de/projects/chaostables/ for more information about CHAOS, DELUDE and lscan.</p> <h3>DELUDE</h3>
<p>The DELUDE target will reply to a SYN packet with SYN-ACK, and to all other packets with an RST. This will terminate the connection much like REJECT, but network scanners doing TCP half-open discovery can be spoofed to make them believe the port is open rather than closed/filtered.</p> <h3>DHCPMAC</h3>
<p>In conjunction with ebtables, DHCPMAC can be used to completely change all MAC addresses from and to a VMware-based virtual machine. This is needed because VMware does not allow one to set a non-VMware MAC address before an operating system is booted (and the MAC be changed with `ip link set eth0 address aa:bb..`).</p>
<dl> 
<dt><b>--set-mac</b> <i>aa:bb:cc:dd:ee:ff</i>[<b>/</b><i>mask</i>]</dt> 
<dd>Replace the client host MAC address field in the DHCP message with the given MAC address. This option is mandatory. The <i>mask</i> parameter specifies the prefix length of bits to change.</dd>
</dl>
<p>EXAMPLE, replacing all addresses from one of VMware's assigned vendor IDs (00:50:56) addresses with something else:</p>
<p>iptables -t mangle -A FORWARD -p udp --dport 67 -m physdev --physdev-in vmnet1 -m dhcpmac --mac 00:50:56:00:00:00/24 -j DHCPMAC --set-mac ab:cd:ef:00:00:00/24</p>
<p>iptables -t mangle -A FORWARD -p udp --dport 68 -m physdev --physdev-out vmnet1 -m dhcpmac --mac ab:cd:ef:00:00:00/24 -j DHCPMAC --set-mac 00:50:56:00:00:00/24</p>
<p>(This assumes there is a bridge interface that has vmnet1 as a port. You will also need to add appropriate ebtables rules to change the MAC address of the Ethernet headers.)</p> <h3>DNETMAP</h3>
<p>The <b>DNETMAP</b> target allows dynamic two-way 1:1 mapping of IPv4 subnets. A single rule can map a private subnet to a shorter public subnet, creating and maintaining unambiguous private-public IP address bindings. The second rule can be used to map new flows to a private subnet according to maintained bindings. The target allows efficient public IPv4 space usage and unambiguous NAT at the same time.</p>
<p>The target can be used only in the <b>nat</b> table in <b>POSTROUTING</b> or <b>OUTPUT</b> chains for SNAT, and in <b>PREROUTING</b> for DNAT. Only flows directed to bound addresses will be DNATed. The packet continues chain traversal if there is no free postnat address to be assigned to the prenat address. The default binding <b>TTL</b> is <i>10 minutes</i> and can be changed using the <b>default_ttl</b> module option. The default address hash size is 256 and can be changed using the <b>hash_size</b> module option.</p>
<dl> 
<dt><b>--prefix</b> <i>addr</i><b>/</b><i>mask</i></dt> 
<dd>The network subnet to map to. If not specified, all existing prefixes are used.</dd> 
<dt><b>--reuse</b></dt> 
<dd>Reuse the entry for a given prenat address from any prefix even if the binding's TTL is &lt; 0.</dd> 
<dt><b>--persistent</b></dt> 
<dd>Set the prefix to be persistent. It will not be removed after deleting the last iptables rule. The option is effective only in the first rule for a given prefix. If you need to change persistency for an existing prefix, please use the procfs interface described below.</dd> 
<dt><b>--static</b></dt> 
<dd>Do not create dynamic mappings using this rule. Use static mappings only. Note that you need to create static mappings via the procfs interface for this rule for this option to have any effect.</dd> 
<dt><b>--ttl</b> <i>seconds</i></dt> 
<dd>Reset the binding's TTL value to <i>seconds</i>. If a negative value is specified, the binding's TTL is kept unchanged. If this option is not specified, then the default TTL value (600s) is used.</dd>
</dl>
<p><b>* /proc interface</b></p>
<p>The module creates the following entries for each new specified subnet:</p>
<dl> 
<dt><b>/proc/net/xt_DNETMAP/</b><i>subnet</i><b>_</b><i>mask</i></dt> 
<dd>Contains the binding table for the given <i>subnet/mask</i>. Each line contains <b>prenat address</b>, <b>postnat address</b>, <b>ttl</b> (seconds until the entry times out), <b>lasthit</b> (last hit to the entry in seconds relative to system boot time). Please note that the <b>ttl</b> and <b>lasthit</b> entries contain an ‘<b>S</b>’ in case of a static binding.</dd> 
<dt><b>/proc/net/xt_DNETMAP/</b><i>subnet</i><b>_</b><i>mask</i><b>_stat</b></dt> 
<dd>Contains statistics for a given <i>subnet/mask</i>. The line contains four numerical values separated by spaces. The first one is the number of currently used dynamic addresses (bindings with negative TTL excluded), the second one is the number of static assignments, the third one is the number of all usable addresses in the subnet, and the fourth one is the mean <b>TTL</b> value for all active entries. If the prefix has the persistent flag set, it will be noted as fifth entry.</dd>
</dl>
<p>The following write operations are supported via the procfs interface:</p>
<dl> 
<dt>echo &quot;+<i>prenat-address</i>:<i>postnat-address</i>&quot; &gt;<b>/proc/net/xt_DNETMAP/subnet_mask</b></dt> 
<dd>Adds a static binding between the prenat and postnap address. If postnat_address is already bound, any previous binding will be timed out immediately. A static binding is never timed out.</dd> 
<dt>echo &quot;-<i>address</i>&quot; &gt;<b>/proc/net/xt_DNETMAP/subnet_mask</b></dt> 
<dd>Removes the binding with <i>address</i> as prenat or postnat address. If the removed binding is currently static, it will make the entry available for dynamic allocation.</dd> 
<dt>echo &quot;+persistent&quot; &gt;<b>/proc/net/xt_DNETMAP/subnet_mask</b></dt> 
<dd>Sets the persistent flag for the prefix. It is useful if you do not want bindings to get flushed when the firewall is restarted. You can check if the prefix is persistent by printing the contents of <b>/proc/net/xt_DNETMAP/</b><i>subnet</i><b>_</b><i>mask</i><b>_stat</b>.</dd> 
<dt>echo &quot;-persistent&quot; &gt;<b>/proc/net/xt_DNETMAP/subnet_mask</b></dt> 
<dd>Unsets the persistent flag for the prefix. In this mode, the prefix will be deleted if the last iptables rule for that prefix is removed.</dd> 
<dt>echo &quot;flush&quot; &gt;<b>/proc/net/xt_DNETMAP/subnet_mask</b></dt> 
<dd>Flushes all bindings for the specific prefix. All static entries are also flushed and become available for dynamic bindings.</dd>
</dl>
<p>Note! Entries are removed if the last iptables rule for a specific prefix is deleted unless the persistent flag is set.</p>
<p><b>* Logging</b></p>
<p>The module logs binding add/timeout events to klog. This behavior can be disabled using the <b>disable_log</b> module parameter.</p>
<p><b>* Examples</b></p>
<p><b>1.</b> Map subnet 192.168.0.0/24 to subnets 20.0.0.0/26. SNAT only:</p>
<p>iptables -t nat -A POSTROUTING -s 192.168.0.0/24 -j DNETMAP --prefix 20.0.0.0/26</p>
<p>Active hosts from the 192.168.0.0/24 subnet are mapped to 20.0.0.0/26. If the packet from a not yet bound prenat address hits the rule and there are no free or timed-out (TTL&lt;0) entries in prefix 20.0.0.0/28, then a notice is logged to klog and chain traversal continues. If packet from an already-bound prenat address hits the rule, the binding's TTL value is reset to default_ttl and SNAT is performed.</p>
<p><b>2.</b> Use of <b>--reuse</b> and <b>--ttl</b> switches, multiple rule interaction:</p>
<p>iptables -t nat -A POSTROUTING -s 192.168.0.0/24 -j DNETMAP --prefix 20.0.0.0/26 --reuse --ttl 200</p>
<p>iptables -t nat -A POSTROUTING -s 192.168.0.0/24 -j DNETMAP --prefix 30.0.0.0/26</p>
<p>Active hosts from 192.168.0.0/24 subnet are mapped to 20.0.0.0/26 with TTL = 200 seconds. If there are no free addresses in first prefix, the next one (30.0.0.0/26) is used with the default TTL. It is important to note that the first rule SNATs all flows whose source address is already actively bound (TTL&gt;0) to ANY prefix. The <b>--reuse</b> parameter makes this functionality work even for inactive (TTL&lt;0) entries.</p>
<p>If both subnets are exhausted, then chain traversal continues.</p>
<p><b>3.</b> Map 192.168.0.0/24 to subnets 20.0.0.0/26 in a bidirectional way:</p>
<p>iptables -t nat -A POSTROUTING -s 192.168.0.0/24 -j DNETMAP --prefix 20.0.0.0/26</p>
<p>iptables -t nat -A PREROUTING -j DNETMAP</p>
<p>If the host 192.168.0.10 generates some traffic, it gets bound to first free address in the subnet — 20.0.0.0. Now, any traffic directed to 20.0.0.0 gets DNATed to 192.168.0.10 as long as there is an active (TTL&gt;0) binding. There is no need to specify <b>--prefix</b> parameter in a PREROUTING rule, because this way, it DNATs traffic to all active prefixes. You could specify the prefix you would like to make DNAT work for a specific prefix only.</p>
<p><b>4.</b> Map 192.168.0.0/24 to subnets 20.0.0.0/26 with static assignments only:</p>
<p>iptables -t nat -A POSTROUTING -s 192.168.0.0/24 -j DNETMAP --prefix 20.0.0.0/26 --static</p>
<p>echo &quot;+192.168.0.10:20.0.0.1&quot; &gt;/proc/net/xt_DNETMAP/20.0.0.0_26 <br/> echo &quot;+192.168.0.11:20.0.0.2&quot; &gt;/proc/net/xt_DNETMAP/20.0.0.0_26 <br/> echo &quot;+192.168.0.51:20.0.0.3&quot; &gt;/proc/net/xt_DNETMAP/20.0.0.0_26</p>
<p>This configuration will allow only preconfigured static bindings to work due to the <b>static</b> rule option. Without this flag, dynamic bindings would be created using non-static entries.</p>
<p><b>5.</b> Persistent prefix:</p>
<p>iptables -t nat -A POSTROUTING -s 192.168.0.0/24 -j DNETMAP --prefix 20.0.0.0/26 --persistent <br/> <b>or</b> <br/> iptables -t nat -A POSTROUTING -s 192.168.0.0/24 -j DNETMAP --prefix 20.0.0.0/26 <br/> echo &quot;+persistent&quot; &gt;/proc/net/xt_DNETMAP/20.0.0.0_26</p>
<p>Now, we can check the persistent flag of the prefix: <br/> cat /proc/net/xt_DNETMAP/20.0.0.0_26 <br/> 0 0 64 0 <b>persistent</b></p>
<p>Flush the iptables nat table and see that prefix is still in existence: <br/> iptables -F -t nat <br/> ls -l /proc/net/xt_DNETMAP <br/> -rw-r--r-- 1 root root 0 06-10 09:01 20.0.0.0_26 <br/> -rw-r--r-- 1 root root 0 06-10 09:01 20.0.0.0_26_stat</p> <h3>ECHO</h3>
<p>The <b>ECHO</b> target will send back all packets it received. It serves as an examples for an Xtables target.</p>
<p>ECHO takes no options.</p> <h3>IPMARK</h3>
<p>Allows you to mark a received packet basing on its IP address. This can replace many mangle/mark entries with only one, if you use firewall based classifier.</p>
<p>This target is to be used inside the <b>mangle</b> table.</p>
<dl> 
<dt><b>--addr</b> {<b>src</b>|<b>dst</b>}</dt> 
<dd>Select source or destination IP address as a basis for the mark.</dd> 
<dt><b>--and-mask</b> <i>mask</i></dt> 
<dd>Perform bitwise AND on the IP address and this bitmask.</dd> 
<dt><b>--or-mask</b> <i>mask</i></dt> 
<dd>Perform bitwise OR on the IP address and this bitmask.</dd> 
<dt><b>--shift</b> <i>value</i></dt> 
<dd>Shift addresses to the right by the given number of bits before taking it as a mark. (This is done before ANDing or ORing it.) This option is needed to select part of an IPv6 address, because marks are only 32 bits in size.</dd>
</dl>
<p>The order of IP address bytes is reversed to meet &quot;human order of bytes&quot;: 192.168.0.1 is 0xc0a80001. At first the &quot;AND&quot; operation is performed, then &quot;OR&quot;.</p>
<p>Examples:</p>
<p>We create a queue for each user, the queue number is adequate to the IP address of the user, e.g.: all packets going to/from 192.168.5.2 are directed to 1:0502 queue, 192.168.5.12 -&gt; 1:050c etc.</p>
<p>We have one classifier rule:</p>
<dl> 
 
<dd>tc filter add dev eth3 parent 1:0 protocol ip fw</dd>
</dl>
<p>Earlier we had many rules just like below:</p>
<dl> 
 
<dd>iptables -t mangle -A POSTROUTING -o eth3 -d 192.168.5.2 -j MARK --set-mark 0x10502</dd> 
 
<dd>iptables -t mangle -A POSTROUTING -o eth3 -d 192.168.5.3 -j MARK --set-mark 0x10503</dd>
</dl>
<p>Using IPMARK target we can replace all the mangle/mark rules with only one:</p>
<dl> 
 
<dd>iptables -t mangle -A POSTROUTING -o eth3 -j IPMARK --addr dst --and-mask 0xffff --or-mask 0x10000</dd>
</dl>
<p>On the routers with hundreds of users there should be significant load decrease (e.g. twice).</p>
<p>(IPv6 example) If the source address is of the form 2001:db8:45:1d:20d:93ff:fe9b:e443 and the resulting mark should be 0x93ff, then a right-shift of 16 is needed first:</p>
<dl> 
 
<dd>-t mangle -A PREROUTING -s 2001:db8::/32 -j IPMARK --addr src --shift 16 --and-mask 0xFFFF</dd>
</dl> <h3>LOGMARK</h3>
<p>The LOGMARK target will log packet and connection marks to syslog.</p>
<dl> 
<dt><b>--log-level</b> <i>level</i></dt> 
<dd>A logging level between 0 and 8 (inclusive).</dd> 
<dt><b>--log-prefix</b> <i>string</i></dt> 
<dd>Prefix log messages with the specified prefix; up to 29 bytes long, and useful for distinguishing messages in the logs.</dd>
</dl> <h3>PROTO</h3>
<p>The PROTO target modifies the protocol number in IP packet header.</p>
<dl> 
<dt><b>--proto-set</b> <i>proto_num</i></dt> 
<dd>This option is mandatory. <i>proto_num</i> is the protocol number to which you want to modify the packets.</dd> 
<dt><b>--stop-at-frag</b></dt> 
<dd>This option is only valid for IPv6 rules. When specifying this option, the fragment extension header will be seen as a non-extension header.</dd> 
<dt><b>--stop-at-auth</b></dt> 
<dd>This option is only valid for IPv6 rules. When specifying this option, the authentication extension header will be seen as a non-extension header.</dd>
</dl>
<p>For IPv4 packets, the <b>Protocol</b> field is modified and the checksum is recalculated.</p>
<p>For IPv6 packets, the scenario can be more complex due to the introduction of the extension headers mechanism. By default, the PROTO target will scan the IPv6 packet, finding the last extension header and modify its <b>Next-header</b> field. Normally, the following headers will be seen as an extension header: <i>NEXTHDR_HOP</i>, <i>NEXTHDR_ROUTING</i>, <i>NEXTHDR_FRAGMENT</i>, <i>NEXTHDR_AUTH</i>, <i>NEXTHDR_DEST</i>.</p>
<p>For fragmented packets, only the first fragment is processed and other fragments are not touched.</p> <h3>SYSRQ</h3>
<p>The SYSRQ target allows one to remotely trigger sysrq on the local machine over the network. This can be useful when vital parts of the machine hang, for example an oops in a file system causing locks to be not released and processes to get stuck as a result — if still possible, use /proc/sysrq-trigger. Even when processes are stuck, interrupts are likely to be still processed, and as such, sysrq can be triggered through incoming network packets.</p>
<p>The xt_SYSRQ implementation uses a salted hash and a sequence number to prevent network sniffers from either guessing the password or replaying earlier requests. The initial sequence number comes from the time of day so you will have a small window of vulnerability should time go backwards at a reboot. However, the file /sys/module/xt_SYSREQ/seqno can be used to both query and update the current sequence number. Also, you should limit as to who can issue commands using <b>-s</b> and/or <b>-m mac</b>, and also that the destination is correct using <b>-d</b> (to protect against potential broadcast packets), noting that it is still short of MAC/IP spoofing:</p>
<dl> 
 
<dd>-A INPUT -s 10.10.25.1 -m mac --mac-source aa:bb:cc:dd:ee:ff -d 10.10.25.7 -p udp --dport 9 -j SYSRQ</dd> 
 
<dd>(with IPsec) -A INPUT -s 10.10.25.1 -d 10.10.25.7 -m policy --dir in --pol ipsec --proto esp --tunnel-src 10.10.25.1 --tunnel-dst 10.10.25.7 -p udp --dport 9 -j SYSRQ</dd>
</dl>
<p>You should also limit the rate at which connections can be received to limit the CPU time taken by illegal requests, for example:</p>
<dl> 
 
<dd>-A INPUT -s 10.10.25.1 -m mac --mac-source aa:bb:cc:dd:ee:ff -d 10.10.25.7 -p udp --dport 9 -m limit --limit 5/minute -j SYSRQ</dd>
</dl>
<p>This extension does not take any options. The <b>-p udp</b> options are required.</p>
<p>The SYSRQ password can be changed through /sys/module/xt_SYSRQ/parameters/password, for example:</p>
<dl> 
 
<dd>echo -n &quot;password&quot; &gt;/sys/module/xt_SYSRQ/parameters/password</dd>
</dl>
<p>The module will not respond to sysrq requests until a password has been set.</p>
<p>Alternatively, the password may be specified at modprobe time, but this is insecure as people can possible see it through <a href="/docs/linux/man/1-ps/">ps</a>(1). You can use an option line in e.g. /etc/modprobe.d/xt_sysrq if it is properly guarded, that is, only readable by root.</p>
<dl> 
 
<dd>options xt_SYSRQ password=cookies</dd>
</dl>
<p>The hash algorithm can also be specified as a module option, for example, to use SHA-256 instead of the default SHA-1:</p>
<dl> 
 
<dd>options xt_SYSRQ hash=sha256</dd>
</dl>
<p>The xt_SYSRQ module is normally silent unless a successful request is received, but the <i>debug</i> module parameter can be used to find exactly why a seemingly correct request is not being processed.</p>
<p>To trigger SYSRQ from a remote host, just use socat:</p>

<pre>sysrq_key=&quot;s&quot;  # the SysRq key(s)
password=&quot;password&quot;
seqno=&quot;$(date +%s)&quot;
salt=&quot;$(dd bs=12 count=1 if=/dev/urandom 2&gt;/dev/null |
    openssl enc -base64)&quot;
ipaddr=&quot;2001:0db8:0000:0000:0000:ff00:0042:8329&quot;
req=&quot;$sysrq_key,$seqno,$salt&quot;
req=&quot;$req,$(echo -n &quot;$req,$ipaddr,$password&quot; | sha1sum | cut -c1-40)&quot;
echo &quot;$req&quot; | socat stdin udp-sendto:$ipaddr:9</pre>
<p>See the Linux docs for possible sysrq keys. Important ones are: re(b)oot, power(o)ff, (s)ync file systems, (u)mount and remount readonly. More than one sysrq key can be used at once, but bear in mind that, for example, a sync may not complete before a subsequent reboot or poweroff.</p>
<p>An IPv4 address should have no leading zeros, an IPv6 address should be in the full expanded form (as shown above). The debug option will cause output to be emitted in the same form.</p>
<p>The hashing scheme should be enough to prevent mis-use of SYSRQ in many environments, but it is not perfect: take reasonable precautions to protect your machines.</p> <h3>TARPIT</h3>
<p>Captures and holds incoming TCP connections using no local per-connection resources.</p>
<p>TARPIT only works at the TCP level, and is totally application agnostic. This module will answer a TCP request and play along like a listening server, but aside from sending an ACK or RST, no data is sent. Incoming packets are ignored and dropped. The attacker will terminate the session eventually. This module allows the initial packets of an attack to be captured by other software for inspection. In most cases this is sufficient to determine the nature of the attack.</p>
<p>This offers similar functionality to LaBrea &lt;https://labrea.sourceforge.io/&gt; but does not require dedicated hardware or IPs. Any TCP port that you would normally DROP or REJECT can instead become a tarpit.</p>
<dl> 
<dt><b>--tarpit</b></dt> 
<dd>This mode completes a connection with the attacker but limits the window size to 0, thus keeping the attacker waiting long periods of time. While he is maintaining state of the connection and trying to continue every 60-240 seconds, we keep none, so it is very lightweight. Attempts to close the connection are ignored, forcing the remote side to time out the connection in 12-24 minutes. This mode is the default.</dd> 
<dt><b>--honeypot</b></dt> 
<dd>This mode completes a connection with the attacker, but signals a normal window size, so that the remote side will attempt to send data, often with some very nasty exploit attempts. We can capture these packets for decoding and further analysis. The module does not send any data, so if the remote expects an application level response, the game is up.</dd> 
<dt><b>--reset</b></dt> 
<dd>This mode is handy because we can send an inline RST (reset). It has no other function.</dd>
</dl>
<p>To tarpit connections to TCP port 80 destined for the current machine:</p>
<dl> 
 
<dd>-A INPUT -p tcp -m tcp --dport 80 -j TARPIT</dd>
</dl>
<p>To significantly slow down Code Red/Nimda-style scans of unused address space, forward unused ip addresses to a Linux box not acting as a router (e.g. &quot;ip route 10.0.0.0 255.0.0.0 ip.of.linux.box&quot; on a Cisco), enable IP forwarding on the Linux box, and add:</p>
<dl> 
 
<dd>-A FORWARD -p tcp -j TARPIT</dd> 
 
<dd>-A FORWARD -j DROP</dd>
</dl>
<p>NOTE: If you use the conntrack module while you are using TARPIT, you should also use unset tracking on the packet, or the kernel will unnecessarily allocate resources for each TARPITted connection. To TARPIT incoming connections to the standard IRC port while using conntrack, you could:</p>
<dl> 
 
<dd>-t raw -A PREROUTING -p tcp --dport 6667 -j CT --notrack</dd> 
 
<dd>-A INPUT -p tcp --dport 6667 -j NFLOG</dd> 
 
<dd>-A INPUT -p tcp --dport 6667 -j TARPIT</dd>
</dl> <h2>Matches</h2> <h3>asn</h3>
<p>Match a packet by its source or destination autonomous system number (ASN).</p>
<dl> 
<dt>[<b>!</b>] <b>--src-asn</b>, <b>--source-number</b> <i>number</i>[<b>,</b><i>number</i><b>...</b>]</dt> 
<dd>Match packet coming from (one of) the specified ASN(s)</dd> 
<dt>[<b>!</b>] <b>--dst-asn</b>, <b>--destination-number</b> <i>country</i>[<b>,</b><i>country</i><b>...</b>]</dt> 
<dd>Match packet going to (one of) the specified ASN(s)</dd>
</dl>
<p>The extra files you will need are the binary database files. They are generated from an ASN-subnet database with the asn_build_db.pl tool that is shipped with the source package, and which should be available in compiled packages in /usr/lib(exec)/xtables-addons/. The first command retrieves CSV files from MaxMind, while the other two build packed bisectable range files:</p>
<p>mkdir -p /usr/share/xt_asn; cd /tmp; $path/to/xt_asn_dl;</p>
<p>$path/to/xt_asn_build -D /usr/share/xt_asn</p>
<p>The shared library is hardcoded to look in these paths, so use them.</p> <h3>condition</h3>
<p>This matches if a specific condition variable is (un)set.</p>
<dl> 
<dt>[<b>!</b>] <b>--condition</b> <i>name</i></dt> 
<dd>Match on boolean value stored in /proc/net/nf_condition/<i>name</i>.</dd>
</dl> <h3>dhcpmac</h3>
<dl> 
<dt><b>--mac</b> <i>aa:bb:cc:dd:ee:ff</i>[<b>/</b><i>mask</i>]</dt> 
<dd>Matches the DHCP &quot;Client Host&quot; address (a MAC address) in a DHCP message. <i>mask</i> specifies the prefix length of the initial portion to match.</dd>
</dl> <h3>fuzzy</h3>
<p>This module matches a rate limit based on a fuzzy logic controller (FLC).</p>
<dl> 
<dt><b>--lower-limit</b> <i>number</i></dt> 
<dd>Specifies the lower limit, in packets per second.</dd> 
<dt><b>--upper-limit</b> <i>number</i></dt> 
<dd>Specifies the upper limit, also in packets per second.</dd>
</dl> <h3>geoip</h3>
<p>Match a packet by its source or destination country.</p>
<dl> 
<dt>[<b>!</b>] <b>--src-cc</b>, <b>--source-country</b> <i>country</i>[<b>,</b><i>country</i><b>...</b>]</dt> 
<dd>Match packet coming from (one of) the specified country(ies)</dd> 
<dt>[<b>!</b>] <b>--dst-cc</b>, <b>--destination-country</b> <i>country</i>[<b>,</b><i>country</i><b>...</b>]</dt> 
<dd>Match packet going to (one of) the specified country(ies)</dd> 
<dt>NOTE:</dt> 
<dd>The country is inputed by its ISO 3166 code.</dd>
</dl>
<p>The extra files you will need is the binary database files. They are generated from a country-subnet database with the geoip_build_db.pl tool that is shipped with the source package, and which should be available in compiled packages in /usr/lib(exec)/xtables-addons/. The first command retrieves CSV files from MaxMind, while the other two build packed bisectable range files:</p>
<p>mkdir -p /usr/share/xt_geoip; cd /tmp; $path/to/xt_geoip_dl;</p>
<p>$path/to/xt_geoip_build -D /usr/share/xt_geoip GeoIP*.csv;</p>
<p>The shared library is hardcoded to look in these paths, so use them.</p> <h3>gradm</h3>
<p>This module matches packets based on grsecurity RBAC status.</p>
<dl> 
<dt>[<b>!</b>] <b>--enabled</b></dt> 
<dd>Matches packets if grsecurity RBAC is enabled.</dd> 
<dt>[<b>!</b>] <b>--disabled</b></dt> 
<dd>Matches packets if grsecurity RBAC is disabled.</dd>
</dl> <h3>iface</h3>
<p>Allows you to check interface states. First, an interface needs to be selected for comparison. Exactly one option of the following three must be specified:</p>
<dl> 
<dt><b>--iface</b> <i>name</i></dt> 
<dd>Check the states on the given interface.</dd> 
<dt><b>--dev-in</b></dt> 
<dd>Check the states on the interface on which the packet came in. If the input device is not set, because for example you are using -m iface in the OUTPUT chain, this submatch returns false.</dd> 
<dt><b>--dev-out</b></dt> 
<dd>Check the states on the interface on which the packet will go out. If the output device is not set, because for example you are using -m iface in the INPUT chain, this submatch returns false.</dd>
</dl>
<p>Following that, one can select the interface properties to check for:</p>
<dl> 
<dt>[<b>!</b>] <b>--up</b>, [<b>!</b>] <b>--down</b></dt> 
<dd>Check the UP flag.</dd> 
<dt>[<b>!</b>] <b>--broadcast</b></dt> 
<dd>Check the BROADCAST flag.</dd> 
<dt>[<b>!</b>] <b>--loopback</b></dt> 
<dd>Check the LOOPBACK flag.</dd> 
<dt>[<b>!</b>] <b>--pointtopoint</b></dt> 
<dd>Check the POINTTOPOINT flag.</dd> 
<dt>[<b>!</b>] <b>--running</b></dt> 
<dd>Check the RUNNING flag. Do NOT rely on it!</dd> 
<dt>[<b>!</b>] <b>--noarp</b>, [<b>!</b>] <b>--arp</b></dt> 
<dd>Check the NOARP flag.</dd> 
<dt>[<b>!</b>] <b>--promisc</b></dt> 
<dd>Check the PROMISC flag.</dd> 
<dt>[<b>!</b>] <b>--multicast</b></dt> 
<dd>Check the MULTICAST flag.</dd> 
<dt>[<b>!</b>] <b>--dynamic</b></dt> 
<dd>Check the DYNAMIC flag.</dd> 
<dt>[<b>!</b>] <b>--lower-up</b></dt> 
<dd>Check the LOWER_UP flag.</dd> 
<dt>[<b>!</b>] <b>--dormant</b></dt> 
<dd>Check the DORMANT flag.</dd>
</dl> <h3>ipp2p</h3>
<p>This module matches certain packets in P2P flows. It is not designed to match all packets belonging to a P2P connection — use IPP2P together with CONNMARK for this purpose.</p>
<p>Use it together with -p tcp or -p udp to search these protocols only or without -p switch to search packets of both protocols.</p>
<p>IPP2P provides the following options, of which one or more may be specified on the command line:</p>
<dl> 
<dt><b>--edk</b></dt> 
<dd>Matches as many eDonkey/eMule packets as possible.</dd> 
<dt><b>--kazaa</b></dt> 
<dd>Matches as many KaZaA packets as possible.</dd> 
<dt><b>--gnu</b></dt> 
<dd>Matches as many Gnutella packets as possible.</dd> 
<dt><b>--dc</b></dt> 
<dd>Matches as many Direct Connect packets as possible.</dd> 
<dt><b>--bit</b></dt> 
<dd>Matches BitTorrent packets.</dd> 
<dt><b>--apple</b></dt> 
<dd>Matches AppleJuice packets.</dd> 
<dt><b>--soul</b></dt> 
<dd>Matches some SoulSeek packets. Considered as beta, use careful!</dd> 
<dt><b>--winmx</b></dt> 
<dd>Matches some WinMX packets. Considered as beta, use careful!</dd> 
<dt><b>--ares</b></dt> 
<dd>Matches Ares and AresLite packets. Use together with -j DROP only.</dd> 
<dt><b>--debug</b></dt> 
<dd>Prints some information about each hit into kernel logfile. May produce huge logfiles so beware!</dd>
</dl>
<p>Note that ipp2p may not (and often, does not) identify all packets that are exchanged as a result of running filesharing programs.</p>
<p>There is more information on http://ipp2p.org/ , but it has not been updated since September 2006, and the syntax there is different from the ipp2p.c provided in Xtables-addons; most importantly, the --ipp2p flag was removed due to its ambiguity to match &quot;all known&quot; protocols.</p> <h3>ipv4options</h3>
<p>The &quot;ipv4options&quot; module allows one to match against a set of IPv4 header options.</p>
<dl> 
<dt><b>--flags</b> [<b>!</b>]<i>symbol</i>[<b>,</b>[<b>!</b>]<i>symbol...</i>]</dt> 
<dd>Specify the options that shall appear or not appear in the header. Each symbol specification is delimited by a comma, and a '!' can be prefixed to a symbol to negate its presence. Symbols are either the name of an IPv4 option or its number. See examples below.</dd> 
<dt><b>--any</b></dt> 
<dd>By default, all of the flags specified must be present/absent, that is, they form an AND condition. Use the --any flag instead to use an OR condition where only at least one symbol spec must be true.</dd>
</dl>
<p>Known symbol names (and their number):</p>
<p>1 — <b>nop</b></p>
<p>2 — <b>security</b> — RFC 1108</p>
<p>3 — <b>lsrr</b> — Loose Source Routing, RFC 791</p>
<p>4 — <b>timestamp</b> — RFC 781, 791</p>
<p>7 — <b>record-route</b> — RFC 791</p>
<p>9 — <b>ssrr</b> — Strict Source Routing, RFC 791</p>
<p>11 — <b>mtu-probe</b> — RFC 1063</p>
<p>12 — <b>mtu-reply</b> — RFC 1063</p>
<p>18 — <b>traceroute</b> — RFC 1393</p>
<p>20 — <b>router-alert</b> — RFC 2113</p>
<p>Examples:</p>
<p>Match packets that have both Timestamp and NOP: -m ipv4options --flags nop,timestamp</p>
<p>~ that have either of Timestamp or NOP, or both: --flags nop,timestamp --any</p>
<p>~ that have Timestamp and no NOP: --flags '!nop,timestamp'</p>
<p>~ that have either no NOP or a timestamp (or both conditions): --flags '!nop,timestamp' --any</p> <h3>length2</h3>
<p>This module matches the length of a packet against a specific value or range of values.</p>
<dl> 
<dt>[<b>!</b>] <b>--length</b> <i>length</i>[<b>:</b><i>length</i>]</dt> 
<dd>Match exact length or length range.</dd> 
<dt><b>--layer3</b></dt> 
<dd>Match the layer3 frame size (e.g. IPv4/v6 header plus payload).</dd> 
<dt><b>--layer4</b></dt> 
<dd>Match the layer4 frame size (e.g. TCP/UDP header plus payload).</dd> 
<dt><b>--layer5</b></dt> 
<dd>Match the layer5 frame size (e.g. TCP/UDP payload, often called layer7).</dd>
</dl>
<p>If no --layer* option is given, --layer3 is assumed by default. Note that using --layer5 may not match a packet if it is not one of the recognized types (currently TCP, UDP, UDPLite, ICMP, AH and ESP) or which has no 5th layer.</p> <h3>lscan</h3>
<p>Detects simple low-level scan attempts based upon the packet's contents. (This is different from other implementations, which also try to match the rate of new connections.) Note that an attempt is only discovered after it has been carried out, but this information can be used in conjunction with other rules to block the remote host's future connections. So this match module will match on the (probably) last packet the remote side will send to your machine.</p>
<dl> 
<dt><b>--stealth</b></dt> 
<dd>Match if the packet did not belong to any known TCP connection (Stealth/FIN/XMAS/NULL scan).</dd> 
<dt><b>--synscan</b></dt> 
<dd>Match if the connection was a TCP half-open discovery (SYN scan), i.e. the connection was torn down after the 2nd packet in the 3-way handshake.</dd> 
<dt><b>--cnscan</b></dt> 
<dd>Match if the connection was a TCP full open discovery (connect scan), i.e. the connection was torn down after completion of the 3-way handshake.</dd> 
<dt><b>--grscan</b></dt> 
<dd>Match if data in the connection only flew in the direction of the remote side, e.g. if the connection was terminated after a locally running daemon sent its identification. (E.g. openssh, smtp, ftpd.) This may falsely trigger on warranted single-direction data flows, usually bulk data transfers such as FTP DATA connections or IRC DCC. Grab Scan Detection should only be used on ports where a protocol runs that is guaranteed to do a bidirectional exchange of bytes.</dd> 
<dt><b>--mirai</b></dt> 
<dd>Match if the TCP ISN is equal to the IPv4 destination address; this is used by the devices in the Mirai botnet as a form of TCP SYN scan, so you will have to explicitly specify --syn for the rule.</dd>
</dl>
<p>NOTE: Some clients (Windows XP for example) may do what looks like a SYN scan, so be advised to carefully use xt_lscan in conjunction with blocking rules, as it may lock out your very own internal network.</p> <h3>psd</h3>
<p>Attempt to detect TCP and UDP port scans. This match was derived from Solar Designer's scanlogd.</p>
<dl> 
<dt><b>--psd-weight-threshold</b> <i>threshold</i></dt> 
<dd>Total weight of the latest TCP/UDP packets with different destination ports coming from the same host to be treated as port scan sequence.</dd> 
<dt><b>--psd-delay-threshold</b> <i>delay</i></dt> 
<dd>Delay (in hundredths of second) for the packets with different destination ports coming from the same host to be treated as possible port scan subsequence.</dd> 
<dt><b>--psd-lo-ports-weight</b> <i>weight</i></dt> 
<dd>Weight of the packet with privileged (&lt;=1024) destination port.</dd> 
<dt><b>--psd-hi-ports-weight</b> <i>weight</i></dt> 
<dd>Weight of the packet with non-privileged destination port.</dd>
</dl> <h3>quota2</h3>
<p>The &quot;quota2&quot; implements a named counter which can be increased or decreased on a per-match basis. Available modes are packet counting or byte counting. The value of the counter can be read and reset through procfs, thereby making this match a minimalist accounting tool.</p>
<p>When counting down from the initial quota, the counter will stop at 0 and the match will return false, just like the original &quot;quota&quot; match. In growing (upcounting) mode, it will always return true.</p>
<dl> 
<dt><b>--grow</b></dt> 
<dd>Count upwards instead of downwards.</dd> 
<dt><b>--no-change</b></dt> 
<dd>Makes it so the counter or quota amount is never changed by packets matching this rule. This is only really useful in &quot;quota&quot; mode, as it will allow you to use complex prerouting rules in association with the quota system, without counting a packet twice.</dd> 
<dt><b>--name</b> <i>name</i></dt> 
<dd>Assign the counter a specific name. This option must be present, as an empty name is not allowed. Names starting with a dot or names containing a slash are prohibited.</dd> 
<dt>[<b>!</b>] <b>--quota</b> <i>iq</i></dt> 
<dd>Specify the initial quota for this counter. If the counter already exists, it is not reset. An &quot;!&quot; may be used to invert the result of the match. The negation has no effect when <b>--grow</b> is used.</dd> 
<dt><b>--packets</b></dt> 
<dd>Count packets instead of bytes that passed the quota2 match.</dd>
</dl>
<p>Because counters in quota2 can be shared, you can combine them for various purposes, for example, a bytebucket filter that only lets as much traffic go out as has come in:</p>
<p>-A INPUT -p tcp --dport 6881 -m quota --name bt --grow; -A OUTPUT -p tcp --sport 6881 -m quota --name bt;</p> <h3>pknock</h3>
<p>Pknock match implements so-called &quot;port knocking&quot;, a stealthy system for network authentication: a client sends packets to selected ports in a specific sequence (= simple mode, see example 1 below), or a HMAC payload to a single port (= complex mode, see example 2 below), to a target machine that has pknock rule(s) installed. The target machine then decides whether to unblock or block (again) the pknock-protected port(s). This can be used, for instance, to avoid brute force attacks on ssh or ftp services.</p>
<p>Example prerequisites:</p>
<dl> 
 
<dd>modprobe cn</dd> 
 
<dd>modprobe xt_pknock</dd>
</dl>
<p>Example 1 (TCP mode, manual closing of opened port not possible):</p>
<dl> 
 
<dd>iptables -P INPUT DROP</dd> 
 
<dd>iptables -A INPUT -p tcp -m pknock --knockports 4002,4001,4004 --strict --name SSH --time 10 --autoclose 60 --dport 22 -j ACCEPT</dd>
</dl>
<p>The rule will allow tcp port 22 for the attempting IP address after the successful reception of TCP SYN packets to ports 4002, 4001 and 4004, in this order (a.k.a. port-knocking). Port numbers in the connect sequence must follow the exact specification, no other ports may be &quot;knocked&quot; in between. The rule is named '<b>SSH</b>' — a file of the same name for tracking port knocking states will be created in <b>/proc/net/xt_pknock</b> . Successive port knocks must occur with delay of at most 10 seconds. Port 22 (from the example) will be automatiaclly dropped after 60 minutes after it was previously allowed.</p>
<p>Example 2 (UDP mode — non-replayable and non-spoofable, manual closing of opened port possible, secure, also called &quot;SPA&quot; = Secure Port Authorization):</p>
<dl> 
 
<dd>iptables -A INPUT -p udp -m pknock --knockports 4000 --name FTP --opensecret foo --closesecret bar --autoclose 240 -j DROP</dd> 
 
<dd>iptables -A INPUT -p tcp -m pknock --checkip --name FTP --dport 21 -j ACCEPT</dd>
</dl>
<p>The first rule will create an &quot;ALLOWED&quot; record in /proc/net/xt_pknock/FTP after the successful reception of an UDP packet to port 4000. The packet payload must be constructed as a HMAC256 using &quot;foo&quot; as a key. The HMAC content is the particular client's IP address as a 32-bit network byteorder quantity, plus the number of minutes since the Unix epoch, also as a 32-bit value. (This is known as Simple Packet Authorization, also called &quot;SPA&quot;.) In such case, any subsequent attempt to connect to port 21 from the client's IP address will cause such packets to be accepted in the second rule.</p>
<p>Similarly, upon reception of an UDP packet constructed the same way, but with the key &quot;bar&quot;, the first rule will remove a previously installed &quot;ALLOWED&quot; state record from /proc/net/xt_pknock/FTP, which means that the second rule will stop matching for subsequent connection attempts to port 21. In case no close-secret packet is received within 4 hours, the first rule will remove &quot;ALLOWED&quot; record from /proc/net/xt_pknock/FTP itself.</p>
<p>Things worth noting:</p>
<p><b>General</b>:</p>
<p>Specifying <b>--autoclose 0</b> means that no automatic close will be performed at all.</p>
<p>xt_pknock is capable of sending information about successful matches via a netlink socket to userspace, should you need to implement your own way of receiving and handling portknock notifications.</p>
<p><b>TCP mode</b>:</p>
<p>This mode is not immune against eavesdropping, spoofing and replaying of the port knock sequence by someone else (but its use may still be sufficient for scenarios where these factors are not necessarily this important, such as bare shielding of the SSH port from brute-force attacks). However, if you need these features, you should use UDP mode.</p>
<p>It is always wise to specify three or more ports that are not monotonically increasing or decreasing with a small stepsize (e.g. 1024,1025,1026) to avoid accidentally triggering the rule by a portscan.</p>
<p>Specifying the inter-knock timeout with <b>--time</b> is mandatory in TCP mode, to avoid permanent denial of services by clogging up the peer knock-state tracking table that xt_pknock internally keeps, should there be a DDoS on the first-in-row knock port from more hostile IP addresses than what the actual size of this table is (defaults to 16, can be changed via the &quot;peer_hasht_ents&quot; module parameter). It is also wise to use as short a time as possible (1 second) for <b>--time</b> for this very reason. You may also consider increasing the size of the peer knock-state tracking table. Using <b>--strict</b> also helps, as it requires the knock sequence to be exact. This means that if the hostile client sends more knocks to the same port, xt_pknock will mark such attempt as failed knock sequence and will forget it immediately. To completely thwart this kind of DDoS, knock-ports would need to have an additional rate-limit protection. Or you may consider using UDP mode.</p>
<p><b>UDP mode</b>:</p>
<p>This mode is immune against eavesdropping, replaying and spoofing attacks. It is also immune against DDoS attack on the knockport.</p>
<p>For this mode to work, the clock difference on the client and on the server must be below 1 minute. Synchronizing time on both ends by means of NTP or rdate is strongly suggested.</p>
<p>There is a rate limiter built into xt_pknock which blocks any subsequent open attempt in UDP mode should the request arrive within less than one minute since the first successful open. This is intentional; it thwarts eventual spoofing attacks.</p>
<p>Because the payload value of an UDP knock packet is influenced by client's IP address, UDP mode cannot be used across NAT.</p>
<p>For sending UDP &quot;SPA&quot; packets, you may use either <b>knock.sh</b> or <b>knock-orig.sh</b>. These may be found in doc/pknock/util.</p> <h2>See also</h2>
<p><b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8), <b><a href="/docs/linux/man/8-ip6tables/">ip6tables</a></b>(8), <b><a href="/docs/linux/man/8-iptables-extensions/">iptables-extensions</a></b>(8), <b>iptaccount</b>(8)</p>
<p>For developers, the book &quot;Writing Netfilter modules&quot; at https://inai.de/documents/Netfilter_Modules.pdf provides detailed information on how to write such modules/extensions.</p>
