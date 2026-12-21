---
title: "tc(8)"
name: "tc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc/"
description: "tc – show / manipulate traffic control settings"
---

<p>tc – show / manipulate traffic control settings</p> <h2>SYNOPSIS</h2>
<p>tc [ OPTIONS ] qdisc [ add | change | replace | link | delete ] dev DEV [ parent qdisc-id | root ] [ handle qdisc-id ] [ ingress_block BLOCK_INDEX ] [ egress_block BLOCK_INDEX ] qdisc [ qdisc specific parameters ]</p><p>tc [ OPTIONS ] class [ add | change | replace | delete | show ] dev DEV parent qdisc-id [ classid class-id ] qdisc [ qdisc specific parameters ]</p><p>tc [ OPTIONS ] filter [ add | change | replace | delete | get ] dev DEV [ parent qdisc-id | root ] [ handle filter-id ] protocol protocol prio priority filtertype [ filtertype specific parameters ] flowid flow-id</p><p>tc [ OPTIONS ] filter [ add | change | replace | delete | get ] block BLOCK_INDEX [ handle filter-id ] protocol protocol prio priority filtertype [ filtertype specific parameters ] flowid flow-id</p><p>tc [ OPTIONS ] chain [ add | delete | get ] dev DEV [ parent qdisc-id | root ] filtertype [ filtertype specific parameters ]</p><p>tc [ OPTIONS ] chain [ add | delete | get ] block BLOCK_INDEX filtertype [ filtertype specific parameters ]</p><p>tc [ OPTIONS ] [ FORMAT ] qdisc { show | list } [ dev DEV ] [ root | ingress | handle QHANDLE | parent CLASSID ] [ invisible ]</p><p>tc [ OPTIONS ] [ FORMAT ] class show dev DEV</p><p>tc [ OPTIONS ] filter show dev DEV</p><p>tc [ OPTIONS ] filter show block BLOCK_INDEX</p><p>tc [ OPTIONS ] chain show dev DEV</p><p>tc [ OPTIONS ] chain show block BLOCK_INDEX</p><p>tc [ OPTIONS ] monitor [ file FILENAME ]</p><p>OPTIONS := { [ -force ] -b[atch] [ filename ] | [ -n[etns] name ] | [ -N[umeric] ] | [ -nm | -nam[es] ] | [ { -cf | -c[onf] } [ filename ] ] [ -t[imestamp] ] | [ -t[short] | [ -o[neline] ] | [ -echo ] }</p><p>FORMAT := { -s[tatistics] | -d[etails] | -r[aw] | -i[ec] | -g[raph] | -j[son] | -p[retty] | -col[or] }</p><h2>DESCRIPTION</h2>
<p><b>Tc</b> is used to configure Traffic Control in the Linux kernel. Traffic Control consists of the following:</p>

<dl> 
<dt>SHAPING</dt> 
<dd>When traffic is shaped, its rate of transmission is under control. Shaping may be more than lowering the available bandwidth - it is also used to smooth out bursts in traffic for better network behaviour. Shaping occurs on egress.  </dd> 
<dt>SCHEDULING</dt> 
<dd>By scheduling the transmission of packets it is possible to improve interactivity for traffic that needs it while still guaranteeing bandwidth to bulk transfers. Reordering is also called prioritizing, and happens only on egress.  </dd> 
<dt>POLICING</dt> 
<dd>Whereas shaping deals with transmission of traffic, policing pertains to traffic arriving. Policing thus occurs on ingress.  </dd> 
<dt>DROPPING</dt> 
<dd>Traffic exceeding a set bandwidth may also be dropped forthwith, both on ingress and on egress.  </dd>
</dl>
<p>Processing of traffic is controlled by three kinds of objects: qdiscs, classes and filters.</p>
 <h2>QDISCS</h2>
<p><b>qdisc</b> is short for 'queueing discipline' and it is elementary to understanding traffic control. Whenever the kernel needs to send a packet to an interface, it is <b>enqueued</b> to the qdisc configured for that interface. Immediately afterwards, the kernel tries to get as many packets as possible from the qdisc, for giving them to the network adaptor driver.</p>
<p>A simple QDISC is the 'pfifo' one, which does no processing at all and is a pure First In, First Out queue. It does however store traffic when the network interface can't handle it momentarily.</p>
 <h2>CLASSES</h2>
<p>Some qdiscs can contain classes, which contain further qdiscs - traffic may then be enqueued in any of the inner qdiscs, which are within the <b>classes.</b> When the kernel tries to dequeue a packet from such a <b>classful qdisc</b> it can come from any of the classes. A qdisc may for example prioritize certain kinds of traffic by trying to dequeue from certain classes before others.</p>
 <h2>FILTERS</h2>
<p>A <b>filter</b> is used by a classful qdisc to determine in which class a packet will be enqueued. Whenever traffic arrives at a class with subclasses, it needs to be classified. Various methods may be employed to do so, one of these are the filters. All filters attached to the class are called, until one of them returns with a verdict. If no verdict was made, other criteria may be available. This differs per qdisc.</p>
<p>It is important to notice that filters reside <b>within</b> qdiscs - they are not masters of what happens.</p>
<p>The available filters are:</p>
<dl> 
<dt>basic</dt> 
<dd>Filter packets based on an ematch expression. See <b><a href="/docs/linux/man/8-tc-ematch/">tc-ematch</a></b>(8) for details.</dd> 
<dt>bpf</dt> 
<dd>Filter packets using (e)BPF, see <b><a href="/docs/linux/man/8-tc-bpf/">tc-bpf</a></b>(8) for details.</dd> 
<dt>cgroup</dt> 
<dd>Filter packets based on the control group of their process. See <b><a href="/docs/linux/man/8-tc-cgroup/">tc-cgroup</a></b>(8) for details.</dd> 
<dt>flow, flower</dt> 
<dd>Flow-based classifiers, filtering packets based on their flow (identified by selectable keys). See <b><a href="/docs/linux/man/8-tc-flow/">tc-flow</a></b>(8) and <b><a href="/docs/linux/man/8-tc-flower/">tc-flower</a></b>(8) for details.</dd> 
<dt>fw</dt> 
<dd>Filter based on fwmark. Directly maps fwmark value to traffic class. See <b><a href="/docs/linux/man/8-tc-fw/">tc-fw</a></b>(8).</dd> 
<dt>route</dt> 
<dd>Filter packets based on routing table. See <b><a href="/docs/linux/man/8-tc-route/">tc-route</a></b>(8) for details.</dd> 
<dt>u32</dt> 
<dd>Generic filtering on arbitrary packet data, assisted by syntax to abstract common operations. See <b><a href="/docs/linux/man/8-tc-u32/">tc-u32</a></b>(8) for details.</dd> 
<dt>matchall</dt> 
<dd>Traffic control filter that matches every packet. See <b><a href="/docs/linux/man/8-tc-matchall/">tc-matchall</a></b>(8) for details.  </dd>
</dl> <h2>QEVENTS</h2>
<p>Qdiscs may invoke user-configured actions when certain interesting events take place in the qdisc. Each qevent can either be unused, or can have a block attached to it. To this block are then attached filters using the &quot;tc block BLOCK_IDX&quot; syntax. The block is executed when the qevent associated with the attachment point takes place. For example, packet could be dropped, or delayed, etc., depending on the qdisc and the qevent in question.</p>
<p>For example:</p>

<p>tc qdisc add dev eth0 root handle 1: red limit 500K avpkt 1K \
<br/> qevent early_drop block 10</p>
<p>tc filter add block 10 matchall action mirred egress mirror dev eth1</p>
 <h2>CLASSLESS QDISCS</h2>
<p>The classless qdiscs are:</p>
<dl> 
<dt>choke</dt> 
<dd>CHOKe (CHOose and Keep for responsive flows, CHOose and Kill for unresponsive flows) is a classless qdisc designed to both identify and penalize flows that monopolize the queue. CHOKe is a variation of RED, and the configuration is similar to RED.</dd> 
<dt>codel</dt> 
<dd>CoDel (pronounced &quot;coddle&quot;) is an adaptive &quot;no-knobs&quot; active queue management algorithm (AQM) scheme that was developed to address the shortcomings of RED and its variants.</dd> 
<dt>[p|b]fifo</dt> 
<dd>Simplest usable qdisc, pure First In, First Out behaviour. Limited in packets or in bytes.</dd> 
<dt>fq</dt> 
<dd>Fair Queue Scheduler realises TCP pacing and scales to millions of concurrent flows per qdisc.</dd> 
<dt>fq_codel</dt> 
<dd>Fair Queuing Controlled Delay is queuing discipline that combines Fair Queuing with the CoDel AQM scheme. FQ_Codel uses a stochastic model to classify incoming packets into different flows and is used to provide a fair share of the bandwidth to all the flows using the queue. Each such flow is managed by the CoDel queuing discipline. Reordering within a flow is avoided since Codel internally uses a FIFO queue.</dd> 
<dt>fq_pie</dt> 
<dd>FQ-PIE (Flow Queuing with Proportional Integral controller Enhanced) is a queuing discipline that combines Flow Queuing with the PIE AQM scheme. FQ-PIE uses a Jenkins hash function to classify incoming packets into different flows and is used to provide a fair share of the bandwidth to all the flows using the qdisc. Each such flow is managed by the PIE algorithm.</dd> 
<dt>gred</dt> 
<dd>Generalized Random Early Detection combines multiple RED queues in order to achieve multiple drop priorities. This is required to realize Assured Forwarding (RFC 2597).</dd> 
<dt>hhf</dt> 
<dd>Heavy-Hitter Filter differentiates between small flows and the opposite, heavy-hitters. The goal is to catch the heavy-hitters and move them to a separate queue with less priority so that bulk traffic does not affect the latency of critical traffic.</dd> 
<dt>ingress</dt> 
<dd>This is a special qdisc as it applies to incoming traffic on an interface, allowing for it to be filtered and policed.</dd> 
<dt>mqprio</dt> 
<dd>The Multiqueue Priority Qdisc is a simple queuing discipline that allows mapping traffic flows to hardware queue ranges using priorities and a configurable priority to traffic class mapping. A traffic class in this context is a set of contiguous qdisc classes which map 1:1 to a set of hardware exposed queues.</dd> 
<dt>multiq</dt> 
<dd>Multiqueue is a qdisc optimized for devices with multiple Tx queues. It has been added for hardware that wishes to avoid head-of-line blocking. It will cycle though the bands and verify that the hardware queue associated with the band is not stopped prior to dequeuing a packet.</dd> 
<dt>netem</dt> 
<dd>Network Emulator is an enhancement of the Linux traffic control facilities that allow one to add delay, packet loss, duplication and more other characteristics to packets outgoing from a selected network interface.</dd> 
<dt>pfifo_fast</dt> 
<dd>Standard qdisc for 'Advanced Router' enabled kernels. Consists of a three-band queue which honors Type of Service flags, as well as the priority that may be assigned to a packet.</dd> 
<dt>pie</dt> 
<dd>Proportional Integral controller-Enhanced (PIE) is a control theoretic active queue management scheme. It is based on the proportional integral controller but aims to control delay.</dd> 
<dt>red</dt> 
<dd>Random Early Detection simulates physical congestion by randomly dropping packets when nearing configured bandwidth allocation. Well suited to very large bandwidth applications.</dd> 
<dt>sfb</dt> 
<dd>Stochastic Fair Blue is a classless qdisc to manage congestion based on packet loss and link utilization history while trying to prevent non-responsive flows (i.e. flows that do not react to congestion marking or dropped packets) from impacting performance of responsive flows. Unlike RED, where the marking probability has to be configured, BLUE tries to determine the ideal marking probability automatically.</dd> 
<dt>sfq</dt> 
<dd>Stochastic Fairness Queueing reorders queued traffic so each 'session' gets to send a packet in turn.</dd> 
<dt>tbf</dt> 
<dd>The Token Bucket Filter is suited for slowing traffic down to a precisely configured rate. Scales well to large bandwidths.</dd>
</dl> <h2>CONFIGURING CLASSLESS QDISCS</h2>
<p>In the absence of classful qdiscs, classless qdiscs can only be attached at the root of a device. Full syntax:</p>
<p><b>tc qdisc add dev</b> <i>DEV</i> <b>root</b> QDISC QDISC-PARAMETERS</p>
<p>To remove, issue</p>
<p><b>tc qdisc del dev</b> <i>DEV</i> <b>root</b></p>
<p>The <b>pfifo_fast</b> qdisc is the automatic default in the absence of a configured qdisc.</p>
 <h2>CLASSFUL QDISCS</h2>
<p>The classful qdiscs are:</p>
<dl> 
<dt>ATM</dt> 
<dd>Map flows to virtual circuits of an underlying asynchronous transfer mode device.</dd> 
<dt>DRR</dt> 
<dd>The Deficit Round Robin Scheduler is a more flexible replacement for Stochastic Fairness Queuing. Unlike SFQ, there are no built-in queues -- you need to add classes and then set up filters to classify packets accordingly. This can be useful e.g. for using RED qdiscs with different settings for particular traffic. There is no default class -- if a packet cannot be classified, it is dropped.</dd> 
<dt>ETS</dt> 
<dd>The ETS qdisc is a queuing discipline that merges functionality of PRIO and DRR qdiscs in one scheduler. ETS makes it easy to configure a set of strict and bandwidth-sharing bands to implement the transmission selection described in 802.1Qaz.</dd> 
<dt>HFSC</dt> 
<dd>Hierarchical Fair Service Curve guarantees precise bandwidth and delay allocation for leaf classes and allocates excess bandwidth fairly. Unlike HTB, it makes use of packet dropping to achieve low delays which interactive sessions benefit from.</dd> 
<dt>HTB</dt> 
<dd>The Hierarchy Token Bucket implements a rich linksharing hierarchy of classes with an emphasis on conforming to existing practices. HTB facilitates guaranteeing bandwidth to classes, while also allowing specification of upper limits to inter-class sharing. It contains shaping elements, based on TBF and can prioritize classes.</dd> 
<dt>PRIO</dt> 
<dd>The PRIO qdisc is a non-shaping container for a configurable number of classes which are dequeued in order. This allows for easy prioritization of traffic, where lower classes are only able to send if higher ones have no packets available. To facilitate configuration, Type Of Service bits are honored by default.</dd> 
<dt>QFQ</dt> 
<dd>Quick Fair Queueing is an O(1) scheduler that provides near-optimal guarantees, and is the first to achieve that goal with a constant cost also with respect to the number of groups and the packet length. The QFQ algorithm has no loops, and uses very simple instructions and data structures that lend themselves very well to a hardware implementation.</dd>
</dl> <h2>THEORY OF OPERATION</h2>
<p>Classes form a tree, where each class has a single parent. A class may have multiple children. Some qdiscs allow for runtime addition of classes (HTB) while others (PRIO) are created with a static number of children.</p>
<p>Qdiscs which allow dynamic addition of classes can have zero or more subclasses to which traffic may be enqueued.</p>
<p>Furthermore, each class contains a <b>leaf qdisc</b> which by default has <b>pfifo</b> behaviour, although another qdisc can be attached in place. This qdisc may again contain classes, but each class can have only one leaf qdisc.</p>
<p>When a packet enters a classful qdisc it can be <b>classified</b> to one of the classes within. Three criteria are available, although not all qdiscs will use all three:</p>
<dl> 
<dt>tc filters</dt> 
<dd>If tc filters are attached to a class, they are consulted first for relevant instructions. Filters can match on all fields of a packet header, as well as on the firewall mark applied by iptables.</dd> 
<dt>Type of Service</dt> 
<dd>Some qdiscs have built in rules for classifying packets based on the TOS field.</dd> 
<dt>skb-&gt;priority</dt> 
<dd>Userspace programs can encode a <i>class-id</i> in the 'skb-&gt;priority' field using the SO_PRIORITY option.</dd>
</dl>
<p>Each node within the tree can have its own filters but higher level filters may also point directly to lower classes.</p>
<p>If classification did not succeed, packets are enqueued to the leaf qdisc attached to that class. Check qdisc specific manpages for details, however.</p>
 <h2>NAMING</h2>
<p>All qdiscs, classes and filters have IDs, which can either be specified or be automatically assigned.</p>
<p>IDs consist of a <b>major</b> number and a <b>minor</b> number, separated by a colon - <b>major</b>:<b>minor</b>. Both <b>major</b> and <b>minor</b> are hexadecimal numbers and are limited to 16 bits. There are two special values: root is signified by <b>major</b> and <b>minor</b> of all ones, and unspecified is all zeros.</p>

<dl> 
<dt>QDISCS</dt> 
<dd>A qdisc, which potentially can have children, gets assigned a <b>major</b> number, called a 'handle', leaving the <b>minor</b> number namespace available for classes. The handle is expressed as '10:'. It is customary to explicitly assign a handle to qdiscs expected to have children.  </dd> 
<dt>CLASSES</dt> 
<dd>Classes residing under a qdisc share their qdisc <b>major</b> number, but each have a separate <b>minor</b> number called a 'classid' that has no relation to their parent classes, only to their parent qdisc. The same naming custom as for qdiscs applies.  </dd> 
<dt>FILTERS</dt> 
<dd>Filters have a three part ID, which is only needed when using a hashed filter hierarchy.  </dd>
</dl> <h2>PARAMETERS</h2>
<p>The following parameters are widely used in TC. For other parameters, see the man pages for individual qdiscs.</p>

<dl> 
<dt>RATES</dt> 
<dd>Bandwidths or rates. These parameters accept a floating point number, possibly followed by either a unit (both SI and IEC units supported), or a float followed by a '%' character to specify the rate as a percentage of the device's speed (e.g. 5%, 99.5%). Warning: specifying the rate as a percentage means a fraction of the current speed; if the speed changes, the value will not be recalculated.</dd>
</dl> <dl> 
<dt>bit or a bare number</dt> 
<dd>Bits per second</dd> 
<dt>kbit</dt> 
<dd>Kilobits per second</dd> 
<dt>mbit</dt> 
<dd>Megabits per second</dd> 
<dt>gbit</dt> 
<dd>Gigabits per second</dd> 
<dt>tbit</dt> 
<dd>Terabits per second</dd> 
<dt>bps</dt> 
<dd>Bytes per second</dd> 
<dt>kbps</dt> 
<dd>Kilobytes per second</dd> 
<dt>mbps</dt> 
<dd>Megabytes per second</dd> 
<dt>gbps</dt> 
<dd>Gigabytes per second</dd> 
<dt>tbps</dt> 
<dd>Terabytes per second  </dd>
</dl>
<p>To specify in IEC units, replace the SI prefix (k-, m-, g-, t-) with IEC prefix (ki-, mi-, gi- and ti-) respectively.</p>

<p>TC store rates as a 32-bit unsigned integer in bps internally, so we can specify a max rate of 4294967295 bps.</p> 
<dl> 
<dt>TIMES</dt> 
<dd>Length of time. Can be specified as a floating point number followed by an optional unit:</dd>
</dl> <dl> 
<dt>s, sec or secs</dt> 
<dd>Whole seconds</dd> 
<dt>ms, msec or msecs</dt> 
<dd>Milliseconds</dd> 
<dt>us, usec, usecs or a bare number</dt> 
<dd>Microseconds.  </dd>
</dl>
<p>TC defined its own time unit (equal to microsecond) and stores time values as 32-bit unsigned integer, thus we can specify a max time value of 4294967295 usecs.</p> 
<dl> 
<dt>SIZES</dt> 
<dd>Amounts of data. Can be specified as a floating point number followed by an optional unit:</dd>
</dl> <dl> 
<dt>b or a bare number</dt> 
<dd>Bytes.</dd> 
<dt>kbit</dt> 
<dd>Kilobits</dd> 
<dt>kb or k</dt> 
<dd>Kilobytes</dd> 
<dt>mbit</dt> 
<dd>Megabits</dd> 
<dt>mb or m</dt> 
<dd>Megabytes</dd> 
<dt>gbit</dt> 
<dd>Gigabits</dd> 
<dt>gb or g</dt> 
<dd>Gigabytes  </dd>
</dl>
<p>TC stores sizes internally as 32-bit unsigned integer in byte, so we can specify a max size of 4294967295 bytes.</p> 
<dl> 
<dt>VALUES</dt> 
<dd>Other values without a unit. These parameters are interpreted as decimal by default, but you can indicate TC to interpret them as octal and hexadecimal by adding a '0' or '0x' prefix respectively.  </dd>
</dl> <h2>TC COMMANDS</h2>
<p>The following commands are available for qdiscs, classes and filter:</p>
<dl> 
<dt>add</dt> 
<dd>Add a qdisc, class or filter to a node. For all entities, a <b>parent</b> must be passed, either by passing its ID or by attaching directly to the root of a device. When creating a qdisc or a filter, it can be named with the <b>handle</b> parameter. A class is named with the <b><b>classid</b></b> parameter.  </dd> 
<dt>delete</dt> 
<dd>A qdisc can be deleted by specifying its handle, which may also be 'root'. All subclasses and their leaf qdiscs are automatically deleted, as well as any filters attached to them.  </dd> 
<dt>change</dt> 
<dd>Some entities can be modified 'in place'. Shares the syntax of 'add', with the exception that the handle cannot be changed and neither can the parent. In other words, <b>change</b> cannot move a node.  </dd> 
<dt>replace</dt> 
<dd>Performs a nearly atomic remove/add on an existing node id. If the node does not exist yet it is created.  </dd> 
<dt>get</dt> 
<dd>Displays a single filter given the interface <i>DEV</i>, <i>qdisc-id</i>, <i>priority</i>, <i>protocol</i> and <i>filter-id</i>.  </dd> 
<dt>show</dt> 
<dd>Displays all filters attached to the given interface. A valid parent ID must be passed.  </dd> 
<dt>link</dt> 
<dd>Only available for qdiscs and performs a replace where the node must exist already.  </dd>
</dl> <h2>MONITOR</h2>
<p>The<b> tc</b> utility can monitor events generated by the kernel such as adding/deleting qdiscs, filters or actions, or modifying existing ones.</p>
<p>The following command is available for<b> monitor</b> :</p>
<dl> 
<dt><b>file</b></dt> 
<dd>If the file option is given, the <b>tc</b> does not listen to kernel events, but opens the given file and dumps its contents. The file has to be in binary format and contain netlink messages.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>,<b> -b filename</b>,<b> -batch</b>,<b> -batch filename</b></dt> 
<dd>read commands from provided file or standard input and invoke them. First failure will cause termination of tc.  </dd> 
<dt><b>-force</b></dt> 
<dd>don't terminate tc on errors in batch mode. If there were any errors during execution of the commands, the application return code will be non zero.  </dd> 
<dt><b>-o</b>,<b> -oneline</b></dt> 
<dd>output each record on a single line, replacing line feeds with the <b>'\'</b> character. This is convenient when you want to count records with <b><a href="/docs/linux/man/1-wc/">wc</a></b>(1) or to <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) the output.  </dd> 
<dt><b>-n</b>,<b> -net</b>,<b> -netns </b>&lt;NETNS&gt;</dt> 
<dd>switches <b>tc</b> to the specified network namespace <i>NETNS</i>. Actually it just simplifies executing of: <p><b>ip netns exec</b> <i>NETNS</i> <b>tc</b> [ <i>OPTIONS</i> ] <i>OBJECT</i> { <i>COMMAND</i> | <b>help</b> }</p> <p>to</p> <p><b>tc</b> -n[etns] <i>NETNS</i> [ <i>OPTIONS</i> ] <i>OBJECT</i> { <i>COMMAND</i> | <b>help</b> }</p>  </dd> 
<dt><b>-N</b>,<b> -Numeric</b></dt> 
<dd>Print the number of protocol, scope, dsfield, etc directly instead of converting it to human readable name.  </dd> 
<dt><b>-cf</b>,<b> -conf </b>&lt;FILENAME&gt;</dt> 
<dd>specifies path to the config file. This option is used in conjunction with other options (e.g. <b>-nm</b>).  </dd> 
<dt><b>-t</b>,<b> -timestamp</b></dt> 
<dd>When<b> tc monitor</b> runs, print timestamp before the event message in format: <br/> Timestamp: &lt;Day&gt; &lt;Month&gt; &lt;DD&gt; &lt;hh:mm:ss&gt; &lt;YYYY&gt; &lt;usecs&gt; usec  </dd> 
<dt><b>-ts</b>,<b> -tshort</b></dt> 
<dd>When<b> tc monitor</b> runs, prints short timestamp before the event message in format: <br/> [&lt;YYYY&gt;-&lt;MM&gt;-&lt;DD&gt;T&lt;hh:mm:ss&gt;.&lt;ms&gt;]  </dd> 
<dt><b>-echo</b></dt> 
<dd>Request the kernel to send the applied configuration back.  </dd>
</dl> <h2>FORMAT</h2>
<p>The show command has additional formatting options:</p>

<dl> 
<dt><b>-s</b>,<b> -stats</b>,<b> -statistics</b></dt> 
<dd>output more statistics about packet usage.  </dd> 
<dt><b>-d</b>,<b> -details</b></dt> 
<dd>output more detailed information about rates and cell sizes.  </dd> 
<dt><b>-r</b>,<b> -raw</b></dt> 
<dd>output raw hex values for handles.  </dd> 
<dt><b>-p</b>,<b> -pretty</b></dt> 
<dd>for u32 filter, decode offset and mask values to equivalent filter commands based on TCP/IP. In JSON output, add whitespace to improve readability.  </dd> 
<dt><b>-iec</b></dt> 
<dd>print rates in IEC units (ie. 1K = 1024).  </dd> 
<dt><b>-g</b>,<b> -graph</b></dt> 
<dd>shows classes as ASCII graph. Prints generic stats info under each class if <b>-s</b> option was specified. Classes can be filtered only by <b>dev</b> option.  </dd> 
<dt><b>-c</b>[<b>color</b>][<b>=</b>{<b>always</b>|<b>auto</b>|<b>never</b>}</dt> 
<dd>Configure color output. If parameter is omitted or <b>always</b>, color output is enabled regardless of stdout state. If parameter is <b>auto</b>, stdout is checked to be a terminal before enabling color output. If parameter is <b>never</b>, color output is disabled. If specified multiple times, the last one takes precedence. This flag is ignored if <b>-json</b> is also given.  </dd> 
<dt><b>-j</b>,<b> -json</b></dt> 
<dd>Display results in JSON format.  </dd> 
<dt><b>-nm</b>,<b> -name</b></dt> 
<dd>resolve class name from <b>/etc/iproute2/tc_cls</b> file or from file specified by <b>-cf</b> option. This file is just a mapping of <b>classid</b> to class name:  </dd>
</dl>
<p># Here is comment</p>
<p>1:40 voip # Here is another comment</p>
<p>1:50 web</p>
<p>1:60 ftp</p>
<p>1:2 home</p>

<p><b>tc</b> will not fail if <b>-nm</b> was specified without <b>-cf</b> option but <b>/etc/iproute2/tc_cls</b> file does not exist, which makes it possible to pass <b>-nm</b> option for creating <b>tc</b> alias.</p>

<dl> 
<dt><b>-br</b>,<b> -brief</b></dt> 
<dd>Print only essential data needed to identify the filter and action (handle, cookie, etc.) and stats. This option is currently only supported by <b>tc filter show </b>and<b> tc actions ls </b>commands.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>tc -g class show dev eth0</p>
<p>Shows classes as ASCII graph on eth0 interface.</p>
<p>tc -g -s class show dev eth0</p>
<p>Shows classes as ASCII graph with stats info under each class.</p>
 <h2>HISTORY</h2>
<p><b>tc</b> was written by Alexey N. Kuznetsov and added in Linux 2.2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc-basic/">tc-basic</a></b>(8), <b><a href="/docs/linux/man/8-tc-bfifo/">tc-bfifo</a></b>(8), <b><a href="/docs/linux/man/8-tc-bpf/">tc-bpf</a></b>(8), <b><a href="/docs/linux/man/8-tc-cake/">tc-cake</a></b>(8), <b><a href="/docs/linux/man/8-tc-cgroup/">tc-cgroup</a></b>(8), <b><a href="/docs/linux/man/8-tc-choke/">tc-choke</a></b>(8), <b><a href="/docs/linux/man/8-tc-codel/">tc-codel</a></b>(8), <b><a href="/docs/linux/man/8-tc-drr/">tc-drr</a></b>(8), <b><a href="/docs/linux/man/8-tc-ematch/">tc-ematch</a></b>(8), <b><a href="/docs/linux/man/8-tc-ets/">tc-ets</a></b>(8), <b><a href="/docs/linux/man/8-tc-flow/">tc-flow</a></b>(8), <b><a href="/docs/linux/man/8-tc-flower/">tc-flower</a></b>(8), <b><a href="/docs/linux/man/8-tc-fq/">tc-fq</a></b>(8), <b><a href="/docs/linux/man/8-tc-fq_codel/">tc-fq_codel</a></b>(8), <b><a href="/docs/linux/man/8-tc-fq_pie/">tc-fq_pie</a></b>(8), <b><a href="/docs/linux/man/8-tc-fw/">tc-fw</a></b>(8), <b>tc-gact</b>(8), <b><a href="/docs/linux/man/7-tc-hfsc/">tc-hfsc</a></b>(7), <b><a href="/docs/linux/man/8-tc-hfsc/">tc-hfsc</a></b>(8), <b><a href="/docs/linux/man/8-tc-htb/">tc-htb</a></b>(8), <b><a href="/docs/linux/man/8-tc-mqprio/">tc-mqprio</a></b>(8), <b><a href="/docs/linux/man/8-tc-pfifo/">tc-pfifo</a></b>(8), <b><a href="/docs/linux/man/8-tc-pfifo_fast/">tc-pfifo_fast</a></b>(8), <b><a href="/docs/linux/man/8-tc-pie/">tc-pie</a></b>(8), <b><a href="/docs/linux/man/8-tc-red/">tc-red</a></b>(8), <b><a href="/docs/linux/man/8-tc-route/">tc-route</a></b>(8), <b><a href="/docs/linux/man/8-tc-sfb/">tc-sfb</a></b>(8), <b><a href="/docs/linux/man/8-tc-sfq/">tc-sfq</a></b>(8), <b><a href="/docs/linux/man/8-tc-stab/">tc-stab</a></b>(8), <b><a href="/docs/linux/man/8-tc-tbf/">tc-tbf</a></b>(8), <b><a href="/docs/linux/man/8-tc-u32/">tc-u32</a></b>(8) <br/> User documentation at <b>http://lartc.org/</b>, but please direct bugreports and patches to: <b>&lt;netdev@vger.kernel.org&gt;</b></p>
 <h2>AUTHOR</h2>
<p>Manpage maintained by bert hubert (ahu@ds9a.nl)</p>
