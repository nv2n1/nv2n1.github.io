---
title: "shorewall6-tcdevices(5)"
name: "shorewall6-tcdevices"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-tcdevices/"
description: "tcdevices – Shorewall Traffic Shaping Devices file"
---

<p>tcdevices – Shorewall Traffic Shaping Devices file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/tcdevices</code></pre><h2>DESCRIPTION</h2>
<p>Entries in this file define the bandwidth for interfaces on which you want traffic shaping to be enabled.</p>
<p>If you do not plan to use traffic shaping for a device, don't put it in here as it limits the throughput of that device to the limits you set here.</p>
<p>A note on the <i>bandwidth</i> definitions used in this file:</p>

<p>•don't use a space between the integer value and the unit: 30kbit is valid while 30 kbit is not.</p>

<p>•you can use one of the following units:</p><p><b>kbps</b></p>
<p>Kilobytes per second.</p>
<p><b>mbps</b></p>
<p>Megabytes per second.</p>
<p><b>kbit</b></p>
<p>Kilobits per second.</p>
<p><b>mbit</b></p>
<p>Megabits per second.</p>
<p><b>bps</b> or <b>number</b></p>
<p>Bytes per second.</p> 
<p>•Only whole integers are allowed.</p>
<p>The columns in the file are as follows (where the column name is followed by a different name in parentheses, the different name is used in the alternate specification syntax).</p>
<p><b>INTERFACE</b> - [<i>number</i>:]<i>interface</i></p>
<p>Name of <i>interface</i>. Each interface may be listed only once in this file. You may NOT specify the name of an alias (e.g., eth0:0) here; see <b>https://shorewall.org/FAQ.htm#faq18</b>[1]</p><p>You may NOT specify wildcards here, e.g. if you have multiple ppp interfaces, you need to put them all in here!</p>
<p>If the device doesn't exist, a warning message will be issued during &quot;shorewall [re]start&quot; and &quot;shorewall reload&quot; and traffic shaping configuration will be skipped for that device.</p>
<p>Shorewall assigns a sequential interface number to each interface (the first entry in the file is interface 1, the second is interface 2 and so on) You can explicitly specify the interface number by prefixing the interface name with the number and a colon (&quot;:&quot;). Example: 1:eth0.</p> <p><b>IN-BANDWIDTH (in_bandwidth)</b> - {-|<i>bandwidth</i>[:<i>burst</i>]|~<i>bandwidth</i>[:<i>interval</i>:<i>decay_interval</i>]}</p>
<p>The incoming <i>bandwidth</i> of that interface. Please note that you are not able to do traffic shaping on incoming traffic, as the traffic is already received before you could do so. But this allows you to define the maximum traffic allowed for this interface in total, if the rate is exceeded, the packets are dropped. You want this mainly if you have a DSL or Cable connection to avoid queuing at your providers side.</p><p>If you don't want any traffic to be dropped, set this to a value to zero in which case Shorewall will not create an ingress qdisc.Must be set to zero if the REDIRECTED INTERFACES column is non-empty.</p>
<p>The optional burst option was added in Shorewall 4.4.18. The default <i>burst</i> is 10kb. A larger <i>burst</i> can help make the <i>bandwidth</i> more accurate; often for fast lines, the enforced rate is well below the specified <i>bandwidth</i>.</p>
<p>What is described above creates a rate/burst policing filter. Beginning with Shorewall 4.4.25, a rate-estimated policing filter may be configured instead. Rate-estimated filters should be used with Ethernet adapters that have Generic Receive Offload enabled by default. See <b>Shorewall FAQ 97a</b>[2].</p>
<p>To create a rate-estimated filter, precede the bandwidth with a tilde (&quot;~&quot;). The optional interval and decay_interval determine how often the rate is estimated and how many samples are retained for estimating. Please see <b>http://ace-host.stuart.id.au/russell/files/tc/doc/estimators.txt</b> for details. If not specified, the default <i>interval</i> is 250ms and the default <i>decay_interval</i> is 4sec.</p> <p><b>OUT-BANDWIDTH</b> (out_bandwidth) - <i>bandwidth</i></p>
<p>The outgoing <i>bandwidth</i> of that interface. This is the maximum speed your connection can handle. It is also the speed you can refer as &quot;full&quot; if you define the tc classes in <b>shorewall-tcclasses</b>[3](5). Outgoing traffic above this rate will be dropped.</p>
<p><b>OPTIONS</b> - {<b>-</b>|<b>{classify</b>|<b>htb|hfsc</b>|<b>linklayer</b>={<b>ethernet</b>|<b>atm</b>|<b>adsl</b>}|<b>tsize</b>=<i>tsize</i>|<b>mtu</b>=<i>mtu</i>|<b>mpu</b>=<i>mpu</i>|<b>overhead</b>=<i>overhead</i>} ,...}</p>
<p><b>classify</b> — When specified, Shorewall will not generate tc or Netfilter rules to classify traffic based on packet marks. You must do all classification using CLASSIFY rules in <b>shorewall-mangle</b>[4](5).</p><p><b>connmark</b> -- Added in Shorewall 5.2.7. May only be specified if the REDIRECTED_INTERFACES column is non-empty. It allows packet marks to be used to classify traffic for these interfaces.</p>
<p><b>htb</b> - Use the Hierarchical Token Bucket queuing discipline. This is the default.</p>
<p><b>hfsc</b> - Shorewall normally uses the Hierarchical Token Bucket queuing discipline. When <b>hfsc</b> is specified, the Hierarchical Fair Service Curves discipline is used instead (see tc-hfsc (7)).</p>
<p><b>linklayer</b> - Added in Shorewall 4.5.6. Type of link (ethernet, atm, adsl). When specified, causes scheduler packet size manipulation as described in tc-stab (8). When this option is given, the following options may also be given after it: <b>mtu</b>=<i>mtu</i> - The device MTU; default 2048 (will be rounded up to a power of two)</p>
<p><b>mpu</b>=<i>mpubytes</i> - Minimum packet size used in calculations. Smaller packets will be rounded up to this size</p>
<p><b>tsize</b>=<i>tablesize</i> - Size table entries; default is 512</p>
<p><b>overhead</b>=<i>overheadbytes</i> - Number of overhead bytes per packet.</p> <p><b>REDIRECTED INTERFACES</b> (redirect)- [<i>interface</i>[,<i>interface</i>]...]</p>
<p>May only be specified if the interface in the INTERFACE column is an Intermediate Frame Block (IFB) device. Causes packets that enter each listed interface to be passed through the egress filters defined for this device, thus providing a form of incoming traffic shaping. When this column is non-empty, the <b>classify</b> option is assumed unless the <b>connmark</b> option is specified.</p> <h2>EXAMPLES</h2>
<p>Example 1:</p>
<p>Suppose you are using PPP over Ethernet (DSL) and ppp0 is the interface for this. The device has an outgoing bandwidth of 500kbit and an incoming bandwidth of 6000kbit</p> <pre>        #INTERFACE   IN-BANDWIDTH    OUT-BANDWIDTH         OPTIONS         REDIRECTED
        #                                                                  INTERFACES
        1:ppp0         6000kbit        500kbit</pre> <h2>FILES</h2>
<p>/etc/shorewall/tcdevices</p>
<p>/etc/shorewall6/tcdevices</p> <h2>SEE ALSO</h2>
<p>tc-hfsc (7)</p>
<p><b>https://shorewall.org/traffic_shaping.htm</b>[5]</p>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[6]</p>
<p><b>http://ace-host.stuart.id.au/russell/files/tc/doc/estimators.txt</b></p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>https://shorewall.org/FAQ.htm#faq18</dd>
</dl>
<p>https://shorewall.org/FAQ.htm#faq18</p>
<dl> 
<dt> 2.</dt> 
<dd>Shorewall FAQ 97a</dd>
</dl>
<p>https://shorewall.org/FAQ.htm#faq97a</p>
<dl> 
<dt> 3.</dt> 
<dd>shorewall-tcclasses</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tcclasses.html</p>
<dl> 
<dt> 4.</dt> 
<dd>shorewall-mangle</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-mangle.html</p>
<dl> 
<dt> 5.</dt> 
<dd>https://shorewall.org/traffic_shaping.htm</dd>
</dl>
<p>https://shorewall.org/traffic_shaping.htm</p>
<dl> 
<dt> 6.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
