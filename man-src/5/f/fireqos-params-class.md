---
title: "fireqos-params-class(5)"
name: "fireqos-params-class"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fireqos-params-class/"
description: "fireqos-params-class – optional class parameters"
---

<p>fireqos-params-class – optional class parameters</p> <h2>SYNOPSIS</h2>
<p>rate | commit | min speed</p><p>ceil | max speed</p><p>minrate speed</p><p>{ qdisc qdisc-name | pfifo|bfifo|sfq|fq_codel|codel|none } [options “qdisc-options”]</p><p>prio { 0..7 | keep | last }</p><p>{ linklayer linklayer-name } | { adsl {local|remote} encapsulation } | ethernet | atm</p><p>mtu bytes</p><p>mpu bytes</p><p>tsize size</p><p>overhead bytes</p><p>r2q factor</p><p>burst bytes</p><p>cburst bytes</p><p>quantum bytes</p><p>priority | balanced</p><p>input | output</p><h2>DESCRIPTION</h2>
<p>All of the options apply to interface and class statements.</p>
<p>Units for speeds are defined in fireqos.conf(5).</p> <h3>input, output</h3>
<p>For bidirectional interfaces, input and output define the direction for which the parameters following it are applied.</p>
<p>Only the following parameters are affected (all the others are applied to both input and output):</p>
<dl> 
<dt>•</dt> 
<dd>minrate</dd> 
<dt>•</dt> 
<dd>rate, min, commit</dd> 
<dt>•</dt> 
<dd>ceil, max</dd>
</dl>
<p>If one of the above is not defined for either input or output, its default will be used.</p> <h3>rate, commit, min</h3>
<p>When a committed rate of <i>speed</i> is provided to a class, it means that the bandwidth will be given to the class when it needs it. If the class does not need the bandwidth, it will be available for any other class to use.</p> <p>For interfaces, a rate must be defined.</p> <p>For classes the rate defaults to 1/100 of the interface capacity.</p> <h2>ceil, max</h2>
<p>Defines the maximum <i>speed</i> a class can use. Even there is available bandwidth, a class will not exceed its ceil speed.</p>
<p>For interfaces, the default is the rate speed of the interface.</p>
<p>For classes, the defaults is the ceil of the their interfaces.</p> <h3>minrate</h3>
<p>Defines the default committed <i>speed</i> for all classes not specifically given a rate in the config file. It forces a recalculation of <a href="/docs/linux/man/8-tc/">tc</a>(8) r2q.</p>
<p>When minrate is not given, FireQOS assigns a default value of 1/100 of the interface rate.</p> <h3>qdisc <i>qdisc-name</i>, pfifo, bfifo, sfq, fq_codel, codel, none</h3>
<p>The qdisc defines the method to distribute class bandwidth to its sockets. It is applied within the class itself and is useful in cases where a class gets saturated. For information about these, see the http://www.tldp.org/HOWTO/Traffic-Control-HOWTO/classless-qdiscs.html Traffic Control Howto</p>
<p>A qdisc is only useful when applied to a class. It can be specified at the interface level in order to set the default for all of the included classes.</p>
<p>To pass options to a qdisc, you can specify them through an environment variable or explicitly on each class.</p>
<p>Set the variable FIREQOS_DEFAULT_QDISC_OPTIONS_qdiscname in the config file. For example, for sfq:</p>
<dl> 
 
<dd> <pre>FIREQOS_DEFAULT_QDISC_OPTIONS_sfq=&quot;perturb 10 quantum 2000&quot;.
    </pre> </dd>
</dl>
<p>Using this variable each sfq will get these options by default. You can still override this by specifying explicit options for individual qdiscs, for example to add some sfq options you would write:</p>
<dl> 
 
<dd> <pre>class classname sfq options &quot;perturb 10 quantum 2000&quot;
    </pre> </dd>
</dl>
<p>The options keyword must appear just after the qdisc name.</p> <h3>prio (class)</h3> <p><i>Note</i></p>
<p>There is also a match parameter called prio, see fireqos-params-match(5).</p> <p>HTB supports 8 priorities, from 0 to 7. Any number less than 0 will give priority 0. Any number above 7 will give priority 7.</p>
<p>By default, FireQOS gives the first class priority 0, and increases this number by 1 for each class it encounters in the config file. If there are more than 8 classes, all classes after the 8th will get priority 7. In balanced mode (see balanced, below), all classes will get priority 4 by default.</p>
<p>FireQOS restarts priorities for each interface and class group.</p>
<p>The class priority defines how the spare bandwidth is spread among the classes. Classes with higher priorities (lower prio) will get all spare bandwidth. Classes with the same priority will get a percentage of the spare bandwidth, proportional to their committed rates.</p>
<p>The keywords keep and last will make a class use the priority of the class just above / before it. So to make two consecutive classes have the same prio, just add prio keep to the second one.</p> <h3>linklayer <i>linklayer-name</i>, ethernet, atm</h3>
<p>The linklayer can only be given on interfaces. It is used by the kernel to calculate the overheads in the packets.</p> <h3>adsl</h3>
<p>adsl is a special linklayer that automatically calculates ATM overheads for the link.</p>
<p>local is used when linux is running PPPoE.</p>
<p>remote is used when PPPoE is running on the router.</p> <p><b>Note</b></p>
<p>This special case has not yet been demonstrated for sure. Experiment a bit and if you find out, let us know to update this page. In practice, this parameter lets the kernel know that the packets it sees, have already an ethernet header on them.</p> <p><i>encapsulation</i> can be one of (all the labels on the same line are aliases):</p>
<dl> 
<dt>•</dt> 
<dd>IPoA-VC/Mux or ipoa-vcmux or ipoa-vc or ipoa-mux,</dd> 
<dt>•</dt> 
<dd>IPoA-LLC/SNAP or ipoa-llcsnap or ipoa-llc or ipoa-snap</dd> 
<dt>•</dt> 
<dd>Bridged-VC/Mux or bridged-vcmux or bridged-vc or bridged-mux</dd> 
<dt>•</dt> 
<dd>Bridged-LLC/SNAP or bridged-llcsnap or bridged-llc or bridged-snap</dd> 
<dt>•</dt> 
<dd>PPPoA-VC/Mux or pppoa-vcmux or pppoa-vc or pppoa-mux</dd> 
<dt>•</dt> 
<dd>PPPoA-LLC/SNAP or pppoa-llcsnap or pppoa-llc or pppoa-snap</dd> 
<dt>•</dt> 
<dd>PPPoE-VC/Mux or pppoe-vcmux or pppoe-vc or pppoe-mux</dd> 
<dt>•</dt> 
<dd>PPPoE-LLC/SNAP or pppoe-llcsnap or pppoe-llc or pppoe-snap</dd>
</dl>
<p>If your adsl router can give you the mtu, it would be nice to add an mtu parameter too. For detailed info, see <a href="http://ace-host.stuart.id.au/russell/files/tc/tc-atm/">here</a>.</p> <h3>mtu</h3>
<p>Defines the MTU of the interface in <i>bytes</i>.</p>
<p>FireQOS will query the interface to find its MTU. You can overwrite this behaviour by giving this parameter to a class or interface.</p> <h3>mpu</h3>
<p>Defines the MPU of the interface in <i>bytes</i>.</p>
<p>FireQOS does not set a default value. You can set your own using this parameter.</p> <h3>tsize</h3>
<p>FireQOS does not set a default <i>size</i>. You can set your own using this parameter.</p> <h3>overhead</h3>
<p>FireQOS automatically calculates the <i>bytes</i> overhead for ADSL. For all other technologies, you can specify the overhead in the config file.</p> <h3>r2q</h3>
<p>FireQOS calculates the proper r2q <i>factor</i>, so that you can control speeds in steps of 1/100th of the interface speed (if that is possible).</p> <p><b>Note</b></p>
<p>The HTB manual states that this parameter is ignored when a quantum have been set. By default, FireQOS sets quantum to interface MTU, so r2q is probably is ignored by the kernel.</p> <h3>burst</h3>
<p>burst specifies the number of <i>bytes</i> that will be sent at once, at ceiling speed, when a class is allowed to send traffic. It is like a `traffic unit'. A class is allowed to send at least burst bytes before trying to serve any other class.</p>
<p>burst should never be lower that the interface mtu and class groups and interfaces should never have a smaller burst value than their children. If you do specify a higher burst for a child class, its parent may get stuck sometimes (the child will drain the parent).</p>
<p>By default, FireQOS lets the kernel decide this parameter, which calculates the lowest possible value (the minimum value depends on the rate of the interface and the clock speed of the CPU).</p>
<p>burst is inherited from interfaces to classes and from group classes to their subclasses. FireQOS will not allow you to set a burst at a subclass, higher than its parent. Setting a burst of a subclass higher than its parent will drain the parent class, which may be stuck for up to a minute when this happens. For this check to work, FireQOS uses just its configuration (it does not query the kernel to check how the value specified in the config file for a subclass relates to the actual value of its parent).</p> <h3>cburst</h3>
<p>cburst is like burst, but at hardware speed (not just ceiling speed).</p>
<p>By default, FireQOS lets the kernel decide this parameter.</p>
<p>cburst is inherited from interfaces to classes and from group classes to their subclasses. FireQOS will not allow you to set a cburst at a subclass, higher to its parent. Setting a cburst of a subclass higher than its parent, will drain the parent class, which may be stuck for up to a minute when this happens. For this check to work, FireQOS uses just its configuration (it does not query the kernel to check how the value specified in the config file for a subclass relates to the actual value of its parent).</p> <h3>quantum</h3>
<p>quantum specifies the number of <i>bytes</i> a class is allowed to send at once, when it is borrowing spare bandwidth from other classes.</p>
<p>By default, FireQOS sets quantum to the interface mtu.</p>
<p>quantum is inherited from interfaces to classes and from group classes to their subclasses.</p> <h3>priority, balanced</h3>
<p>These parameters set the priority mode of the child classes.</p>
<dl> 
<dt>priority</dt> 
<dd>priority is the default mode, where FireQOS assigns an incremental priority to each class. In this mode, the first class takes prio 0, the second prio 1, etc. When a class has a higher prio than the others (higher = smaller number), this high priority class will get all the spare bandwidth available, when it needs it. Spare bandwidth will be allocate to lower priority classes only when the higher priority ones do not need it.</dd> 
<dt>balanced</dt> 
<dd>balanced mode gives prio 4 to all child classes. When multiple classes have the same prio, the spare bandwidth available is spread among them, proportionally to their committed rate. The value 4 can be overwritten by setting FIREQOS_BALANCED_PRIO at the top of the config file to the prio you want the balanced mode to assign for all classes.</dd>
</dl>
<p>The priority mode can be set in interfaces and class groups. The effect is the same. The classes that are defined as child classes, will get by default the calculated class prio based on the priority mode given.</p>
<p>These options affect only the default prio that will be assigned by FireQOS. The default is used only if you don’t explicitly use a prio parameter on a class.</p> <p><i>Note</i></p>
<p>There is also a match parameter called priority, see fireqos-params-match(5).</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>fireqos(1) - FireQOS program</dd> 
<dt>•</dt> 
<dd>fireqos.conf(5) - FireQOS configuration file</dd> 
<dt>•</dt> 
<dd>fireqos-interface(5) - QOS interface definition</dd> 
<dt>•</dt> 
<dd>fireqos-class(5) - QOS class definition</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/fireqos-manual.pdf">FireQOS Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireQOS Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
