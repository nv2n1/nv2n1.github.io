---
title: "firehol-defaults-conf(5)"
name: "firehol-defaults-conf"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-defaults-conf/"
description: "firehol-defaults.conf – control variables for FireHOL"
---

<p>firehol-defaults.conf – control variables for FireHOL</p> <h2>SYNOPSIS</h2>
<p>Defaults in /etc/firehol/firehol-defaults.conf:</p><dl> 
<dt>•</dt> 
<dd>DEFAULT_INTERFACE_POLICY=“DROP”</dd> 
<dt>•</dt> 
<dd>DEFAULT_ROUTER_POLICY=“RETURN”</dd> 
<dt>•</dt> 
<dd>UNMATCHED_INPUT_POLICY=“DROP”</dd> 
<dt>•</dt> 
<dd>UNMATCHED_OUTPUT_POLICY=“DROP”</dd> 
<dt>•</dt> 
<dd>UNMATCHED_FORWARD_POLICY=“DROP”</dd> 
<dt>•</dt> 
<dd>FIREHOL_INPUT_ACTIVATION_POLICY=“ACCEPT”</dd> 
<dt>•</dt> 
<dd>FIREHOL_OUTPUT_ACTIVATION_POLICY=“ACCEPT”</dd> 
<dt>•</dt> 
<dd>FIREHOL_FORWARD_ACTIVATION_POLICY=“ACCEPT”</dd> 
<dt>•</dt> 
<dd>FIREHOL_LOG_MODE=“LOG”</dd> 
<dt>•</dt> 
<dd>FIREHOL_LOG_LEVEL=<i>see notes</i></dd> 
<dt>•</dt> 
<dd>FIREHOL_LOG_OPTIONS=“–log-level warning”</dd> 
<dt>•</dt> 
<dd>FIREHOL_LOG_FREQUENCY=“1/second”</dd> 
<dt>•</dt> 
<dd>FIREHOL_LOG_BURST=“5”</dd> 
<dt>•</dt> 
<dd>FIREHOL_LOG_PREFIX=“”</dd> 
<dt>•</dt> 
<dd>FIREHOL_DROP_INVALID=“0”</dd> 
<dt>•</dt> 
<dd>DEFAULT_CLIENT_PORTS=“1000:65535”</dd> 
<dt>•</dt> 
<dd>FIREHOL_NAT=“0”</dd> 
<dt>•</dt> 
<dd>FIREHOL_ROUTING=“0”</dd> 
<dt>•</dt> 
<dd>FIREHOL_AUTOSAVE=<i>see notes</i></dd> 
<dt>•</dt> 
<dd>FIREHOL_AUTOSAVE6=<i>see notes</i></dd> 
<dt>•</dt> 
<dd>FIREHOL_LOAD_KERNEL_MODULES=“1”</dd> 
<dt>•</dt> 
<dd>FIREHOL_TRUST_LOOPBACK=“1”</dd> 
<dt>•</dt> 
<dd>FIREHOL_DROP_ORPHAN_TCP_ACK_FIN=“1”</dd> 
<dt>•</dt> 
<dd>FIREHOL_DROP_ORPHAN_TCP_ACK_RST=“1”</dd> 
<dt>•</dt> 
<dd>FIREHOL_DROP_ORPHAN_TCP_ACK=“1”</dd> 
<dt>•</dt> 
<dd>FIREHOL_DROP_ORPHAN_TCP_RST=“1”</dd> 
<dt>•</dt> 
<dd>FIREHOL_DROP_ORPHAN_IPV4_ICMP_TYPE3=“1”</dd> 
<dt>•</dt> 
<dd>WAIT_FOR_IFACE=“”</dd>
</dl><h2>DESCRIPTION</h2>
<p>From FireHOL 3 upwards, variables which control FireHOL behaviour are held in a separate file: /etc/firehol/firehol-defaults.conf.</p>
<p>Some variables can also be set in the main firehol.conf file but that is not recommended, since they may be used before the main configuration is processed.</p>
<p>FireHOL also sets some variables before processing the configuration file which you can use as part of your configuration. These are described in firehol.conf(5).</p> <h2>VARIABLES</h2>
<dl> 
<dt>DEFAULT_INTERFACE_POLICY</dt> 
<dd>This variable controls the default action to be taken on traffic not matched by any rule within an interface. It can be overridden using firehol-policy(5).</dd>
</dl> <p>Packets that reach the end of an interface without an action of return or accept are logged. You can control the frequency of this logging by altering FIREHOL_LOG_FREQUENCY.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>DEFAULT_INTERFACE_POLICY=&quot;REJECT&quot;
    </pre> </dd>
</dl> <dl> 
<dt>DEFAULT_ROUTER_POLICY</dt> 
<dd>This variable controls the default action to be taken on traffic not matched by any rule within a router. It can be overridden using firehol-policy(5).</dd>
</dl> <p>Packets that reach the end of a router without an action of return or accept are logged. You can control the frequency of this logging by altering FIREHOL_LOG_FREQUENCY.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>DEFAULT_ROUTER_POLICY=&quot;REJECT&quot;
    </pre> </dd>
</dl> <dl> 
<dt>UNMATCHED_{INPUT|OUTPUT|FORWARD}_POLICY</dt> 
<dd>These variables control the default action to be taken on traffic not matched by any interface or router definition that was incoming, outgoing or for forwarding respectively. Any supported value from firehol-actions(5) may be set.</dd>
</dl> <p>All packets that reach the end of a chain are logged, regardless of these settings. You can control the frequency of this logging by altering FIREHOL_LOG_FREQUENCY.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>UNMATCHED_INPUT_POLICY=&quot;REJECT&quot;
UNMATCHED_OUTPUT_POLICY=&quot;REJECT&quot;
UNMATCHED_FORWARD_POLICY=&quot;REJECT&quot;
    </pre> </dd>
</dl> <dl> 
<dt>FIREHOL_{INPUT|OUTPUT|FORWARD}_ACTIVATION_POLICY</dt> 
<dd>These variables control the default action to be taken on traffic during firewall activation for incoming, outgoing and forwarding respectively. Acceptable values are ACCEPT, DROP and REJECT.</dd>
</dl> <p>FireHOL defaults all values to ACCEPT so that your communications continue to work uninterrupted.</p>
<p>If you wish to prevent connections whilst the new firewall is activating, set these values to DROP. This is important to do if you are using all or any to match traffic; connections established during activation will continue even if they would not be allowed once the firewall is established.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>FIREHOL_INPUT_ACTIVATION_POLICY=&quot;DROP&quot;
FIREHOL_OUTPUT_ACTIVATION_POLICY=&quot;DROP&quot;
FIREHOL_FORWARD_ACTIVATION_POLICY=&quot;DROP&quot;
    </pre> </dd>
</dl> <dl> 
<dt>FIREHOL_LOG_MODE</dt> 
<dd>This variable controls method that FireHOL uses for logging.</dd>
</dl> <p>Acceptable values are LOG (normal syslog) and ULOG (netfilter ulogd). When ULOG is selected, FIREHOL_LOG_LEVEL is ignored.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>FIREHOL_LOG_MODE=&quot;ULOG&quot;
    </pre> </dd>
</dl>
<p>To see the available options run: /sbin/iptables -j LOG --help or /sbin/iptables -j ULOG --help</p> <dl> 
<dt>FIREHOL_LOG_LEVEL</dt> 
<dd>This variable controls the level at which events will be logged to syslog.</dd>
</dl> <p>To avoid packet logs appearing on your console you should ensure klogd only logs traffic that is more important than that produced by FireHOL.</p>
<p>Use the following option to choose an <a href="/docs/linux/man/8-iptables/">iptables</a>(8) log level (alpha or numeric) which is higher than the -c of klogd.</p>
<p>iptables/klogd levels</p>
<table> <tr style="border-bottom-style: solid;"> <td>iptables</td> <td>klogd</td> <td>description</td> </tr> <tr> <td>emerg (0)</td> <td>0</td> <td>system is unusable</td> </tr> <tr> <td>alert (1)</td> <td>1</td> <td>action must be taken immediately</td> </tr> <tr> <td>crit (2)</td> <td>2</td> <td>critical conditions</td> </tr> <tr> <td>error (3)</td> <td>3</td> <td>error conditions</td> </tr> <tr> <td>warning (4)</td> <td>4</td> <td>warning conditions</td> </tr> <tr> <td>notice (5)</td> <td>5</td> <td>normal but significant condition</td> </tr> <tr> <td>info (6)</td> <td>6</td> <td>informational</td> </tr> <tr> <td>debug (7)</td> <td>7</td> <td>debug-level messages</td> </tr>
</table> <p><b>Note</b></p>
<p>The default for klogd is generally to log everything (7 and lower) and the default level for iptables(4) is to log as warning (4).</p> <dl> 
<dt>FIREHOL_LOG_OPTIONS</dt> 
<dd>This variable controls the way in which events will be logged to syslog.</dd>
</dl> <p>Example:</p>
<dl> 
 
<dd> <pre>FIREHOL_LOG_OPTIONS=&quot;--log-level info \
                     --log-tcp-options --log-ip-options&quot;
    </pre> </dd>
</dl>
<p>To see the available options run: /sbin/iptables -j LOG --help</p> <dl> 
<dt>FIREHOL_LOG_FREQUENCY; FIREHOL_LOG_BURST</dt> 
<dd>These variables control the frequency that each logging rule will write events to syslog. FIREHOL_LOG_FREQUENCY is set to the maximum average frequency and FIREHOL_LOG_BURST specifies the maximum initial number.</dd>
</dl> <p>Example:</p>
<dl> 
 
<dd> <pre>FIREHOL_LOG_FREQUENCY=&quot;30/minute&quot;
FIREHOL_LOG_BURST=&quot;2&quot;
    </pre> </dd>
</dl>
<p>To see the available options run: /sbin/iptables -m limit --help</p> <dl> 
<dt>FIREHOL_LOG_PREFIX</dt> 
<dd>This value is added to the contents of each logged line for easy detection of FireHOL lines in the system logs. By default it is empty.</dd>
</dl> <p>Example:</p>
<dl> 
 
<dd> <pre>FIREHOL_LOG_PREFIX=&quot;FIREHOL:&quot;
    </pre> </dd>
</dl> <dl> 
<dt>FIREHOL_DROP_INVALID</dt> 
<dd>If set to 1, this variable causes FireHOL to drop all packets matched as INVALID in the <a href="/docs/linux/man/8-iptables/">iptables</a>(8) connection tracker.</dd>
</dl> <p>You may be better off using firehol-protection(5) to control matching of INVALID packets and others on a per-interface and per-router basis.</p> <p><b>Note</b></p>
<p>Care must be taken on IPv6 interfaces, since ICMPv6 packets such as Neighbour Discovery are not tracked, meaning they are marked as INVALID.</p> <p>Example:</p>
<dl> 
 
<dd> <pre>FIREHOL_DROP_INVALID=&quot;1&quot;
    </pre> </dd>
</dl> <dl> 
<dt>DEFAULT_CLIENT_PORTS</dt> 
<dd>This variable controls the port range that is used when a remote client is specified. For clients on the local host, FireHOL finds the exact client ports by querying the kernel options.</dd>
</dl> <p>Example:</p>
<dl> 
 
<dd> <pre>DEFAULT_CLIENT_PORTS=&quot;0:65535&quot;
    </pre> </dd>
</dl> <dl> 
<dt>FIREHOL_NAT</dt> 
<dd>If set to 1, this variable causes FireHOL to load the NAT kernel modules. If you make use of the NAT helper commands, the variable will be set to 1 automatically.</dd>
</dl> <p>Example:</p>
<dl> 
 
<dd> <pre>FIREHOL_NAT=&quot;1&quot;
    </pre> </dd>
</dl> <dl> 
<dt>FIREHOL_ROUTING</dt> 
<dd>If set to 1, this variable causes FireHOL to enable routing in the kernel. If you make use of router definitions or certain helper commands the variable will be set to 1 automatically.</dd>
</dl> <p>Example:</p>
<dl> 
 
<dd> <pre>FIREHOL_ROUTING=&quot;1&quot;
    </pre> </dd>
</dl> <dl> 
<dt>FIREHOL_AUTOSAVE; FIREHOL_AUTOSAVE6</dt> 
<dd>These variables specify the file of IPv4/IPv6 rules that will be created when <a href="/docs/linux/man/1-firehol/">firehol</a>(1) is called with the save argument.</dd>
</dl> <p>If the variable is not set, a system-specific value is used which was defined at configure-time. If no value was chosen then the save fails.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>FIREHOL_AUTOSAVE=&quot;/tmp/firehol-saved-ipv4.txt&quot;
FIREHOL_AUTOSAVE6=&quot;/tmp/firehol-saved-ipv6.txt&quot;
    </pre> </dd>
</dl> <dl> 
<dt>FIREHOL_LOAD_KERNEL_MODULES</dt> 
<dd>If set to 0, this variable forces FireHOL to not load any kernel modules. It is needed only if the kernel has modules statically included and in the rare event that FireHOL cannot access the kernel configuration.</dd>
</dl> <p>Example:</p>
<dl> 
 
<dd> <pre>FIREHOL_LOAD_KERNEL_MODULES=&quot;0&quot;
    </pre> </dd>
</dl> <dl> 
<dt>FIREHOL_TRUST_LOOPBACK</dt> 
<dd>If set to 0, the loopback device “lo” will not be trusted and you can write standard firewall rules for it.</dd>
</dl> <p><b>Warning</b></p>
<p>If you do not set up appropriate rules, local processes will not be able to communicate with each other which can result in serious breakages.</p> <p>By default “lo” is trusted and all INPUT and OUTPUT traffic is accepted (forwarding is not included).</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>FIREHOL_TRUST_LOOPBACK=&quot;0&quot;
    </pre> </dd>
</dl> <dl> 
<dt>FIREHOL_DROP_ORPHAN_TCP_ACK_FIN</dt> 
<dd>If set to 1, FireHOL will drop all orphan such packets without logging them.</dd>
</dl> <p>In busy environments the <a href="/docs/linux/man/8-iptables/">iptables</a>(8) connection tracker removes connection tracking list entries as soon as it receives a FIN. This makes the ACK FIN appear as an invalid packet which will normally be logged by FireHOL.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>FIREHOL_DROP_ORPHAN_TCP_ACK_FIN=&quot;1&quot;
    </pre> </dd>
</dl> <dl> 
<dt>FIREHOL_DROP_ORPHAN_TCP_ACK_RST</dt> 
<dd>If set to 1, FireHOL will drop all orphan such packets without logging them.</dd>
</dl> <p>In busy environments the <a href="/docs/linux/man/8-iptables/">iptables</a>(8) connection tracker removes connection tracking list entries as soon as it receives a RST. This makes the ACK RST appear as an invalid packet which will normally be logged by FireHOL.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>FIREHOL_DROP_ORPHAN_TCP_ACK_RST=&quot;1&quot;
    </pre> </dd>
</dl> <dl> 
<dt>FIREHOL_DROP_ORPHAN_TCP_ACK</dt> 
<dd>If set to 1, FireHOL will drop all orphan such packets without logging them.</dd>
</dl> <p>In busy environments the <a href="/docs/linux/man/8-iptables/">iptables</a>(8) connection tracker removes unneeded connection tracking list entries. This makes ACK packets appear as an invalid packet which will normally be logged by FireHOL.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>FIREHOL_DROP_ORPHAN_TCP_ACK=&quot;1&quot;
    </pre> </dd>
</dl> <dl> 
<dt>FIREHOL_DROP_ORPHAN_TCP_RST</dt> 
<dd>If set to 1, FireHOL will drop all orphan such packets without logging them.</dd>
</dl> <p>In busy environments the <a href="/docs/linux/man/8-iptables/">iptables</a>(8) connection tracker removes unneeded connection tracking list entries. This makes RST packets appear as an invalid packet which will normally be logged by FireHOL.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>FIREHOL_DROP_ORPHAN_TCP_RST=&quot;1&quot;
    </pre> </dd>
</dl> <dl> 
<dt>FIREHOL_DROP_ORPHAN_IPV4_ICMP_TYPE3</dt> 
<dd>If set to 1, FireHOL will drop all orphan ICMP destination unreachable packets without logging them.</dd>
</dl> <p>In busy environments the <a href="/docs/linux/man/8-iptables/">iptables</a>(8) connection tracker removes unneeded connection tracking list entries. This makes ICMP destination unreachable appear as an invalid packet which will normally be logged by FireHOL.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>FIREHOL_DROP_ORPHAN_IPV4_ICMP_TYPE3=&quot;1&quot;
    </pre> </dd>
</dl> <dl> 
<dt>WAIT_FOR_IFACE</dt> 
<dd>If set to the name of a network device (e.g. eth0), FireHOL will wait until the device is up (or until 60 seconds have elapsed) before continuing.</dd>
</dl> <p>A device does not need to be up in order to have firewall rules created for it, so this option should only be used if you have a specific need to wait (e.g. the network must be queried to determine the hosts or ports which will be firewalled).</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>WAIT_FOR_IFACE=&quot;eth0&quot;
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd>firehol-nat(5) - nat, snat, dnat, redirect helpers</dd> 
<dt>•</dt> 
<dd>firehol-actions(5) - actions for rules</dd> 
<dt>•</dt> 
<dd><a href="http://ipset.netfilter.org/iptables.man.html">iptables(8)</a> - administration tool for IPv4 firewalls</dd> 
<dt>•</dt> 
<dd><a href="http://ipset.netfilter.org/ip6tables.man.html">ip6tables(8)</a> - administration tool for IPv6 firewalls</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
