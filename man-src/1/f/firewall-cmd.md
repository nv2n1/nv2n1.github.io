---

title: "firewall-cmd(1)"
name: "firewall-cmd"
section: "1"
letter: "f"
url: "/docs/linux/man/1-firewall-cmd/"
description: "firewall-cmd – firewalld command line client"
---

<p> firewall-cmd &#8211; firewalld command line client </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>firewall-cmd</code> [OPTIONS&#8230;]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>firewall-cmd is the command line client of the firewalld daemon. It provides interface to manage runtime and permanent configuration. </dd>
<p> The runtime configuration in firewalld is separated from the permanent configuration. This means that things can get changed in the runtime or permanent configuration.</p>
<h2>OPTIONS</h2>
<p> For sequence options, this are the options that can be specified multiple times, the exit code is 0 if there is at least one item that succeded. The <i>ALREADY_ENABLED</i> (11), <i>NOT_ENABLED</i> (12) and also <i>ZONE_ALREADY_SET</i> (16) errors are treated as succeeded. If there are issues while parsing the items, then these are treated as warnings and will not change the result as long as there is a succeeded one. Without any succeeded item, the exit code will depend on the error codes. If there is exactly one error code, then this is used. If there are more than one then <i>UNKNOWN_ERROR</i> (254) will be used. </p>
<p> The following options are supported:</p>
<h3>General Options</h3>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Prints a short help text and exits.</dd></dl>
<p> <code>-V</code>, <code>--version</code></p>
<dl>
<dd> Print the version string of firewalld. This option is not combinable with other options.</dd></dl>
<p> <code>-q</code>, <code>--quiet</code></p>
<dl>
<dd> Do not print status messages.</dd></dl>
<h3>Status Options</h3>
<p> <code>--state</code></p>
<dl>
<dd> Check whether the firewalld daemon is active (i.e. running). Returns an exit code 0 if it is active, <i>NOT_RUNNING</i> otherwise (see the section called &#8220;EXIT CODES&#8221;). This will also print the state to <i>STDOUT</i>.</dd></dl>
<p> <code>--reload</code></p>
<dl>
<dd> Reload firewall rules and keep state information. Current permanent configuration will become new runtime configuration, i.e. all runtime only changes done until reload are lost with reload if they have not been also in permanent configuration.</dd></dl>
<p> <code>--complete-reload</code></p>
<dl>
<dd> Reload firewall completely, even netfilter kernel modules. This will most likely terminate active connections, because state information is lost. This option should only be used in case of severe firewall problems. For example if there are state information problems that no connection can be established with correct firewall rules.</dd></dl>
<p> <code>--runtime-to-permanent</code></p>
<dl>
<dd> Save active runtime configuration and overwrite permanent configuration with it. The way this is supposed to work is that when configuring firewalld you do runtime changes only and once you&#8217;re happy with the configuration and you tested that it works the way you want, you save the configuration to disk.</dd></dl>
<h3>Log Denied Options</h3>
<p> <code>--get-log-denied</code></p>
<dl>
<dd> Print the log denied setting.</dd></dl>
<p> <code>--set-log-denied</code>=<i>value</i></p>
<dl>
<dd> Add logging rules right before reject and drop rules in the INPUT, FORWARD and OUTPUT chains for the default rules and also final reject and drop rules in zones for the configured link-layer packet type. The possible values are: <i>all</i>, <i>unicast</i>, <i>broadcast</i>, <i>multicast</i> and <i>off</i>. The default setting is <i>off</i>, which disables the logging. </dd>
<p> This is a runtime and permanent change and will also reload the firewall to be able to add the logging rules.</dl>
<h3>Automatic Helpers Options</h3>
<p> <code>--get-automatic-helpers</code></p>
<dl>
<dd> Print the automatic helpers setting.</dd></dl>
<p> <code>--set-automatic-helpers</code>=<i>value</i></p>
<dl>
<dd> For the secure use of iptables and connection tracking helpers it is recommended to turn AutomaticHelpers off. But this might have side effects on other services using the netfilter helpers as the sysctl setting in <i>/proc/sys/net/netfilter/nf_conntrack_helper</i> will be changed. With the system setting, the default value set in the kernel or with sysctl will be used. Possible values are: <i>yes</i>, <i>no</i> and <i>system</i>. The default value is <i>system</i>. </dd>
<p> This is a runtime and permanent change and will also reload the firewall to be able to make the helpers usable.</dl>
<h3>Permanent Options</h3>
<p> <code>--permanent</code></p>
<dl>
<dd> The permanent option <code>--permanent</code> can be used to set options permanently. These changes are not effective immediately, only after service restart/reload or system reboot. Without the <code>--permanent</code> option, a change will only be part of the runtime configuration. </dd>
<p> If you want to make a change in runtime and permanent configuration, use the same call with and without the <code>--permanent</code> option. </p>
<p> The <code>--permanent</code> option can be optionally added to all options further down where it is supported.</dl>
<h3>Zone Options</h3>
<p> <code>--get-default-zone</code></p>
<dl>
<dd> Print default zone for connections and interfaces.</dd></dl>
<p> <code>--set-default-zone</code>=<i>zone</i></p>
<dl>
<dd> Set default zone for connections and interfaces where no zone has been selected. Setting the default zone changes the zone for the connections or interfaces, that are using the default zone. </dd>
<p> This is a runtime and permanent change.</dl>
<p> <code>--get-active-zones</code></p>
<dl>
<dd> Print currently active zones altogether with interfaces and sources used in these zones. Active zones are zones, that have a binding to an interface or source. The output format is: </dd>
<dl>
<dd>
<pre>
<i>zone1</i>
  interfaces: <i>interface1</i> <i>interface2</i> ..
  sources: <i>source1</i> ..
<i>zone2</i>
  interfaces: <i>interface3</i> ..
<i>zone3</i>
  sources: <i>source2</i> ..
</pre>
</dd></dl>
<p> If there are no interfaces or sources bound to the zone, the corresponding line will be omitted.</dl>
<p> [<code>--permanent</code>] <code>--get-zones</code></p>
<dl>
<dd> Print predefined zones as a space separated list.</dd></dl>
<p> [<code>--permanent</code>] <code>--get-services</code></p>
<dl>
<dd> Print predefined services as a space separated list.</dd></dl>
<p> [<code>--permanent</code>] <code>--get-icmptypes</code></p>
<dl>
<dd> Print predefined icmptypes as a space separated list.</dd></dl>
<p> [<code>--permanent</code>] <code>--get-zone-of-interface</code>=<i>interface</i></p>
<dl>
<dd> Print the name of the zone the <i>interface</i> is bound to or <i>no zone</i>.</dd></dl>
<p> [<code>--permanent</code>] <code>--get-zone-of-source</code>=<i>source</i>[/<i>mask</i>]|<i>MAC</i>|ipset:<i>ipset</i></p>
<dl>
<dd> Print the name of the zone the source is bound to or <i>no zone</i>.</dd></dl>
<p> [<code>--permanent</code>] <code>--info-zone=</code><i>zone</i></p>
<dl>
<dd> Print information about the zone <i>zone</i>. The output format is: </dd>
<dl>
<dd>
<pre>
<i>zone</i>
  interfaces: <i>interface1</i> ..
  sources: <i>source1</i> ..
  services: <i>service1</i> ..
  ports: <i>port1</i> ..
  protocols: <i>protocol1</i> ..
  forward-ports:
        <i>forward-port1</i>
        ..
  source-ports: <i>source-port1</i> ..
  icmp-blocks: <i>icmp-type1</i> ..
  rich rules:
        <i>rich-rule1</i>
        ..
</pre>
</dd></dl>
</dl>
<p> [<code>--permanent</code>] <code>--list-all-zones</code></p>
<dl>
<dd> List everything added for or enabled in all zones. The output format is: </dd>
<dl>
<dd>
<pre>
<i>zone1</i>
  interfaces: <i>interface1</i> ..
  sources: <i>source1</i> ..
  services: <i>service1</i> ..
  ports: <i>port1</i> ..
  protocols: <i>protocol1</i> ..
  forward-ports:
        <i>forward-port1</i>
        ..
  icmp-blocks: <i>icmp-type1</i> ..
  rich rules:
        <i>rich-rule1</i>
        ..
..
</pre>
</dd></dl>
</dl>
<p> <code>--permanent</code> <code>--new-zone</code>=<i>zone</i></p>
<dl>
<dd> Add a new permanent and empty zone.</dd></dl>
<p> <code>--permanent</code> <code>--new-zone-from-file</code>=<i>filename</i> [<code>--name</code>=<i>zone</i>]</p>
<dl>
<dd> Add a new permanent zone from a prepared zone file with an optional name override.</dd></dl>
<p> <code>--permanent</code> <code>--delete-zone</code>=<i>zone</i></p>
<dl>
<dd> Delete an existing permanent zone.</dd></dl>
<p> <code>--permanent</code> <code>--load-zone-defaults</code>=<i>zone</i></p>
<dl>
<dd> Load zone default settings or report NO_DEFAULTS error.</dd></dl>
<p> <code>--permanent</code> <code>--path-zone=</code><i>zone</i></p>
<dl>
<dd> Print path of the zone configuration file.</dd></dl>
<p> <code>--permanent</code> <code>--zone</code>=<i>zone</i> <code>--set-description</code>=<i>description</i></p>
<dl>
<dd> Set new description to zone</dd></dl>
<p> <code>--permanent</code> <code>--zone</code>=<i>zone</i> <code>--get-description</code></p>
<dl>
<dd> Print description for zone</dd></dl>
<p> <code>--permanent</code> <code>--zone</code>=<i>zone</i> <code>--set-short</code>=<i>description</i></p>
<dl>
<dd> Set short description to zone</dd></dl>
<p> <code>--permanent</code> <code>--zone</code>=<i>zone</i> <code>--get-short</code></p>
<dl>
<dd> Print short description for zone</dd></dl>
<p> <code>--permanent</code> [<code>--zone</code>=<i>zone</i>] <code>--get-target</code></p>
<dl>
<dd> Get the target of a permanent zone.</dd></dl>
<p> <code>--permanent</code> [<code>--zone</code>=<i>zone</i>] <code>--set-target</code>=<i>target</i></p>
<dl>
<dd> Set the target of a permanent zone. <i>target</i> is one of: <i>default</i>, <i>ACCEPT</i>, <i>DROP</i>, <i>REJECT</i></dd></dl>
<h3>Options to Adapt and Query Zones</h3>
<p> Options in this section affect only one particular zone. If used with <code>--zone</code>=<i>zone</i> option, they affect the zone <i>zone</i>. If the option is omitted, they affect default zone (see <code>--get-default-zone</code>). </p>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--list-all</code></p>
<dl>
<dd> List everything added for or enabled in <i>zone</i>. If zone is omitted, default zone will be used.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--list-services</code></p>
<dl>
<dd> List services added for <i>zone</i> as a space separated list. If zone is omitted, default zone will be used.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--add-service</code>=<i>service</i> [<code>--timeout</code>=<i>timeval</i>]</p>
<dl>
<dd> Add a service for <i>zone</i>. If zone is omitted, default zone will be used. This option can be specified multiple times. If a timeout is supplied, the rule will be active for the specified amount of time and will be removed automatically afterwards. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>. </dd>
<p> The service is one of the firewalld provided services. To get a list of the supported services, use <code>firewall-cmd --get-services</code>. </p>
<p> The <code>--timeout</code> option is not combinable with the <code>--permanent</code> option.</dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--remove-service</code>=<i>service</i></p>
<dl>
<dd> Remove a service from <i>zone</i>. This option can be specified multiple times. If zone is omitted, default zone will be used.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--query-service</code>=<i>service</i></p>
<dl>
<dd> Return whether <i>service</i> has been added for <i>zone</i>. If zone is omitted, default zone will be used. Returns 0 if true, 1 otherwise.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--list-ports</code></p>
<dl>
<dd> List ports added for <i>zone</i> as a space separated list. A port is of the form <i>portid</i>[-<i>portid</i>]/<i>protocol</i>, it can be either a port and protocol pair or a port range with a protocol. If zone is omitted, default zone will be used.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--add-port</code>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i> [<code>--timeout</code>=<i>timeval</i>]</p>
<dl>
<dd> Add the port for <i>zone</i>. If zone is omitted, default zone will be used. This option can be specified multiple times. If a timeout is supplied, the rule will be active for the specified amount of time and will be removed automatically afterwards. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>. </dd>
<p> The port can either be a single port number or a port range <i>portid</i>&#8211;<i>portid</i>. The protocol can either be <i>tcp</i>, <i>udp</i>, <i>sctp</i> or <i>dccp</i>. </p>
<p> The <code>--timeout</code> option is not combinable with the <code>--permanent</code> option.</dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--remove-port</code>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<dl>
<dd> Remove the port from <i>zone</i>. If zone is omitted, default zone will be used. This option can be specified multiple times.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--query-port</code>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<dl>
<dd> Return whether the port has been added for <i>zone</i>. If zone is omitted, default zone will be used. Returns 0 if true, 1 otherwise.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--list-protocols</code></p>
<dl>
<dd> List protocols added for <i>zone</i> as a space separated list. If zone is omitted, default zone will be used.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--add-protocol</code>=<i>protocol</i> [<code>--timeout</code>=<i>timeval</i>]</p>
<dl>
<dd> Add the protocol for <i>zone</i>. If zone is omitted, default zone will be used. This option can be specified multiple times. If a timeout is supplied, the rule will be active for the specified amount of time and will be removed automatically afterwards. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>. </dd>
<p> The protocol can be any protocol supported by the system. Please have a look at <i>/etc/protocols</i> for supported protocols. </p>
<p> The <code>--timeout</code> option is not combinable with the <code>--permanent</code> option.</dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--remove-protcol</code>=<i>protocol</i></p>
<dl>
<dd> Remove the protocol from <i>zone</i>. If zone is omitted, default zone will be used. This option can be specified multiple times.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--query-protocol</code>=<i>protocol</i></p>
<dl>
<dd> Return whether the protocol has been added for <i>zone</i>. If zone is omitted, default zone will be used. Returns 0 if true, 1 otherwise.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--list-source-ports</code></p>
<dl>
<dd> List source ports added for <i>zone</i> as a space separated list. A port is of the form <i>portid</i>[-<i>portid</i>]/<i>protocol</i>. If zone is omitted, default zone will be used.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--add-source-port</code>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i> [<code>--timeout</code>=<i>timeval</i>]</p>
<dl>
<dd> Add the source port for <i>zone</i>. If zone is omitted, default zone will be used. This option can be specified multiple times. If a timeout is supplied, the rule will be active for the specified amount of time and will be removed automatically afterwards. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>. </dd>
<p> The port can either be a single port number or a port range <i>portid</i>&#8211;<i>portid</i>. The protocol can either be <i>tcp</i>, <i>udp</i>, <i>sctp</i> or <i>dccp</i>. </p>
<p> The <code>--timeout</code> option is not combinable with the <code>--permanent</code> option.</dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--remove-source-port</code>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<dl>
<dd> Remove the source port from <i>zone</i>. If zone is omitted, default zone will be used. This option can be specified multiple times.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--query-source-port</code>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<dl>
<dd> Return whether the source port has been added for <i>zone</i>. If zone is omitted, default zone will be used. Returns 0 if true, 1 otherwise.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--list-icmp-blocks</code></p>
<dl>
<dd> List Internet Control Message Protocol (ICMP) type blocks added for <i>zone</i> as a space separated list. If zone is omitted, default zone will be used.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--add-icmp-block</code>=<i>icmptype</i> [<code>--timeout</code>=<i>timeval</i>]</p>
<dl>
<dd> Add an ICMP block for <i>icmptype</i> for <i>zone</i>. If zone is omitted, default zone will be used. This option can be specified multiple times. If a timeout is supplied, the rule will be active for the specified amount of time and will be removed automatically afterwards. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>. </dd>
<p> The <i>icmptype</i> is the one of the icmp types firewalld supports. To get a listing of supported icmp types: <code>firewall-cmd --get-icmptypes</code> </p>
<p> The <code>--timeout</code> option is not combinable with the <code>--permanent</code> option.</dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--remove-icmp-block</code>=<i>icmptype</i></p>
<dl>
<dd> Remove the ICMP block for <i>icmptype</i> from <i>zone</i>. If zone is omitted, default zone will be used. This option can be specified multiple times.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--query-icmp-block</code>=<i>icmptype</i></p>
<dl>
<dd> Return whether an ICMP block for <i>icmptype</i> has been added for <i>zone</i>. If zone is omitted, default zone will be used. Returns 0 if true, 1 otherwise.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--list-forward-ports</code></p>
<dl>
<dd> List <i>IPv4</i> forward ports added for <i>zone</i> as a space separated list. If zone is omitted, default zone will be used. </dd>
<p> For <i>IPv6</i> forward ports, please use the rich language.</dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--add-forward-port</code>=port=<i>portid</i>[-<i>portid</i>]:proto=<i>protocol</i>[:toport=<i>portid</i>[-<i>portid</i>]][:toaddr=<i>address</i>[/<i>mask</i>]] [<code>--timeout</code>=<i>timeval</i>]</p>
<dl>
<dd> Add the <i>IPv4</i> forward port for <i>zone</i>. If zone is omitted, default zone will be used. This option can be specified multiple times. If a timeout is supplied, the rule will be active for the specified amount of time and will be removed automatically afterwards. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>. </dd>
<p> The port can either be a single port number <i>portid</i> or a port range <i>portid</i>&#8211;<i>portid</i>. The protocol can either be <i>tcp</i>, <i>udp</i>, <i>sctp</i> or <i>dccp</i>. The destination address is a simple IP address. </p>
<p> The <code>--timeout</code> option is not combinable with the <code>--permanent</code> option. </p>
<p> For <i>IPv6</i> forward ports, please use the rich language.</dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--remove-forward-port</code>=port=<i>portid</i>[-<i>portid</i>]:proto=<i>protocol</i>[:toport=<i>portid</i>[-<i>portid</i>]][:toaddr=<i>address</i>[/<i>mask</i>]]</p>
<dl>
<dd> Remove the <i>IPv4</i> forward port from <i>zone</i>. If zone is omitted, default zone will be used. This option can be specified multiple times. </dd>
<p> For <i>IPv6</i> forward ports, please use the rich language.</dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--query-forward-port</code>=port=<i>portid</i>[-<i>portid</i>]:proto=<i>protocol</i>[:toport=<i>portid</i>[-<i>portid</i>]][:toaddr=<i>address</i>[/<i>mask</i>]]</p>
<dl>
<dd> Return whether the <i>IPv4</i> forward port has been added for <i>zone</i>. If zone is omitted, default zone will be used. Returns 0 if true, 1 otherwise. </dd>
<p> For <i>IPv6</i> forward ports, please use the rich language.</dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--add-masquerade</code> [<code>--timeout</code>=<i>timeval</i>]</p>
<dl>
<dd> Enable <i>IPv4</i> masquerade for <i>zone</i>. If zone is omitted, default zone will be used. If a timeout is supplied, masquerading will be active for the specified amount of time. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>. Masquerading is useful if the machine is a router and machines connected over an interface in another zone should be able to use the first connection. </dd>
<p> The <code>--timeout</code> option is not combinable with the <code>--permanent</code> option. </p>
<p> For <i>IPv6</i> masquerading, please use the rich language.</dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--remove-masquerade</code></p>
<dl>
<dd> Disable <i>IPv4</i> masquerade for <i>zone</i>. If zone is omitted, default zone will be used. If the masquerading was enabled with a timeout, it will be disabled also. </dd>
<p> For <i>IPv6</i> masquerading, please use the rich language.</dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--query-masquerade</code></p>
<dl>
<dd> Return whether <i>IPv4</i> masquerading has been enabled for <i>zone</i>. If zone is omitted, default zone will be used. Returns 0 if true, 1 otherwise. </dd>
<p> For <i>IPv6</i> masquerading, please use the rich language.</dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--list-rich-rules</code></p>
<dl>
<dd> List rich language rules added for <i>zone</i> as a newline separated list. If zone is omitted, default zone will be used.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--add-rich-rule</code>=&#8217;<i>rule</i>&#8216; [<code>--timeout</code>=<i>timeval</i>]</p>
<dl>
<dd> Add rich language rule &#8216;<i>rule</i>&#8216; for <i>zone</i>. This option can be specified multiple times. If zone is omitted, default zone will be used. If a timeout is supplied, the <i>rule</i> will be active for the specified amount of time and will be removed automatically afterwards. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>. </dd>
<p> For the rich language rule syntax, please have a look at <code><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></code>(5). </p>
<p> The <code>--timeout</code> option is not combinable with the <code>--permanent</code> option.</dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--remove-rich-rule</code>=&#8217;<i>rule</i>&#8216;</p>
<dl>
<dd> Remove rich language rule &#8216;<i>rule</i>&#8216; from <i>zone</i>. This option can be specified multiple times. If zone is omitted, default zone will be used. </dd>
<p> For the rich language rule syntax, please have a look at <code><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></code>(5).</dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--query-rich-rule</code>=&#8217;<i>rule</i>&#8216;</p>
<dl>
<dd> Return whether a rich language rule &#8216;<i>rule</i>&#8216; has been added for <i>zone</i>. If zone is omitted, default zone will be used. Returns 0 if true, 1 otherwise. </dd>
<p> For the rich language rule syntax, please have a look at <code><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></code>(5).</dl>
<h3>Options to Handle Bindings of Interfaces</h3>
<p> Binding an interface to a zone means that this zone settings are used to restrict traffic via the interface. </p>
<p> Options in this section affect only one particular zone. If used with <code>--zone</code>=<i>zone</i> option, they affect the zone <i>zone</i>. If the option is omitted, they affect default zone (see <code>--get-default-zone</code>). </p>
<p> For a list of predefined zones use <code>firewall-cmd --get-zones</code>. </p>
<p> An interface name is a string up to 16 characters long, that may not contain <code>&#8216; &#8216;</code>, <code>&#8216;/&#8217;</code>, <code>&#8216;!&#8217;</code> and <code>&#8216;*&#8217;</code>. </p>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--list-interfaces</code></p>
<dl>
<dd> List interfaces that are bound to zone <i>zone</i> as a space separated list. If zone is omitted, default zone will be used.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--add-interface</code>=<i>interface</i></p>
<dl>
<dd> Bind interface <i>interface</i> to zone <i>zone</i>. If zone is omitted, default zone will be used. </dd>
<p> If the interface is under control of NetworkManager, it is at first connected to change the zone for the connection that is using the interface. If this fails, the zone binding is created in firewalld and the limitations below apply. For interfaces that are not under control of NetworkManager, firewalld tries to change the ZONE setting in the ifcfg file, if the file exists. </p>
<p> As a end user you don&#8217;t need this in most cases, because NetworkManager (or legacy network service) adds interfaces into zones automatically (according to <code>ZONE=</code> option from ifcfg-<i>interface</i> file) if <i>NM_CONTROLLED=no</i> is not set. You should do it only if there&#8217;s no /etc/sysconfig/network-scripts/ifcfg-<i>interface</i> file. If there is such file and you add interface to zone with this <code>--add-interface</code> option, make sure the zone is the same in both cases, otherwise the behaviour would be undefined. Please also have a look at the <code><a href="/docs/linux/man/1-firewalld/">firewalld</a></code>(1) man page in the <i>Concepts</i> section. For permanent association of interface with a zone, see also &#8216;How to set or change a zone for a connection?&#8217; in <code><a href="/docs/linux/man/5-firewalld-zones/">firewalld.zones</a></code>(5).</dl>
<p> [<code>--zone</code>=<i>zone</i>] <code>--change-interface</code>=<i>interface</i></p>
<dl>
<dd> If the interface is under control of NetworkManager, it is at first connected to change the zone for the connection that is using the interface. If this fails, the zone binding is created in firewalld and the limitations below apply. For interfaces that are not under control of NetworkManager, firewalld tries to change the ZONE setting in the ifcfg file, if the file exists. </dd>
<p> Change zone the interface <i>interface</i> is bound to to zone <i>zone</i>. It&#8217;s basically <code>--remove-interface</code> followed by <code>--add-interface</code>. If the interface has not been bound to a zone before, it behaves like <code>--add-interface</code>. If zone is omitted, default zone will be used.</dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--query-interface</code>=<i>interface</i></p>
<dl>
<dd> Query whether interface <i>interface</i> is bound to zone <i>zone</i>. Returns 0 if true, 1 otherwise.</dd></dl>
<p> [<code>--permanent</code>] <code>--remove-interface</code>=<i>interface</i></p>
<dl>
<dd> If the interface is under control of NetworkManager, it is at first connected to change the zone for the connection that is using the interface. If this fails, the zone binding is created in firewalld and the limitations below apply. </dd>
<p> For the addion or change of interfaces that are not under control of NetworkManager: firewalld tries to change the ZONE setting in the ifcfg file, if an ifcfg file exists that is using the interface. </p>
<p> Only for the removal of interfaces that are not under control of NetworkManager: firewalld is not trying to change the ZONE setting in the ifcfg file. This is needed to make sure that an ifdown of the interface will not result in a reset of the zone setting to the default zone. Only the zone binding is then removed in firewalld then. </p>
<p> Remove binding of interface <i>interface</i> from zone it was previously added to.</dl>
<h3>Options to Handle Bindings of Sources</h3>
<p> Binding a source to a zone means that this zone settings will be used to restrict traffic from this source. </p>
<p> A source address or address range is either an IP address or a network IP address with a mask for IPv4 or IPv6 or a MAC address or an ipset with the ipset: prefix. For IPv4, the mask can be a network mask or a plain number. For IPv6 the mask is a plain number. The use of host names is not supported. </p>
<p> Options in this section affect only one particular zone. If used with <code>--zone</code>=<i>zone</i> option, they affect the zone <i>zone</i>. If the option is omitted, they affect default zone (see <code>--get-default-zone</code>). </p>
<p> For a list of predefined zones use <code>firewall-cmd </code><code>[--permanent</code>]<code> --get-zones</code>. </p>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--list-sources</code></p>
<dl>
<dd> List sources that are bound to zone <i>zone</i> as a space separated list. If zone is omitted, default zone will be used.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--add-source</code>=<i>source</i>[/<i>mask</i>]|<i>MAC</i>|ipset:<i>ipset</i></p>
<dl>
<dd> Bind the source to zone <i>zone</i>. If zone is omitted, default zone will be used.</dd></dl>
<p> [<code>--zone</code>=<i>zone</i>] <code>--change-source</code>=<i>source</i>[/<i>mask</i>]|<i>MAC</i>|ipset:<i>ipset</i></p>
<dl>
<dd> Change zone the source is bound to to zone <i>zone</i>. It&#8217;s basically <code>--remove-source</code> followed by <code>--add-source</code>. If the source has not been bound to a zone before, it behaves like <code>--add-source</code>. If zone is omitted, default zone will be used.</dd></dl>
<p> [<code>--permanent</code>] [<code>--zone</code>=<i>zone</i>] <code>--query-source</code>=<i>source</i>[/<i>mask</i>]|<i>MAC</i>|ipset:<i>ipset</i></p>
<dl>
<dd> Query whether the source is bound to the zone <i>zone</i>. Returns 0 if true, 1 otherwise.</dd></dl>
<p> [<code>--permanent</code>] <code>--remove-source</code>=<i>source</i>[/<i>mask</i>]|<i>MAC</i>|ipset:<i>ipset</i></p>
<dl>
<dd> Remove binding of the source from zone it was previously added to.</dd></dl>
<h3>IPSet Options</h3>
<p> <code>--get-ipset-types</code></p>
<dl>
<dd> Print the supported ipset types.</dd></dl>
<p> <code>--permanent</code> <code>--new-ipset</code>=<i>ipset</i> <code>--type</code>=<i>type</i> [<code>--family</code>=<i>inet</i>|<i>inet6</i>] [<code>--option</code>=<i>key</i>[=<i>value</i>]]</p>
<dl>
<dd> Add a new permanent and empty ipset with specifying the type and optional the family and options like <i>timeout</i>, <i>hashsize</i> and <i>maxelem</i>. For more information please have a look at <code><a href="/docs/linux/man/8-ipset/">ipset</a></code>(8) man page.</dd></dl>
<p> <code>--permanent</code> <code>--new-ipset-from-file</code>=<i>filename</i> [<code>--name</code>=<i>ipset</i>]</p>
<dl>
<dd> Add a new permanent ipset from a prepared ipset file with an optional name override.</dd></dl>
<p> <code>--permanent</code> <code>--delete-ipset</code>=<i>ipset</i></p>
<dl>
<dd> Delete an existing permanent ipset.</dd></dl>
<p> <code>--permanent</code> <code>--load-ipset-defaults</code>=<i>ipset</i></p>
<dl>
<dd> Load ipset default settings or report NO_DEFAULTS error.</dd></dl>
<p> [<code>--permanent</code>] <code>--info-ipset=</code><i>ipset</i></p>
<dl>
<dd> Print information about the ipset <i>ipset</i>. The output format is: </dd>
<dl>
<dd>
<pre>
<i>ipset</i>
  type: <i>type</i>
  options: <i>option1[=value1]</i> ..
  entries: <i>entry1</i> ..
</pre>
</dd></dl>
</dl>
<p> [<code>--permanent</code>] <code>--get-ipsets</code></p>
<dl>
<dd> Print predefined ipsets as a space separated list.</dd></dl>
<p> <code>--permanent</code> <code>--ipset</code>=<i>ipset</i> <code>--set-description</code>=<i>description</i></p>
<dl>
<dd> Set new description to ipset</dd></dl>
<p> <code>--permanent</code> <code>--ipset</code>=<i>ipset</i> <code>--get-description</code></p>
<dl>
<dd> Print description for ipset</dd></dl>
<p> <code>--permanent</code> <code>--ipset</code>=<i>ipset</i> <code>--set-short</code>=<i>description</i></p>
<dl>
<dd> Set short description to ipset</dd></dl>
<p> <code>--permanent</code> <code>--ipset</code>=<i>ipset</i> <code>--get-short</code></p>
<dl>
<dd> Print short description for ipset</dd></dl>
<p> [<code>--permanent</code>] <code>--ipset</code>=<i>ipset</i> <code>--add-entry</code>=<i>entry</i></p>
<dl>
<dd> Add a new entry to the ipset.</dd></dl>
<p> [<code>--permanent</code>] <code>--ipset</code>=<i>ipset</i> <code>--remove-entry</code>=<i>entry</i></p>
<dl>
<dd> Remove an entry from the ipset.</dd></dl>
<p> [<code>--permanent</code>] <code>--ipset</code>=<i>ipset</i> <code>--query-entry</code>=<i>entry</i></p>
<dl>
<dd> Return whether the entry has been added to an ipset. Returns 0 if true, 1 otherwise.</dd></dl>
<p> [<code>--permanent</code>] <code>--ipset</code>=<i>ipset</i> <code>--get-entries</code></p>
<dl>
<dd> List all entries of the ipset.</dd></dl>
<p> [<code>--permanent</code>] <code>--ipset</code>=<i>ipset</i> <code>--add-entries-from-file</code>=<i>filename</i></p>
<dl>
<dd> Add a new entries to the ipset from the file. For all entries that are listed in the file but already in the ipset, a warning will be printed. </dd>
<p> The file should contain an entry per line. Lines starting with an hash or semicolon are ignored. Also empty lines.</dl>
<p> [<code>--permanent</code>] <code>--ipset</code>=<i>ipset</i> <code>--remove-entries-from-file</code>=<i>filename</i></p>
<dl>
<dd> Remove existing entries from the ipset from the file. For all entries that are listed in the file but not in the ipset, a warning will be printed. </dd>
<p> The file should contain an entry per line. Lines starting with an hash or semicolon are ignored. Also empty lines.</dl>
<p> <code>--permanent</code> <code>--path-ipset=</code><i>ipset</i></p>
<dl>
<dd> Print path of the ipset configuration file.</dd></dl>
<h3>Service Options</h3>
<p> Options in this section affect only one particular service. </p>
<p> [<code>--permanent</code>] <code>--info-service=</code><i>service</i></p>
<dl>
<dd> Print information about the service <i>service</i>. The output format is: </dd>
<dl>
<dd>
<pre>
<i>service</i>
  ports: <i>port1</i> ..
  protocols: <i>protocol1</i> ..
  source-ports: <i>source-port1</i> ..
  modules: <i>module1</i> ..
  destination: <i>ipv1</i>:<i>address1</i> ..
</pre>
</dd></dl>
</dl>
<p> The following options are only usable in the permanent configuration. </p>
<p> <code>--permanent</code> <code>--new-service</code>=<i>service</i></p>
<dl>
<dd> Add a new permanent and empty service.</dd></dl>
<p> <code>--permanent</code> <code>--new-service-from-file</code>=<i>filename</i> [<code>--name</code>=<i>service</i>]</p>
<dl>
<dd> Add a new permanent service from a prepared service file with an optional name override.</dd></dl>
<p> <code>--permanent</code> <code>--delete-service</code>=<i>service</i></p>
<dl>
<dd> Delete an existing permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--load-service-defaults</code>=<i>service</i></p>
<dl>
<dd> Load service default settings or report NO_DEFAULTS error.</dd></dl>
<p> <code>--permanent</code> <code>--path-service=</code><i>service</i></p>
<dl>
<dd> Print path of the service configuration file.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--set-description</code>=<i>description</i></p>
<dl>
<dd> Set new description to service</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--get-description</code></p>
<dl>
<dd> Print description for service</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--set-short</code>=<i>description</i></p>
<dl>
<dd> Set short description to service</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--get-short</code></p>
<dl>
<dd> Print short description for service</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--add-port</code>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<dl>
<dd> Add a new port to the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--remove-port</code>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<dl>
<dd> Remove a port from the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--query-port</code>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<dl>
<dd> Return wether the port has been added to the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--get-ports</code></p>
<dl>
<dd> List ports added to the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--add-protocol</code>=<i>protocol</i></p>
<dl>
<dd> Add a new protocol to the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--remove-protocol</code>=<i>protocol</i></p>
<dl>
<dd> Remove a protocol from the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--query-protocol</code>=<i>protocol</i></p>
<dl>
<dd> Return wether the protocol has been added to the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--get-protocols</code></p>
<dl>
<dd> List protocols added to the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--add-source-port</code>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<dl>
<dd> Add a new source port to the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--remove-source-port</code>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<dl>
<dd> Remove a source port from the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--query-source-port</code>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<dl>
<dd> Return wether the source port has been added to the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--get-source-ports</code></p>
<dl>
<dd> List source ports added to the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--add-module</code>=<i>module</i></p>
<dl>
<dd> Add a new module to the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--remove-module</code>=<i>module</i></p>
<dl>
<dd> Remove a module from the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--query-module</code>=<i>module</i></p>
<dl>
<dd> Return wether the module has been added to the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--get-modules</code></p>
<dl>
<dd> List modules added to the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--set-destination</code>=<i>ipv</i>:<i>address</i>[/<i>mask</i>]</p>
<dl>
<dd> Set destination for ipv to address[/mask] in the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--remove-destination</code>=<i>ipv</i></p>
<dl>
<dd> Remove the destination for ipv from the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--query-destination</code>=<i>ipv</i>:<i>address</i>[/<i>mask</i>]</p>
<dl>
<dd> Return wether the destination ipv to address[/mask] has been set in the permanent service.</dd></dl>
<p> <code>--permanent</code> <code>--service</code>=<i>service</i> <code>--get-destinations</code></p>
<dl>
<dd> List destinations added to the permanent service.</dd></dl>
<h3>Helper Options</h3>
<p> Options in this section affect only one particular helper. </p>
<p> [<code>--permanent</code>] <code>--info-helper=</code><i>helper</i></p>
<dl>
<dd> Print information about the helper <i>helper</i>. The output format is: </dd>
<dl>
<dd>
<pre>
<i>helper</i>
  family: <i>family</i>
  module: <i>module</i>
  ports: <i>port1</i> ..
</pre>
</dd></dl>
</dl>
<p> The following options are only usable in the permanent configuration. </p>
<p> <code>--permanent</code> <code>--new-helper</code>=<i>helper</i> <code>--module</code>=<i>nf_conntrack_module</i> [<code>--family</code>=<i>ipv4</i>|<i>ipv6</i>]</p>
<dl>
<dd> Add a new permanent helper with module and optionally family defined.</dd></dl>
<p> <code>--permanent</code> <code>--new-helper-from-file</code>=<i>filename</i> [<code>--name</code>=<i>helper</i>]</p>
<dl>
<dd> Add a new permanent helper from a prepared helper file with an optional name override.</dd></dl>
<p> <code>--permanent</code> <code>--delete-helper</code>=<i>helper</i></p>
<dl>
<dd> Delete an existing permanent helper.</dd></dl>
<p> <code>--permanent</code> <code>--load-helper-defaults</code>=<i>helper</i></p>
<dl>
<dd> Load helper default settings or report NO_DEFAULTS error.</dd></dl>
<p> <code>--permanent</code> <code>--path-helper=</code><i>helper</i></p>
<dl>
<dd> Print path of the helper configuration file.</dd></dl>
<p> [<code>--permanent</code>] <code>--get-helpers</code></p>
<dl>
<dd> Print predefined helpers as a space separated list.</dd></dl>
<p> <code>--permanent</code> <code>--helper</code>=<i>helper</i> <code>--set-description</code>=<i>description</i></p>
<dl>
<dd> Set new description to helper</dd></dl>
<p> <code>--permanent</code> <code>--helper</code>=<i>helper</i> <code>--get-description</code></p>
<dl>
<dd> Print description for helper</dd></dl>
<p> <code>--permanent</code> <code>--helper</code>=<i>helper</i> <code>--set-short</code>=<i>description</i></p>
<dl>
<dd> Set short description to helper</dd></dl>
<p> <code>--permanent</code> <code>--helper</code>=<i>helper</i> <code>--get-short</code></p>
<dl>
<dd> Print short description for helper</dd></dl>
<p> <code>--permanent</code> <code>--helper</code>=<i>helper</i> <code>--add-port</code>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<dl>
<dd> Add a new port to the permanent helper.</dd></dl>
<p> <code>--permanent</code> <code>--helper</code>=<i>helper</i> <code>--remove-port</code>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<dl>
<dd> Remove a port from the permanent helper.</dd></dl>
<p> <code>--permanent</code> <code>--helper</code>=<i>helper</i> <code>--query-port</code>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<dl>
<dd> Return wether the port has been added to the permanent helper.</dd></dl>
<p> <code>--permanent</code> <code>--helper</code>=<i>helper</i> <code>--get-ports</code></p>
<dl>
<dd> List ports added to the permanent helper.</dd></dl>
<p> <code>--permanent</code> <code>--helper</code>=<i>helper</i> <code>--set-module</code>=<i>description</i></p>
<dl>
<dd> Set module description for helper</dd></dl>
<p> <code>--permanent</code> <code>--helper</code>=<i>helper</i> <code>--get-module</code></p>
<dl>
<dd> Print module description for helper</dd></dl>
<p> <code>--permanent</code> <code>--helper</code>=<i>helper</i> <code>--set-family</code>=<i>description</i></p>
<dl>
<dd> Set family description for helper</dd></dl>
<p> <code>--permanent</code> <code>--helper</code>=<i>helper</i> <code>--get-family</code></p>
<dl>
<dd> Print family description of helper</dd></dl>
<h3>Internet Control Message Protocol (ICMP) type Options</h3>
<p> Options in this section affect only one particular icmptype. </p>
<p> [<code>--permanent</code>] <code>--info-icmptype=</code><i>icmptype</i></p>
<dl>
<dd> Print information about the icmptype <i>icmptype</i>. The output format is: </dd>
<dl>
<dd>
<pre>
<i>icmptype</i>
  destination: <i>ipv1</i> ..
</pre>
</dd></dl>
</dl>
<p> The following options are only usable in the permanent configuration. </p>
<p> <code>--permanent</code> <code>--new-icmptype</code>=<i>icmptype</i></p>
<dl>
<dd> Add a new permanent and empty icmptype.</dd></dl>
<p> <code>--permanent</code> <code>--new-icmptype-from-file</code>=<i>filename</i> [<code>--name</code>=<i>icmptype</i>]</p>
<dl>
<dd> Add a new permanent icmptype from a prepared icmptype file with an optional name override.</dd></dl>
<p> <code>--permanent</code> <code>--delete-icmptype</code>=<i>icmptype</i></p>
<dl>
<dd> Delete an existing permanent icmptype.</dd></dl>
<p> <code>--permanent</code> <code>--load-icmptype-defaults</code>=<i>icmptype</i></p>
<dl>
<dd> Load icmptype default settings or report NO_DEFAULTS error.</dd></dl>
<p> <code>--permanent</code> <code>--icmptype</code>=<i>icmptype</i> <code>--set-description</code>=<i>description</i></p>
<dl>
<dd> Set new description to icmptype</dd></dl>
<p> <code>--permanent</code> <code>--icmptype</code>=<i>icmptype</i> <code>--get-description</code></p>
<dl>
<dd> Print description for icmptype</dd></dl>
<p> <code>--permanent</code> <code>--icmptype</code>=<i>icmptype</i> <code>--set-short</code>=<i>description</i></p>
<dl>
<dd> Set short description to icmptype</dd></dl>
<p> <code>--permanent</code> <code>--icmptype</code>=<i>icmptype</i> <code>--get-short</code></p>
<dl>
<dd> Print short description for icmptype</dd></dl>
<p> <code>--permanent</code> <code>--icmptype</code>=<i>icmptype</i> <code>--add-destination</code>=<i>ipv</i></p>
<dl>
<dd> Enable destination for ipv in permanent icmptype. ipv is one of <i>ipv4</i> or <i>ipv6</i>.</dd></dl>
<p> <code>--permanent</code> <code>--icmptype</code>=<i>icmptype</i> <code>--remove-destination</code>=<i>ipv</i></p>
<dl>
<dd> Disable destination for ipv in permanent icmptype. ipv is one of <i>ipv4</i> or <i>ipv6</i>.</dd></dl>
<p> <code>--permanent</code> <code>--icmptype</code>=<i>icmptype</i> <code>--query-destination</code>=<i>ipv</i></p>
<dl>
<dd> Return whether destination for ipv is enabled in permanent icmptype. ipv is one of <i>ipv4</i> or <i>ipv6</i>.</dd></dl>
<p> <code>--permanent</code> <code>--icmptype</code>=<i>icmptype</i> <code>--get-destinations</code></p>
<dl>
<dd> List destinations in permanent icmptype.</dd></dl>
<p> <code>--permanent</code> <code>--path-icmptype=</code><i>icmptype</i></p>
<dl>
<dd> Print path of the icmptype configuration file.</dd></dl>
<h3>Direct Options</h3>
<p> The direct options give a more direct access to the firewall. These options require user to know basic iptables concepts, i.e. <i>table</i> (filter/mangle/nat/&#8230;), <i>chain</i> (INPUT/OUTPUT/FORWARD/&#8230;), <i>commands</i> (-A/-D/-I/&#8230;), <i>parameters</i> (-p/-s/-d/-j/&#8230;) and <i>targets</i> (ACCEPT/DROP/REJECT/&#8230;). </p>
<p> Direct options should be used only as a last resort when it&#8217;s not possible to use for example <code>--add-service</code>=<i>service</i> or <code>--add-rich-rule</code>=&#8217;<i>rule</i>&#8216;. </p>
<p> The first argument of each option has to be <i>ipv4</i> or <i>ipv6</i> or <i>eb</i>. With <i>ipv4</i> it will be for IPv4 (<code><a href="/docs/linux/man/8-iptables/">iptables</a></code>(8)), with <i>ipv6</i> for IPv6 (<code><a href="/docs/linux/man/8-ip6tables/">ip6tables</a></code>(8)) and with <i>eb</i> for ethernet bridges (<code><a href="/docs/linux/man/8-ebtables/">ebtables</a></code>(8)). </p>
<p> [<code>--permanent</code>] <code>--direct</code> <code>--get-all-chains</code></p>
<dl>
<dd> Get all chains added to all tables. This option concerns only chains previously added with <code>--direct --add-chain</code>.</dd></dl>
<p> [<code>--permanent</code>] <code>--direct</code> <code>--get-chains</code> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i></p>
<dl>
<dd> Get all chains added to table <i>table</i> as a space separated list. This option concerns only chains previously added with <code>--direct --add-chain</code>.</dd></dl>
<p> [<code>--permanent</code>] <code>--direct</code> <code>--add-chain</code> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i></p>
<dl>
<dd> Add a new chain with name <i>chain</i> to table <i>table</i>. Make sure there&#8217;s no other chain with this name already. </dd>
<p> There already exist basic chains to use with direct options, for example <i>INPUT_direct</i> chain (see <i>iptables-save | grep direct</i> output for all of them). These chains are jumped into before chains for zones, i.e. every rule put into <i>INPUT_direct</i> will be checked before rules in zones.</dl>
<p> [<code>--permanent</code>] <code>--direct</code> <code>--remove-chain</code> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i></p>
<dl>
<dd> Remove chain with name <i>chain</i> from table <i>table</i>. Only chains previously added with <code>--direct --add-chain</code> can be removed this way.</dd></dl>
<p> [<code>--permanent</code>] <code>--direct</code> <code>--query-chain</code> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i></p>
<dl>
<dd> Return whether a chain with name <i>chain</i> exists in table <i>table</i>. Returns 0 if true, 1 otherwise. This option concerns only chains previously added with <code>--direct --add-chain</code>.</dd></dl>
<p> [<code>--permanent</code>] <code>--direct</code> <code>--get-all-rules</code></p>
<dl>
<dd> Get all rules added to all chains in all tables as a newline separated list of the priority and arguments. This option concerns only rules previously added with <code>--direct --add-rule</code>.</dd></dl>
<p> [<code>--permanent</code>] <code>--direct</code> <code>--get-rules</code> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i></p>
<dl>
<dd> Get all rules added to chain <i>chain</i> in table <i>table</i> as a newline separated list of the priority and arguments. This option concerns only rules previously added with <code>--direct --add-rule</code>.</dd></dl>
<p> [<code>--permanent</code>] <code>--direct</code> <code>--add-rule</code> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i> <i>priority</i> <i>args</i></p>
<dl>
<dd> Add a rule with the arguments <i>args</i> to chain <i>chain</i> in table <i>table</i> with priority <i>priority</i>. </dd>
<p> The <i>priority</i> is used to order rules. Priority 0 means add rule on top of the chain, with a higher priority the rule will be added further down. Rules with the same priority are on the same level and the order of these rules is not fixed and may change. If you want to make sure that a rule will be added after another one, use a low priority for the first and a higher for the following.</dl>
<p> [<code>--permanent</code>] <code>--direct</code> <code>--remove-rule</code> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i> <i>priority</i> <i>args</i></p>
<dl>
<dd> Remove a rule with <i>priority</i> and the arguments <i>args</i> from chain <i>chain</i> in table <i>table</i>. Only rules previously added with <code>--direct --add-rule</code> can be removed this way.</dd></dl>
<p> [<code>--permanent</code>] <code>--direct</code> <code>--remove-rules</code> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i></p>
<dl>
<dd> Remove all rules in the chain with name <i>chain</i> exists in table <i>table</i>. This option concerns only rules previously added with <code>--direct --add-rule</code> in this chain.</dd></dl>
<p> [<code>--permanent</code>] <code>--direct</code> <code>--query-rule</code> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i> <i>priority</i> <i>args</i></p>
<dl>
<dd> Return whether a rule with <i>priority</i> and the arguments <i>args</i> exists in chain <i>chain</i> in table <i>table</i>. Returns 0 if true, 1 otherwise. This option concerns only rules previously added with <code>--direct --add-rule</code>.</dd></dl>
<p> <code>--direct</code> <code>--passthrough</code> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>args</i></p>
<dl>
<dd> Pass a command through to the firewall. <i>args</i> can be all <code>iptables</code>, <code>ip6tables</code> and <code>ebtables</code> command line arguments. This command is untracked, which means that firewalld is not able to provide information about this command later on, also not a listing of the untracked passthoughs.</dd></dl>
<p> [<code>--permanent</code>] <code>--direct</code> <code>--get-all-passthroughs</code></p>
<dl>
<dd> Get all passthrough rules as a newline separated list of the ipv value and arguments.</dd></dl>
<p> [<code>--permanent</code>] <code>--direct</code> <code>--get-passthroughs</code> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> }</p>
<dl>
<dd> Get all passthrough rules for the ipv value as a newline separated list of the priority and arguments.</dd></dl>
<p> [<code>--permanent</code>] <code>--direct</code> <code>--add-passthrough</code> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>args</i></p>
<dl>
<dd> Add a passthrough rule with the arguments <i>args</i> for the ipv value.</dd></dl>
<p> [<code>--permanent</code>] <code>--direct</code> <code>--remove-passthrough</code> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>args</i></p>
<dl>
<dd> Remove a passthrough rule with the arguments <i>args</i> for the ipv value.</dd></dl>
<p> [<code>--permanent</code>] <code>--direct</code> <code>--query-passthrough</code> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>args</i></p>
<dl>
<dd> Return whether a passthrough rule with the arguments <i>args</i> exists for the ipv value. Returns 0 if true, 1 otherwise.</dd></dl>
<h3>Lockdown Options</h3>
<p> Local applications or services are able to change the firewall configuration if they are running as root (example: libvirt) or are authenticated using PolicyKit. With this feature administrators can lock the firewall configuration so that only applications on lockdown whitelist are able to request firewall changes. </p>
<p> The lockdown access check limits D-Bus methods that are changing firewall rules. Query, list and get methods are not limited. </p>
<p> The lockdown feature is a very light version of user and application policies for firewalld and is turned off by default. </p>
<p> <code>--lockdown-on</code></p>
<dl>
<dd> Enable lockdown. Be careful &#8211; if firewall-cmd is not on lockdown whitelist when you enable lockdown you won&#8217;t be able to disable it again with firewall-cmd, you would need to edit firewalld.conf. </dd>
<p> This is a runtime and permanent change.</dl>
<p> <code>--lockdown-off</code></p>
<dl>
<dd> Disable lockdown. </dd>
<p> This is a runtime and permanent change.</dl>
<p> <code>--query-lockdown</code></p>
<dl>
<dd> Query whether lockdown is enabled. Returns 0 if lockdown is enabled, 1 otherwise.</dd></dl>
<h3>Lockdown Whitelist Options</h3>
<p> The lockdown whitelist can contain <i>commands</i>, <i>contexts</i>, <i>users</i> and <i>user ids</i>. </p>
<p> If a command entry on the whitelist ends with an asterisk &#8216;*&#8217;, then all command lines starting with the command will match. If the &#8216;*&#8217; is not there the absolute command inclusive arguments must match. </p>
<p> Commands for user root and others is not always the same. Example: As root <code>/bin/firewall-cmd</code> is used, as a normal user <code>/usr/bin/firewall-cmd</code> is be used on Fedora. </p>
<p> The context is the security (SELinux) context of a running application or service. To get the context of a running application use <code>ps -e --context</code>. </p>
<p> <code>Warning:</code> If the context is unconfined, then this will open access for more than the desired application. </p>
<p> The lockdown whitelist entries are checked in the following order:</p>
<dl>
<dd> 1. <i>context</i></dd></dl>
<dl>
<dd> 2. <i>uid</i></dd></dl>
<dl>
<dd> 3. <i>user</i></dd></dl>
<dl>
<dd> 4. <i>command</i></dd></dl>
<p> [<code>--permanent</code>] <code>--list-lockdown-whitelist-commands</code></p>
<dl>
<dd> List all command lines that are on the whitelist.</dd></dl>
<p> [<code>--permanent</code>] <code>--add-lockdown-whitelist-command</code>=<i>command</i></p>
<dl>
<dd> Add the <i>command</i> to the whitelist.</dd></dl>
<p> [<code>--permanent</code>] <code>--remove-lockdown-whitelist-command</code>=<i>command</i></p>
<dl>
<dd> Remove the <i>command</i> from the whitelist.</dd></dl>
<p> [<code>--permanent</code>] <code>--query-lockdown-whitelist-command</code>=<i>command</i></p>
<dl>
<dd> Query whether the <i>command</i> is on the whitelist. Returns 0 if true, 1 otherwise.</dd></dl>
<p> [<code>--permanent</code>] <code>--list-lockdown-whitelist-contexts</code></p>
<dl>
<dd> List all contexts that are on the whitelist.</dd></dl>
<p> [<code>--permanent</code>] <code>--add-lockdown-whitelist-context</code>=<i>context</i></p>
<dl>
<dd> Add the context <i>context</i> to the whitelist.</dd></dl>
<p> [<code>--permanent</code>] <code>--remove-lockdown-whitelist-context</code>=<i>context</i></p>
<dl>
<dd> Remove the <i>context</i> from the whitelist.</dd></dl>
<p> [<code>--permanent</code>] <code>--query-lockdown-whitelist-context</code>=<i>context</i></p>
<dl>
<dd> Query whether the <i>context</i> is on the whitelist. Returns 0 if true, 1 otherwise.</dd></dl>
<p> [<code>--permanent</code>] <code>--list-lockdown-whitelist-uids</code></p>
<dl>
<dd> List all user ids that are on the whitelist.</dd></dl>
<p> [<code>--permanent</code>] <code>--add-lockdown-whitelist-uid</code>=<i>uid</i></p>
<dl>
<dd> Add the user id <i>uid</i> to the whitelist.</dd></dl>
<p> [<code>--permanent</code>] <code>--remove-lockdown-whitelist-uid</code>=<i>uid</i></p>
<dl>
<dd> Remove the user id <i>uid</i> from the whitelist.</dd></dl>
<p> [<code>--permanent</code>] <code>--query-lockdown-whitelist-uid</code>=<i>uid</i></p>
<dl>
<dd> Query whether the user id <i>uid</i> is on the whitelist. Returns 0 if true, 1 otherwise.</dd></dl>
<p> [<code>--permanent</code>] <code>--list-lockdown-whitelist-users</code></p>
<dl>
<dd> List all user names that are on the whitelist.</dd></dl>
<p> [<code>--permanent</code>] <code>--add-lockdown-whitelist-user</code>=<i>user</i></p>
<dl>
<dd> Add the user name <i>user</i> to the whitelist.</dd></dl>
<p> [<code>--permanent</code>] <code>--remove-lockdown-whitelist-user</code>=<i>user</i></p>
<dl>
<dd> Remove the user name <i>user</i> from the whitelist.</dd></dl>
<p> [<code>--permanent</code>] <code>--query-lockdown-whitelist-user</code>=<i>user</i></p>
<dl>
<dd> Query whether the user name <i>user</i> is on the whitelist. Returns 0 if true, 1 otherwise.</dd></dl>
<h3>Panic Options</h3>
<p> <code>--panic-on</code></p>
<dl>
<dd> Enable panic mode. All incoming and outgoing packets are dropped, active connections will expire. Enable this only if there are serious problems with your network environment. For example if the machine is getting hacked in. </dd>
<p> This is a runtime only change.</dl>
<p> <code>--panic-off</code></p>
<dl>
<dd> Disable panic mode. After disabling panic mode established connections might work again, if panic mode was enabled for a short period of time. </dd>
<p> This is a runtime only change.</dl>
<p> <code>--query-panic</code></p>
<dl>
<dd> Returns 0 if panic mode is enabled, 1 otherwise.</dd></dl>
<h2>EXAMPLES</h2>
<p> For more examples see m[blue]<code><a rel="nofollow" href="http://fedoraproject.org/wiki/FirewallD">http://fedoraproject.org/wiki/FirewallD</a></code>m[]</p>
<h3>Example 1</h3>
<p> Enable http service in default zone. This is runtime only change, i.e. effective until restart. </p>
<dl>
<dd>
<pre>
firewall-cmd --add-service=http
</pre>
</dd></dl>
<h3>Example 2</h3>
<p> Enable port 443/tcp immediately and permanently in default zone. To make the change effective immediately and also after restart we need two commands. The first command makes the change in runtime configuration, i.e. makes it effective immediately, until restart. The second command makes the change in permanent configuration, i.e. makes it effective after restart. </p>
<dl>
<dd>
<pre>
firewall-cmd --add-port=443/tcp
firewall-cmd --permanent --add-port=443/tcp
</pre>
</dd></dl>
<h2>EXIT CODES</h2>
<p> On success 0 is returned. On failure the output is red colored and exit code is either 2 in case of wrong command-line option usage or one of the following error codes in other cases: </p>
<table BORDER>
<tr VALIGN=top>
<td><code> String </code></td>
<td ALIGN=right><code> Code </code>
</td>
</tr>
<tr VALIGN=top>
<td> ALREADY_ENABLED </td>
<td ALIGN=right> 11
</td>
</tr>
<tr VALIGN=top>
<td> NOT_ENABLED </td>
<td ALIGN=right> 12
</td>
</tr>
<tr VALIGN=top>
<td> COMMAND_FAILED </td>
<td ALIGN=right> 13
</td>
</tr>
<tr VALIGN=top>
<td> NO_IPV6_NAT </td>
<td ALIGN=right> 14
</td>
</tr>
<tr VALIGN=top>
<td> PANIC_MODE </td>
<td ALIGN=right> 15
</td>
</tr>
<tr VALIGN=top>
<td> ZONE_ALREADY_SET </td>
<td ALIGN=right> 16
</td>
</tr>
<tr VALIGN=top>
<td> UNKNOWN_INTERFACE </td>
<td ALIGN=right> 17
</td>
</tr>
<tr VALIGN=top>
<td> ZONE_CONFLICT </td>
<td ALIGN=right> 18
</td>
</tr>
<tr VALIGN=top>
<td> BUILTIN_CHAIN </td>
<td ALIGN=right> 19
</td>
</tr>
<tr VALIGN=top>
<td> EBTABLES_NO_REJECT </td>
<td ALIGN=right> 20
</td>
</tr>
<tr VALIGN=top>
<td> NOT_OVERLOADABLE </td>
<td ALIGN=right> 21
</td>
</tr>
<tr VALIGN=top>
<td> NO_DEFAULTS </td>
<td ALIGN=right> 22
</td>
</tr>
<tr VALIGN=top>
<td> BUILTIN_ZONE </td>
<td ALIGN=right> 23
</td>
</tr>
<tr VALIGN=top>
<td> BUILTIN_SERVICE </td>
<td ALIGN=right> 24
</td>
</tr>
<tr VALIGN=top>
<td> BUILTIN_ICMPTYPE </td>
<td ALIGN=right> 25
</td>
</tr>
<tr VALIGN=top>
<td> NAME_CONFLICT </td>
<td ALIGN=right> 26
</td>
</tr>
<tr VALIGN=top>
<td> NAME_MISMATCH </td>
<td ALIGN=right> 27
</td>
</tr>
<tr VALIGN=top>
<td> PARSE_ERROR </td>
<td ALIGN=right> 28
</td>
</tr>
<tr VALIGN=top>
<td> ACCESS_DENIED </td>
<td ALIGN=right> 29
</td>
</tr>
<tr VALIGN=top>
<td> UNKNOWN_SOURCE </td>
<td ALIGN=right> 30
</td>
</tr>
<tr VALIGN=top>
<td> RT_TO_PERM_FAILED </td>
<td ALIGN=right> 31
</td>
</tr>
<tr VALIGN=top>
<td> IPSET_WITH_TIMEOUT </td>
<td ALIGN=right> 32
</td>
</tr>
<tr VALIGN=top>
<td> BUILTIN_IPSET </td>
<td ALIGN=right> 33
</td>
</tr>
<tr VALIGN=top>
<td> ALREADY_SET </td>
<td ALIGN=right> 34
</td>
</tr>
<tr VALIGN=top>
<td> MISSING_IMPORT </td>
<td ALIGN=right> 35
</td>
</tr>
<tr VALIGN=top>
<td> DBUS_ERROR </td>
<td ALIGN=right> 36
</td>
</tr>
<tr VALIGN=top>
<td> BUILTIN_HELPER </td>
<td ALIGN=right> 37
</td>
</tr>
<tr VALIGN=top>
<td> NOT_APPLIED </td>
<td ALIGN=right> 38
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_ACTION </td>
<td ALIGN=right> 100
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_SERVICE </td>
<td ALIGN=right> 101
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_PORT </td>
<td ALIGN=right> 102
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_PROTOCOL </td>
<td ALIGN=right> 103
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_INTERFACE </td>
<td ALIGN=right> 104
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_ADDR </td>
<td ALIGN=right> 105
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_FORWARD </td>
<td ALIGN=right> 106
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_ICMPTYPE </td>
<td ALIGN=right> 107
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_TABLE </td>
<td ALIGN=right> 108
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_CHAIN </td>
<td ALIGN=right> 109
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_TARGET </td>
<td ALIGN=right> 110
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_IPV </td>
<td ALIGN=right> 111
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_ZONE </td>
<td ALIGN=right> 112
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_PROPERTY </td>
<td ALIGN=right> 113
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_VALUE </td>
<td ALIGN=right> 114
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_OBJECT </td>
<td ALIGN=right> 115
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_NAME </td>
<td ALIGN=right> 116
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_FILENAME </td>
<td ALIGN=right> 117
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_DIRECTORY </td>
<td ALIGN=right> 118
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_TYPE </td>
<td ALIGN=right> 119
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_SETTING </td>
<td ALIGN=right> 120
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_DESTINATION </td>
<td ALIGN=right> 121
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_RULE </td>
<td ALIGN=right> 122
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_LIMIT </td>
<td ALIGN=right> 123
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_FAMILY </td>
<td ALIGN=right> 124
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_LOG_LEVEL </td>
<td ALIGN=right> 125
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_AUDIT_TYPE </td>
<td ALIGN=right> 126
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_MARK </td>
<td ALIGN=right> 127
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_CONTEXT </td>
<td ALIGN=right> 128
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_COMMAND </td>
<td ALIGN=right> 129
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_USER </td>
<td ALIGN=right> 130
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_UID </td>
<td ALIGN=right> 131
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_MODULE </td>
<td ALIGN=right> 132
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_PASSTHROUGH </td>
<td ALIGN=right> 133
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_MAC </td>
<td ALIGN=right> 134
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_IPSET </td>
<td ALIGN=right> 135
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_ENTRY </td>
<td ALIGN=right> 136
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_OPTION </td>
<td ALIGN=right> 137
</td>
</tr>
<tr VALIGN=top>
<td> INVALID_HELPER </td>
<td ALIGN=right> 138
</td>
</tr>
<tr VALIGN=top>
<td> MISSING_TABLE </td>
<td ALIGN=right> 200
</td>
</tr>
<tr VALIGN=top>
<td> MISSING_CHAIN </td>
<td ALIGN=right> 201
</td>
</tr>
<tr VALIGN=top>
<td> MISSING_PORT </td>
<td ALIGN=right> 202
</td>
</tr>
<tr VALIGN=top>
<td> MISSING_PROTOCOL </td>
<td ALIGN=right> 203
</td>
</tr>
<tr VALIGN=top>
<td> MISSING_ADDR </td>
<td ALIGN=right> 204
</td>
</tr>
<tr VALIGN=top>
<td> MISSING_NAME </td>
<td ALIGN=right> 205
</td>
</tr>
<tr VALIGN=top>
<td> MISSING_SETTING </td>
<td ALIGN=right> 206
</td>
</tr>
<tr VALIGN=top>
<td> MISSING_FAMILY </td>
<td ALIGN=right> 207
</td>
</tr>
<tr VALIGN=top>
<td> NOT_RUNNING </td>
<td ALIGN=right> 252
</td>
</tr>
<tr VALIGN=top>
<td> NOT_AUTHORIZED </td>
<td ALIGN=right> 253
</td>
</tr>
<tr VALIGN=top>
<td> UNKNOWN_ERROR </td>
<td ALIGN=right> 254
</td>
</tr>
</table>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-firewall-applet/">firewall-applet</a></code>(1), <code><a href="/docs/linux/man/1-firewalld/">firewalld</a></code>(1), <code><a href="/docs/linux/man/1-firewall-cmd/">firewall-cmd</a></code>(1), <code><a href="/docs/linux/man/1-firewall-config/">firewall-config</a></code>(1), <code><a href="/docs/linux/man/5-firewalld-conf/">firewalld.conf</a></code>(5), <code><a href="/docs/linux/man/5-firewalld-direct/">firewalld.direct</a></code>(5), <code><a href="/docs/linux/man/5-firewalld-dbus/">firewalld.dbus</a></code>(5), <code><a href="/docs/linux/man/5-firewalld-icmptype/">firewalld.icmptype</a></code>(5), <code><a href="/docs/linux/man/5-firewalld-lockdown-whitelist/">firewalld.lockdown-whitelist</a></code>(5), <code><a href="/docs/linux/man/1-firewall-offline-cmd/">firewall-offline-cmd</a></code>(1), <code><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></code>(5), <code><a href="/docs/linux/man/5-firewalld-service/">firewalld.service</a></code>(5), <code><a href="/docs/linux/man/5-firewalld-zone/">firewalld.zone</a></code>(5), <code><a href="/docs/linux/man/5-firewalld-zones/">firewalld.zones</a></code>(5), <code><a href="/docs/linux/man/5-firewalld-ipset/">firewalld.ipset</a></code>(5), <code><a href="/docs/linux/man/5-firewalld-helper/">firewalld.helper</a></code>(5)</p>
<h2>NOTES</h2>
<p> firewalld home page:</p>
<dl>
<dd> m[blue]<code><a rel="nofollow" href="http://www.firewalld.org">http://www.firewalld.org</a></code>m[]</dd></dl>
<p> More documentation with examples:</p>
<dl>
<dd> m[blue]<code><a rel="nofollow" href="http://fedoraproject.org/wiki/FirewallD">http://fedoraproject.org/wiki/FirewallD</a></code>m[]</dd></dl>
<h2>AUTHORS</h2>
<p> <code>Thomas Woerner</code> &lt;twoerner [at] redhat.com&gt;</p>
<dl>
<dd> Developer</dd></dl>
<p> <code>Jiri Popelka</code> &lt;jpopelka [at] redhat.com&gt;</p>
<dl>
<dd> Developer</dd></dl>
