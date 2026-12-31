---
title: "shorewall6-tcclasses(5)"
name: "shorewall6-tcclasses"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-tcclasses/"
description: "tcclasses – Shorewall file to define HTB and HFSC classes"
---

<p>tcclasses – Shorewall file to define HTB and HFSC classes</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/tcclasses</code></pre><h2>DESCRIPTION</h2>
<p>A note on the <i>rate</i>/bandwidth definitions used in this file:</p>

<p>•don't use a space between the integer value and the unit: 30kbit is valid while 30 kbit is NOT.</p>

<p>•you can use one of the following units:</p><p><b>kpbs</b></p>
<p>Kilobytes per second.</p>
<p><b>mbps</b></p>
<p>Megabytes per second.</p>
<p><b>kbit</b></p>
<p>Kilobits per second.</p>
<p><b>mbit</b></p>
<p>Megabits per second.</p>
<p><b>bps</b> or <b>number</b></p>
<p>Bytes per second.</p> 
<p>•if you want the values to be calculated for you depending on the output bandwidth setting defined for an interface in tcdevices, you can use expressions like the following:</p><p>full/3</p>
<p>causes the bandwidth to be calculated as 1/3 of the full outgoing speed that is defined.</p>
<p>full*9/10</p>
<p>will set this bandwidth to 9/10 of the full bandwidth</p>
<p>Note that in a sub-class (a class that has a specified parent class), full refers to the RATE or CEIL of the parent class rather than to the OUT-BANDWIDTH of the device.</p>
<p>DO NOT add a unit to the rate if it is calculated !</p> <p>The columns in the file are as follows.</p>
<p><b>INTERFACE</b> - <i>interface</i>[[:<i>parent</i>]:<i>class</i>]</p>
<p>Name of <i>interface</i>.</p><p>You may specify the interface number rather than the interface name. If the <b>classify</b> option is given for the interface in <b>shorewall-tcdevices</b>[1](5), then you must also specify an interface class (an integer that must be unique within classes associated with this interface). If the classify option is not given, you may still specify a <i>class</i> or you may have Shorewall generate a class number from the MARK value. Interface numbers and class numbers are always assumed to be specified in hex and class number 1 is reserved as the root class of the queuing discipline.</p>
<p>You may NOT specify wildcards here, e.g. if you have multiple ppp interfaces, you need to put them all in here!</p>
<p>Please note that you can only use interface names in here that have a bandwidth defined in the <b>shorewall-tcdevices</b>[1](5) file.</p>
<p>Normally, all classes defined here are sub-classes of a root class that is implicitly defined from the entry in <b>shorewall-tcdevices</b>[1](5). You can establish a class hierarchy by specifying a <i>parent</i> class -- the number of a class that you have previously defined. The sub-class may borrow unused bandwidth from its parent.</p> <p><b>MARK</b> - {-|<i>value</i>[:<i>priority</i>]}</p>
<p>The mark <i>value</i> which is an integer in the range 1-255. You set mark values in the <b>shorewall-mangle</b>[2](5) file, marking the traffic you want to fit in the classes defined in here. You can use the same marks for different interfaces.</p><p>The <i>priority</i>, if specified, is an integer in the range 1-65535 and determines the relative order in which the tc mark classification filter for this class is to be applied to packets being sent on the <i>interface</i>. Filters are applied in ascending numerical order. If not supplied, the value is derived from the class priority (PRIORITY column value below): (<i>class priority</i> &lt;&lt; 8) | 20.</p> <p><b>RATE</b> - {-|<i>rate</i>[:<i>dmax</i>[:<i>umax</i>]]}</p>
<p>The minimum bandwidth this class should get, when the traffic load rises. If the sum of the rates in this column exceeds the INTERFACE's OUT-BANDWIDTH, then the OUT-BANDWIDTH limit may not be honored. Similarly, if the sum of the rates of sub-classes of a class exceed the CEIL of the parent class, things don't work well.</p><p>When using the HFSC queuing discipline, this column specify the real-time (RT) service curve. leaf classes may specify <i>dmax</i>, the maximum delay in milliseconds that the first queued packet for this class should experience. May be expressed as an integer, optionally followed by 'ms' with no intervening white-space (e.g., 10ms).</p>
<p>HFSC leaf classes may also specify <i>umax</i>, the largest packet expected in this class. May be expressed as an integer. The unit of measure is <i>bytes</i> and the integer may be optionally followed by 'b' with no intervening white-space (e.g., 800b). <i>umax</i> may only be given if <i>dmax</i> is also given.</p>
<p>Beginning with Shorewall 4.5.6, HFSC classes may omit this column (e.g, '-' in the column), provided that an <i>lsrate</i> is specified (see CEIL below). These rates are used to arbitrate between classes of the same priority.</p> <p><b>CEIL</b> - [<i>lsrate</i>:]<i>rate</i></p>
<p>The maximum bandwidth this class is allowed to use when the link is idle. Useful if you have traffic which can get full speed when more needed services (e.g. ssh) are not used.</p><p>You can use the value <b>full</b> in here for setting the maximum bandwidth to the RATE of the parent class, or the OUT-BANDWIDTH of the device if there is no parent class.</p>
<p>Beginning with Shorewall 4.5.6, you can also specify an <i>lsrate</i> (link sharing rate).</p> <p><b>PRIORITY</b> - <i>priority</i></p>
<p>For HTB: The <i>priority</i> in which classes will be serviced by the packet shaping scheduler and also the priority in which bandwidth in excess of the rate will be given to each class.</p><p>Higher priority classes will experience less delay since they are serviced first. Priority values are serviced in ascending order (e.g. 0 is higher priority than 1).</p>
<p>Classes may be set to the same priority, in which case they will be serviced as equals. For both HTB and HFSC, the <i>priority</i> is used to calculate the priority of following Shorewall-generated classification filters that refer to the class:</p>

<p>•Packet MARK</p>

<p>•<b>tcp-ack</b> and the <b>tos</b> options (see below)</p>
<p>The rules for classes with lower numeric priorities will appear before those with higher numeric priorities.</p>
<p>Beginning with Shorewall 4.5.8, the PRIORITY may be omitted from an HFSC class if you do not use the MARK column or the <b>tcp-ack</b> or <b>tos</b> options. If you use any of those features and omit the PRIORITY, then you must specify a <i>priority</i> along with the MARK or option.</p> <p><b>OPTIONS</b> (Optional) - [<i>option</i>[<b>,</b><i>option</i>]...]</p>
<p>A comma-separated list of options including the following:</p><p><b>default</b></p>
<p>This is the default class for that interface where all traffic should go, that is not classified otherwise.</p>

<p><br/>
<b>Note</b>
<br/>
You must define <b>default</b> for exactly one class per interface.</p> <p><b>tos=0x</b><i>value</i>[/0x<i>mask</i>][:<i>priority</i>] (mask defaults to 0xff)</p>
<p>This lets you define a classifier for the given <i>value</i>/<i>mask</i> combination of the IP packet's TOS/Precedence/DiffSrv octet (aka the TOS byte).</p><p>Beginning with Shorewall 4.5.8, the <i>value/mask</i> may be followed by a colon (&quot;:&quot;) and a <i>priority</i>. This priority determines the order in which filter rules are processed during packet classification. If not specified, the value (<i>class priority</i> &lt;&lt; 8) | 15) is used.</p> <p><b>tos-</b><i>tosname</i>[:<i>priority</i>]</p>
<p>Aliases for the following TOS octet value and mask encodings. TOS encodings of the &quot;TOS byte&quot; have been deprecated in favor of diffserve classes, but programs like ssh, rlogin, and ftp still use them.</p><p>Beginning with Shorewall 4.5.8, the <i>tos-name</i> may be followed by a colon (&quot;:&quot;) and a <i>priority</i>. This priority determines the order in which filter rules are processed during packet classification. If not specified, the value (<i>class priority</i> &lt;&lt; 8) | 15) is used.</p>
 <pre>        <b>tos-minimize-delay</b>       0x10/0x10
        <b>tos-maximize-throughput</b>  0x08/0x08
        <b>tos-maximize-reliability</b> 0x04/0x04
        <b>tos-minimize-cost</b>        0x02/0x02
        <b>tos-normal-service</b>       0x00/0x1e</pre> 
<p><br/>
<b>Note</b>
<br/>
Each of these options is only valid for ONE class per interface.</p> <p><b>tcp-ack[:</b><b></b><i>priority</i><b>]</b></p>
<p>If defined, causes a tc filter to be created that puts all tcp ack packets on that interface that have a size of &lt;=64 Bytes to go in this class. This is useful for speeding up downloads. Please note that the size of the ack packets is limited to 64 bytes because we want only packets WITHOUT payload to match.</p><p>Beginning with Shorewall 4.5.8, the <b>tcp-ack</b> may be followed by a colon (&quot;:&quot;) and a <i>priority</i>. This priority determines the order in which filter rules are processed during packet classification. If not specified, the value (<i>class priority</i> &lt;&lt; 8) | 10) is used.</p>

<p><br/>
<b>Note</b>
<br/>
This option is only valid for ONE class per interface.</p> <p><b>occurs</b>=<i>number</i></p>
<p>Typically used with an IPMARK entry in tcrules. Causes the rule to be replicated for a total of <i>number</i> rules. Each rule has a successively class number and mark value.</p><p>When 'occurs' is used:</p>

<p>•The associated device may not have the 'classify' option.</p>

<p>•The class may not be the default class.</p>

<p>•The class may not have any 'tos=' options (including 'tcp-ack').</p>

<p>•The class should not specify a MARK value. If one is specified, it will be ignored with a warning message.</p>
<p>The 'RATE' and 'CEIL' parameters apply to each instance of the class. So the total RATE represented by an entry with 'occurs' will be the listed RATE multiplied by <i>number</i>. For additional information, see <b>shorewall-tcrules</b>[3] (5).</p> <p>flow=<i>keys</i></p>
<p>Shorewall attaches an SFQ queuing discipline to each leaf HTB class. SFQ ensures that each flow gets equal access to the interface. The default definition of a flow corresponds roughly to a Netfilter connection. So if one internal system is running BitTorrent, for example, it can have lots of 'flows' and can thus take up a larger share of the bandwidth than a system having only a single active connection. The <b>flow</b> classifier (module cls_flow) works around this by letting you define what a 'flow' is. The classifier must be used carefully or it can block off all traffic on an interface! The flow option can be specified for an HTB leaf class (one that has no sub-classes). We recommend that you use the following:</p><p>Shaping internet-bound traffic:
<br/> flow=nfct-src</p>
<p>Shaping traffic bound for your local net:
<br/> flow=dst</p><p>These will cause a 'flow' to consists of the traffic to/from each internal system.</p><p>When more than one key is give, they must be enclosed in parenthesis and separated by commas.</p>
<p>To see a list of the possible flow keys, run this command: <b>tc filter add flow help</b> Those that begin with &quot;nfct-&quot; are Netfilter connection tracking fields. As shown above, we recommend flow=nfct-src; that means that we want to use the source IP address <i>before NAT</i> as the key.</p> <p>pfifo</p>
<p>When specified for a leaf class, the pfifo queuing discipline is applied to the class rather than the sfq queuing discipline.</p>
<p>limit=<i>number</i></p>
<p>Added in Shorewall 4.4.3. When specified for a leaf class, determines the maximum number of packets that may be queued within the class. The <i>number</i> must be &gt; 2 and &lt;=128. If not specified, the value 127 is assumed.</p>
<p>red=(<i>redoption</i>=<i>value</i>, ...)</p>
<p>Added in Shorewall 4.5.6. When specified on a leaf class, causes the class to use the RED (Random Early Detection) queuing discipline rather than SFQ. See tc-red (8) for additional information.</p><p>Allowable <i>redoptions</i> are:</p>
<p>min <i>min</i></p>
<p>Average queue size at which marking becomes a possibility.</p>
<p>max <i>max</i></p>
<p>At this average queue size, the marking probability is maximal. Must be at least twice <i>min</i> to prevent synchronous retransmits, higher for low <i>min</i>.</p>
<p>probability <i>probability</i></p>
<p>Maximum probability for marking, specified as a floating point number from 0.0 to 1.0. Suggested values are 0.01 or 0.02 (1 or 2%, respectively).</p>
<p>limit <i>limit</i></p>
<p>Hard limit on the real (not average) queue size in bytes. Further packets are dropped. Should be set higher than <i>max</i>+<i>burst</i>. It is advised to set this a few times higher than <i>max</i>. Shorewall requires that <i>limit</i> be at least twice <i>min</i>.</p>
<p>burst <i>burst</i></p>
<p>Used for determining how fast the average queue size is influenced by the real queue size. Larger values make the calculation more sluggish, allowing longer bursts of traffic before marking starts. Real life experiments support the following guide‐line: (<i>min</i>+<i>min</i>+<i>max</i>)/(3*<i>avpkt</i>).</p>
<p>avpkt <i>avpkt</i></p>
<p>Optional. Specified in bytes. Used with burst to determine the time constant for average queue size calculations. 1000 is a good value and is the Shorewall default.</p>
<p>bandwidth <i>bandwidth</i></p>
<p>Optional. This rate is used for calculating the average queue size after some idle time. Should be set to the bandwidth of your interface. Does not mean that RED will shape for you!</p>
<p>ecn</p>
<p>RED can either 'mark' or 'drop'. Explicit Congestion Notification allows RED to notify remote hosts that their rate exceeds the amount of bandwidth available. Non-ECN capable hosts can only be notified by dropping a packet. If this parameter is specified, packets which indicate that their hosts honor ECN will only be marked and not dropped, unless the queue size hits <i>limit</i> bytes. Recommended.</p> <p>fq_codel[=(<i>codeloption</i>=<i>value</i>, ...)]</p>
<p>Added in Shorewall 4.5.12. When specified for a leaf class, causes the class to use the FQ_CODEL (Fair-queuing Controlled Delay) queuing discipline rather than SFQ. See tc-fq_codel (8) for additional information.</p><p>Allowable <i>codeloptions</i> are:</p>
<p>limit</p>
<p>hard limit on the real queue size. When this limit is reached, incoming packets are dropped. If the value is lowered, packets are dropped so that the new limit is met. Default is 1000 packets.</p>
<p>flows</p>
<p>is the number of flows into which the incoming packets are classified. Due to the stochastic nature of hashing, multiple flows may end up being hashed into the same slot. Newer flows have priority over older ones. This parameter can be set only at load time since memory has to be allocated for the hash table. Default value is 1024.</p>
<p>target</p>
<p>is the acceptable minimum standing/persistent queue delay. This minimum delay is identified by tracking the local minimum queue delay that packets experience. Default and recommended value is 5ms.</p>
<p>interval</p>
<p>is used to ensure that the measured minimum delay does not become too stale. The minimum delay must be experienced in the last epoch of length interval. It should be set on the order of the worst-case RTT through the bottleneck to give endpoints sufficient time to react. Default value is 100ms.</p>
<p>quantum</p>
<p>is the number of bytes used as 'deficit' in the fair queuing algorithm. Default is set to 1514 bytes which corresponds to the Ethernet MTU plus the hardware header length of 14 bytes.</p>
<p>ecn | noecn</p>
<p>can be used to mark packets instead of dropping them. If ecn has been enabled, noecn can be used to turn it off and vice-versa. By default, ecn is enabled.</p> <h2>EXAMPLES</h2>
<p>Example 1:</p>
<p>Suppose you are using PPP over Ethernet (DSL) and ppp0 is the interface for this. You have 4 classes here, the first you can use for voice over IP traffic, the second interactive traffic (e.g. ssh/telnet but not scp), the third will be for all unclassified traffic, and the forth is for low priority traffic (e.g. peer-to-peer).</p><p>The voice traffic in the first class will be guaranteed a minimum of 100kbps and always be serviced first (because of the low priority number, giving less delay) and will be granted excess bandwidth (up to 180kbps, the class ceiling) first, before any other traffic. A single VoIP stream, depending upon codecs, after encapsulation, can take up to 80kbps on a PPPoE/DSL link, so we pad a little bit just in case. (TOS byte values 0xb8 and 0x68 are DiffServ classes EF and AFF3-1 respectively and are often used by VOIP devices).</p>
<p>Interactive traffic (tos-minimum-delay) and TCP acks (and ICMP echo traffic if you use the example in tcrules) and any packet with a mark of 2 will be guaranteed 1/4 of the link bandwidth, and may extend up to full speed of the link.</p>
<p>Unclassified traffic and packets marked as 3 will be guaranteed 1/4th of the link bandwidth, and may extend to the full speed of the link.</p>
<p>Packets marked with 4 will be treated as low priority packets. (The tcrules example marks p2p traffic as such.) If the link is congested, they're only guaranteed 1/8th of the speed, and even if the link is empty, can only expand to 80% of link bandwidth just as a precaution in case there are upstream queues we didn't account for. This is the last class to get additional bandwidth and the last to get serviced by the scheduler because of the low priority.</p>
 <pre>        #INTERFACE  MARK  RATE    CEIL      PRIORITY    OPTIONS
        ppp0        1     100kbit 180kbit   1           tos=0x68/0xfc,tos=0xb8/0xfc
        ppp0        2     full/4  full      2           tcp-ack,tos-minimize-delay
        ppp0        3     full/4  full      3           default
        ppp0        4     full/8  full*8/10 4</pre> <h2>FILES</h2>
<p>/etc/shorewall/tcclasses</p>
<p>/etc/shorewall6/tcclasses</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/traffic_shaping.htm</b>[4]</p>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[5]</p>
<p><a href="/docs/linux/man/7-tc-hfsc/">tc-hfsc</a>(7)</p>
<p><a href="/docs/linux/man/8-tc-red/">tc-red</a>(8)</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall-tcdevices</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tcdevices.html</p>
<dl> 
<dt> 2.</dt> 
<dd>shorewall-mangle</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-mangle.html</p>
<dl> 
<dt> 3.</dt> 
<dd>shorewall-tcrules</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tcrules.html</p>
<dl> 
<dt> 4.</dt> 
<dd>https://shorewall.org/traffic_shaping.htm</dd>
</dl>
<p>https://shorewall.org/traffic_shaping.htm</p>
<dl> 
<dt> 5.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
