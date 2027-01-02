---
title: "fireqos-params-match(5)"
name: "fireqos-params-match"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fireqos-params-match/"
description: "fireqos-params-match – optional match parameters"
---

<p>fireqos-params-match – optional match parameters</p> <h2>SYNOPSIS</h2>
<p>at { root | name }</p><p>class name</p><p>syn|syns</p><p>ack|acks</p><p>{ proto|protocol protocol [,protocol...] } |tcp|udp|icmp|gre|ipv6</p><p>{ tos | priority } tosid [,tosid...]</p><p>{ DSCP } classname [,classname...]</p><p>mark mark [,mark...]</p><p>connmark mark [,mark...]</p><p>rawmark mark [,mark...]</p><p>custommark name mark [,mark...]</p><p>{ port | ports } port[:range] [ ,port[:range]... ]</p><p>{ sport | sports } port[:range] [ ,port[:range]... ]</p><p>{ dport | dports } port[:range] [ ,port[:range]... ]</p><p>{ ip | net | host } net [,net...]</p><p>src net [,net...]</p><p>dst net [,net...]</p><p>{ srcmac | smac } mac</p><p>{ dstmac | dmac } mac</p><p>prio id</p><p>input</p><p>output</p><p>custom `custom tc parameters'</p><p>estimator interval decay</p><p>police police</p><p>insidegre</p><h2>DESCRIPTION</h2>
<p>These options apply to match statements.</p> <h3>input, output</h3>
<p>On bidirectional interfaces, input and output will check the current direction of the interface. If the match is input but the interface is output the match will be reversed. The same will happen if output is given at the match and the interface is input.</p>
<p>The parameters that are reversed are:</p>
<dl> 
<dt>•</dt> 
<dd>src and dst</dd> 
<dt>•</dt> 
<dd>sport and dport</dd> 
<dt>•</dt> 
<dd>srcmac and dstmac</dd>
</dl>
<p>This allows a definition like this:</p>
<dl> 
 
<dd> <pre>  interface dsl0 world bidirectional ...
    class surfing ...
      match input sport 0:1023
    </pre> </dd>
</dl>
<p>The above will match sport 0:1023 at the input interface, and will automatically reverse it to match dport 0:1023 at the output interface.</p> <h3>at</h3>
<p>By default a match is attached to the parent of its parent class. For example, if its parent is a class directly under the interface, then the match is attached to the interface and is compared against all traffic of the interface. For nested classes, a match of a leaf, is attached to the parent class and is compared against all traffic of this parent class.</p>
<p>With the at parameter, a match can be attached any class. The <i>name</i> parameter should be a class name. The name root attaches the match to the interface.</p> <h3>class</h3>
<p>Defines the <i>name</i> of the class that will get the packets matched by this match.</p>
<p>By default it is the name of the class the match statement appears under.</p> <p><i>Note</i></p>
<p>There is also a class definition for traffic, see fireqos-class(5).</p> <h3>syn, syns</h3>
<p>Match TCP SYN packets. Note that the tcp parameter must be specified.</p>
<p>If the same match statement includes more protocols than TCP, then this match will work for the TCP packets (it will be silently ignored for all other protocols).</p>
<p>For example, syn is ignored when generating the UDP filter in the below:</p>
<dl> 
 
<dd> <pre>match tcp syn
match proto tcp,udp syn
    </pre> </dd>
</dl> <h3>ack, acks</h3>
<p>Same as syn, but matching small TCP packets with the ACK bit set.</p> <h3>proto, protocol, tcp, udp, icmp, gre, ipv6</h3>
<p>Match the <i>protocol</i> in the IP header.</p> <h3>tos, priority</h3>
<p>Match to TOS field of ipv4 or the priority field of ipv6. The <i>tosid</i> can be a value/mask in any format <a href="/docs/linux/man/8-tc/">tc</a>(8) accepts, or one of the following:</p>
<dl> 
<dt>•</dt> 
<dd>min-delay, minimize-delay, minimum-delay, low-delay, interactive</dd> 
<dt>•</dt> 
<dd>maximize-throughput, maximum-throughput, max-throughput, high-throughput, bulk</dd> 
<dt>•</dt> 
<dd>maximize-reliability, maximum-reliability, max-reliability, reliable</dd> 
<dt>•</dt> 
<dd>min-cost, minimize-cost, minimum-cost, low-cost, cheap, normal-service, normal</dd>
</dl> <p><i>Note</i></p>
<p>There is also a class parameter called priority, see fireqos-params-class(5).</p> <h3>dscp</h3>
<p>Match to DSCP value in IP TOS header field. The <i>classname</i> has to be one of the following values:</p>
<dl> 
<dt>•</dt> 
<dd>CS1, CS2, CS3, CS4, CS5, CS6, CS7</dd> 
<dt>•</dt> 
<dd>AF11, AF12, AF13</dd> 
<dt>•</dt> 
<dd>AF21, AF22, AF23</dd> 
<dt>•</dt> 
<dd>AF31, AF32, AF33</dd> 
<dt>•</dt> 
<dd>AF41, AF42, AF43</dd> 
<dt>•</dt> 
<dd>EF</dd>
</dl> <p><i>Note</i></p>
<p>tc-filter only supports ToS parameters. That is why a lookaside table is configured within fireqos code to translate the DSCP value to their matching TOS value. See RFC2474 for more information.</p> <h3>mark, connmark, custommark, rawmark</h3>
<p>Match an <a href="/docs/linux/man/8-iptables/">iptables</a>(8) MARK. This works the same way it works for FireHOL. FireHOL and FireQOS share the same marks and their masks.</p>
<p>Matching <a href="/docs/linux/man/8-iptables/">iptables</a>(8) MARKs do not work on input interfaces. You can use them only on output. The IFB devices that are used for shaping inbound traffic do not have any iptables hooks to allow matching MARKs. If you try it, FireQOS will attempt to do it, but currently you will get an error from the <a href="/docs/linux/man/8-tc/">tc</a>(8) command executed or they will be silently ignored by it.</p>
<p>On some Linux distributions (e.g. OpenWRT) there is a module called act_commark that will enable this feature. Set this within your fireqos.conf to enable it:</p>
<dl> 
 
<dd> <pre>FIREQOS_CONNMARK_RESTORE=&quot;act_connmark&quot;
    </pre> </dd>
</dl>
<p>Also note that matching marks requires a suitably configured kernel (with CONFIG_CLS_U32_MARK=y). There is no error if the kernel is not configured correctly; it just silently drops the rules. For details see <a href="https://github.com/firehol/firehol/issues/231">this error report</a>.</p> <h3>ports, sports, dports</h3>
<p>Match ports of the IP header. ports will create rules for matching source and destination ports (separate rules for each). dports matches destination ports, sports matches source ports.</p> <h3>ip, net, host, src, dst</h3>
<p>Match IPs of the IP header. ip, net and host will create rules for matching source and destination IPs (separate rules for each). src matches source IPs and dst destination IPs.</p> <p><b>Note</b></p>
<p>If the class these matches appear in are IPv4, then only IPv4 IPs can be used. To override use match6 ... src/dst *IPV6_IP*</p>
<p>Similarly, if the class is IPv6, then only IPv6 IPs can be used. To override use match4 ... src/dst *IPV4_IP*.</p> <p>You can mix IPv4 and IPv6 in any way you like. FireQOS supports inheritance, to figure out for each statement which is the default. For example:</p>
<dl> 
 
<dd> <pre>interface46 eth0 lan output rate 1Gbit # ipv4 and ipv6 enabled
  class voip # ipv4 and ipv6 class, as interface is both
    match udp port 53 # ipv4 and ipv6 rule, as class is both
    match4 src 192.0.2.1 # ipv4 only rule
    match6 src 2001:db8::1 # ipv6 only rule
  class4 realtime # ipv4 only class
    match src 198.51.100.1 # ipv4 only rule, as class is ipv4-only
  class6 servers # ipv6 only class
        match src 2001:db8::2 # ipv6 only rule, as class is ipv6-only
    </pre> </dd>
</dl>
<p>To convert an IPv4 interface to IPv6, just replace interface with interface6. All the rules in that interface, will automatically inherit the new protocol. Of course, if you use IP addresses for matching packets, make sure they are IPv6 IPs too.</p> <h3>prio (match)</h3> <p><i>Note</i></p>
<p>There is also a class parameter called prio, see fireqos-params-class(5).</p> <p>All match statements are attached to the interface. They forward traffic to their class, but they are actually executed for all packets that are leaving the interface (note: input matches are actually output matches on an IFB device).</p>
<p>By default, the priority they are executed, is the priority they appear in the configuration file, i.e. the first match of the first class is executed first, then the rest matches of the first class in the sequence they appear, then the matches of the second class, etc.</p>
<p>It is sometimes necessary to control the order of matches. For example, when you want host 192.0.2.1 to be assigned the first class, except port tcp/1234 which should be assigned the second class. The following will <i>not</i> work:</p>
<dl> 
 
<dd> <pre>interface eth0 lan output rate 1Gbit
  class high
    match host 192.0.2.1
  class low
    match host 192.0.2.1 port 1234 # Will never match
    </pre> </dd>
</dl>
<p>In this case, the first match is assigned priority 10 and the second priority 20. The second match will never match anything, since all traffic for the host is already matched by the first one.</p>
<p>Setting an explicit priority allows you to change the order in which the matches are executed. FireQOS gives priority 10 to the first match of every interface, 20 to the second match, 30 to the third match, etc. So the default is 10 x the sequence number. You can set prio to overwrite this number.</p>
<p>To force executing the second match before the first, just set a lower priority for it. For example, this will cause the desired behaviour:</p>
<dl> 
 
<dd> <pre>interface eth0 lan output rate 1Gbit
  class high
    match host 192.0.2.1
  class low
    match host 192.0.2.1 port 1234 prio 1 # Matches before host-only
    </pre> </dd>
</dl> <h3>insidegre</h3>
<p>By specifying keyword insidegre a GRE (Generic Routing Encapsulation) packet can be matched on the encapsulated IP packet header information.</p>
<p>insidegre is available for the following matches:</p>
<dl> 
<dt>•</dt> 
<dd>src</dd> 
<dt>•</dt> 
<dd>dst</dd> 
<dt>•</dt> 
<dd>protocol</dd> 
<dt>•</dt> 
<dd>port</dd> 
<dt>•</dt> 
<dd>tos</dd> 
<dt>•</dt> 
<dd>dscp</dd> 
 
<dd> <pre>  interface eth0 world ...
    class surfing commit 128kbit ceil 1024kbit prio 7
      match src 10.1.128.230 dst 8.8.8.8 insidegre
      match protocol ospf insidegre
      match port 25 insidegre
      match tos 3 insidegre
      match dscp ef insidegre
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>fireqos(1) - FireQOS program</dd> 
<dt>•</dt> 
<dd>fireqos.conf(5) - FireQOS configuration file</dd> 
<dt>•</dt> 
<dd>fireqos-match(5) - QOS traffic match</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/fireqos-manual.pdf">FireQOS Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireQOS Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
