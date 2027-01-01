---

title: "firewall-cmd(1)"
name: "firewall-cmd"
section: "1"
letter: "f"
url: "/docs/linux/man/1-firewall-cmd/"
description: "firewall-cmd – firewalld command line client"
---

<p>firewall-cmd – firewalld command line client</p> <h2>SYNOPSIS</h2>
<pre><code>firewall-cmd [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>firewall-cmd is the command line client of the firewalld daemon. It provides an interface to manage the runtime and permanent configurations.</p>
<p>The runtime configuration in firewalld is separated from the permanent configuration. This means that things can get changed in the runtime or permanent configuration.</p> <h2>OPTIONS</h2>
<p>Sequence options are the options that can be specified multiple times, the exit code is 0 if there is at least one item that succeeded. The <i>ALREADY_ENABLED</i> (11), <i>NOT_ENABLED</i> (12) and also <i>ZONE_ALREADY_SET</i> (16) errors are treated as succeeded. If there are issues while parsing the items, then these are treated as warnings and will not change the result as long as there is a succeeded one. Without any succeeded item, the exit code will depend on the error codes. If there is exactly one error code, then this is used. If there are more than one then <i>UNKNOWN_ERROR</i> (254) will be used.</p>
<p>The following options are supported:</p> <h3>General Options</h3>
<p><b>-h</b>, <b>--help</b></p>
<p>Prints a short help text and exits.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print the version string of firewalld. This option is not combinable with other options.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Do not print status messages.</p> <h3>Status Options</h3>
<p><b>--state</b></p>
<p>Check whether the firewalld daemon is active (i.e. running). Returns an exit code 0 if it is active, <i>RUNNING_BUT_FAILED</i> if failure occurred on startup, <i>NOT_RUNNING</i> otherwise. See the section called “EXIT CODES”. This will also print the state to <i>STDOUT</i>.</p>
<p><b>--reload</b></p>
<p>Reload firewall rules and keep state information. Current permanent configuration will become new runtime configuration, i.e. all runtime only changes done until reload are lost with reload if they have not been also in permanent configuration.</p><p>Note: If FlushAllOnReload=no, runtime changes applied via the direct interface are not affected and will therefore stay in place until firewalld daemon is restarted completely. For FlushAllOnReload, see <b><a href="/docs/linux/man/5-firewalld-conf/">firewalld.conf</a></b>(5).</p> <p><b>--complete-reload</b></p>
<p>Reload firewall completely, even netfilter kernel modules. This will most likely terminate active connections, because state information is lost. This option should only be used in case of severe firewall problems. For example if there are state information problems that no connection can be established with correct firewall rules.</p><p>Note: If FlushAllOnReload=no, runtime changes applied via the direct interface are not affected and will therefore stay in place until firewalld daemon is restarted completely. For FlushAllOnReload, see <b><a href="/docs/linux/man/5-firewalld-conf/">firewalld.conf</a></b>(5).</p> <p><b>--runtime-to-permanent</b></p>
<p>Save active runtime configuration and overwrite permanent configuration with it. The way this is supposed to work is that when configuring firewalld you do runtime changes only and once you're happy with the configuration and you tested that it works the way you want, you save the configuration to disk.</p>
<p><b>--check-config</b></p>
<p>Run checks on the permanent configuration. This includes XML validity and semantics.</p>
<p><b>--reset-to-defaults</b></p>
<p>Reset configuration to firewalld's default configuration.</p> <h3>Log Denied Options</h3>
<p><b>--get-log-denied</b></p>
<p>Print the log denied setting.</p>
<p><b>--set-log-denied</b>=<i>value</i></p>
<p>Add logging rules right before reject and drop rules in the INPUT, FORWARD and OUTPUT chains for the default rules and also final reject and drop rules in zones for the configured link-layer packet type. The possible values are: <i>all</i>, <i>unicast</i>, <i>broadcast</i>, <i>multicast</i> and <i>off</i>. The default setting is <i>off</i>, which disables the logging.</p><p>This is a runtime and permanent change and will also reload the firewall to be able to add the logging rules.</p> <h3>Permanent Options</h3>
<p><b>--permanent</b></p>
<p>The permanent option <b>--permanent</b> can be used to set options permanently. These changes are not effective immediately, only after service restart/reload or system reboot. Without the <b>--permanent</b> option, a change will only be part of the runtime configuration.</p><p>If you want to make a change in runtime and permanent configuration, use the same call with and without the <b>--permanent</b> option.</p>
<p>The <b>--permanent</b> option can be optionally added to all options further down where it is supported.</p> <h3>Zone Options</h3>
<p><b>--get-default-zone</b></p>
<p>Print default zone for connections and interfaces.</p>
<p><b>--set-default-zone</b>=<i>zone</i></p>
<p>Set default zone for connections and interfaces where no zone has been selected. Setting the default zone changes the zone for the connections or interfaces, that are using the default zone.</p><p>This is a runtime and permanent change.</p> <p><b>--get-active-zones</b></p>
<p>Print currently active zones altogether with interfaces and sources used in these zones. Active zones are zones, that have a binding to an interface or source. The output format is:</p> <pre><i>zone1</i>
  interfaces: <i>interface1</i> <i>interface2</i> ..
  sources: <i>source1</i> ..
<i>zone2</i>
  interfaces: <i>interface3</i> ..
<i>zone3</i>
  sources: <i>source2</i> ..
	      </pre> <p>If there are no interfaces or sources bound to the zone, the corresponding line will be omitted.</p> <p>[<b>--permanent</b>] <b>--get-zones</b></p>
<p>Print predefined zones as a space separated list.</p>
<p>[<b>--permanent</b>] <b>--get-services</b></p>
<p>Print predefined services as a space separated list.</p>
<p>[<b>--permanent</b>] <b>--get-icmptypes</b></p>
<p>Print predefined icmptypes as a space separated list.</p>
<p>[<b>--permanent</b>] <b>--get-zone-of-interface</b>=<i>interface</i></p>
<p>Print the name of the zone the <i>interface</i> is bound to or <i>no zone</i>.</p>
<p>[<b>--permanent</b>] <b>--get-zone-of-source</b>=<i>source</i>[/<i>mask</i>]|<i>MAC</i>|ipset:<i>ipset</i></p>
<p>Print the name of the zone the source is bound to or <i>no zone</i>.</p>
<p>[<b>--permanent</b>] <b>--info-zone=</b><b></b><i>zone</i></p>
<p>Print information about the zone <i>zone</i>. The output format is:</p> <pre><i>zone</i>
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
              </pre>  <p>[<b>--permanent</b>] <b>--list-all-zones</b></p>
<p>List everything added for or enabled in all zones. The output format is:</p> <pre><i>zone1</i>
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
              </pre>  <p><b>--permanent</b> <b>--new-zone</b>=<i>zone</i></p>
<p>Add a new permanent and empty zone.</p><p>Zone names must be alphanumeric and may additionally include characters: '_' and '-'.</p> <p><b>--permanent</b> <b>--new-zone-from-file</b>=<i>filename</i> [<b>--name</b>=<i>zone</i>]</p>
<p>Add a new permanent zone from a prepared zone file with an optional name override.</p>
<p><b>--permanent</b> <b>--delete-zone</b>=<i>zone</i></p>
<p>Delete an existing permanent zone.</p>
<p><b>--permanent</b> <b>--load-zone-defaults</b>=<i>zone</i></p>
<p>Load zone default settings or report NO_DEFAULTS error.</p>
<p><b>--permanent</b> <b>--path-zone=</b><b></b><i>zone</i></p>
<p>Print path of the zone configuration file.</p> <h3>Policy Options</h3>
<p>[<b>--permanent</b>] <b>--get-policies</b></p>
<p>Print predefined policies as a space separated list.</p>
<p>[<b>--permanent</b>] <b>--info-policy</b>=<i>policy</i></p>
<p>Print information about the policy <i>policy</i>.</p>
<p>[<b>--permanent</b>] <b>--list-all-policies</b></p>
<p>List everything added for or enabled in all policies.</p>
<p><b>--permanent</b> <b>--new-policy</b>=<i>policy</i></p>
<p>Add a new permanent policy.</p><p>Policy names must be alphanumeric and may additionally include characters: '_' and '-'.</p> <p><b>--permanent</b> <b>--new-policy-from-file</b>=<i>filename</i> [<b>--name</b>=<i>policy</i>]</p>
<p>Add a new permanent policy from a prepared policy file with an optional name override.</p>
<p><b>--permanent</b> <b>--path-policy</b>=<i>policy</i></p>
<p>Print path of the policy configuration file.</p>
<p><b>--permanent</b> <b>--delete-policy</b>=<i>policy</i></p>
<p>Delete an existing permanent policy.</p>
<p><b>--permanent</b> <b>--load-policy-defaults</b>=<i>policy</i></p>
<p>Load the shipped defaults for a policy. Only applies to policies shipped with firewalld. Does not apply to user defined policies.</p> <h3>Options to Adapt and Query Zones and Policies</h3>
<p>Options in this section affect only one particular zone or policy. If used with <b>--zone</b>=<i>zone</i> or <b>--policy</b>=<i>policy</i> option, they affect the specified zone or policy. If both options are omitted, they affect the default zone (see <b>--get-default-zone</b>).</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--list-all</b></p>
<p>List everything added or enabled.</p>
<p><b>--permanent</b> [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--get-target</b></p>
<p>Get the target.</p>
<p><b>--permanent</b> [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--set-target</b>=<i>target</i></p>
<p>Set the target.</p><p>For zones <i>target</i> is one of: <i>default</i>, <i>ACCEPT</i>, <i>DROP</i>, <i>REJECT</i></p>
<p>For policies <i>target</i> is one of: <i>CONTINUE</i>, <i>ACCEPT</i>, <i>DROP</i>, <i>REJECT</i></p>
<p><i>default</i> is similar to <i>REJECT</i>, but it implicitly allows ICMP packets.</p>
<p><i>ACCEPT</i> allows traffic to be forwarded from the zone, either to the same zone or other zones.</p> <p><b>--permanent</b> [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--set-description</b>=<i>description</i></p>
<p>Set description.</p>
<p><b>--permanent</b> [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--get-description</b></p>
<p>Print description.</p>
<p><b>--permanent</b> [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--set-short</b>=<i>description</i></p>
<p>Set short description.</p>
<p><b>--permanent</b> [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--get-short</b></p>
<p>Print short description.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--list-services</b></p>
<p>List services added as a space separated list.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--add-service</b>=<i>service</i> [<b>--timeout</b>=<i>timeval</i>]</p>
<p>Add a service. This option can be specified multiple times. If a timeout is supplied, the rule will be active for the specified amount of time and will be removed automatically afterwards. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>.</p><p>The service is one of the firewalld provided services. To get a list of the supported services, use <b>firewall-cmd --get-services</b>.</p>
<p>The <b>--timeout</b> option is not combinable with the <b>--permanent</b> option.</p>
<p><b>Note</b>: Some services define connection tracking helpers. Helpers that may operate in client mode (e.g. tftp) must be added to an outbound policy instead of a zone to take effect for clients. Otherwise the helper will not be applied to the outbound traffic. The related traffic, as defined by the connection tracking helper, on the return path (ingress) will be allowed by the stateful firewall rules.</p>
<p>An example of an outbound policy for connection tracking helpers:</p>
 <pre># firewall-cmd --permanent --new-policy clientConntrack
# firewall-cmd --permanent --policy clientConntrack --add-ingress-zone HOST
# firewall-cmd --permanent --policy clientConntrack --add-egress-zone ANY
# firewall-cmd --permanent --policy clientConntrack --add-service tftp
              </pre>  <p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--remove-service</b>=<i>service</i></p>
<p>Remove a service. This option can be specified multiple times.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--query-service</b>=<i>service</i></p>
<p>Return whether <i>service</i> has been added. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--list-ports</b></p>
<p>List ports added as a space separated list. A port is of the form <i>portid</i>[-<i>portid</i>]/<i>protocol</i>, it can be either a port and protocol pair or a port range with a protocol.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--add-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i> [<b>--timeout</b>=<i>timeval</i>]</p>
<p>Add the port. This option can be specified multiple times. If a timeout is supplied, the rule will be active for the specified amount of time and will be removed automatically afterwards. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>.</p><p>The port can either be a single port number or a port range <i>portid</i>-<i>portid</i>. The protocol can either be <i>tcp</i>, <i>udp</i>, <i>sctp</i> or <i>dccp</i>.</p>
<p>The <b>--timeout</b> option is not combinable with the <b>--permanent</b> option.</p> <p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--remove-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Remove the port. This option can be specified multiple times.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--query-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Return whether the port has been added. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--list-protocols</b></p>
<p>List protocols added as a space separated list.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--add-protocol</b>=<i>protocol</i> [<b>--timeout</b>=<i>timeval</i>]</p>
<p>Add the protocol. This option can be specified multiple times. If a timeout is supplied, the rule will be active for the specified amount of time and will be removed automatically afterwards. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>.</p><p>The protocol can be any protocol supported by the system. Please have a look at <i>/etc/protocols</i> for supported protocols.</p>
<p>The <b>--timeout</b> option is not combinable with the <b>--permanent</b> option.</p> <p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--remove-protocol</b>=<i>protocol</i></p>
<p>Remove the protocol. This option can be specified multiple times.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--query-protocol</b>=<i>protocol</i></p>
<p>Return whether the protocol has been added. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--list-source-ports</b></p>
<p>List source ports added as a space separated list. A port is of the form <i>portid</i>[-<i>portid</i>]/<i>protocol</i>.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--add-source-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i> [<b>--timeout</b>=<i>timeval</i>]</p>
<p>Add the source port. This option can be specified multiple times. If a timeout is supplied, the rule will be active for the specified amount of time and will be removed automatically afterwards. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>.</p><p>The port can either be a single port number or a port range <i>portid</i>-<i>portid</i>. The protocol can either be <i>tcp</i>, <i>udp</i>, <i>sctp</i> or <i>dccp</i>.</p>
<p>The <b>--timeout</b> option is not combinable with the <b>--permanent</b> option.</p> <p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--remove-source-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Remove the source port. This option can be specified multiple times.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--query-source-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Return whether the source port has been added. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--list-icmp-blocks</b></p>
<p>List Internet Control Message Protocol (ICMP) type blocks added as a space separated list.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--add-icmp-block</b>=<i>icmptype</i> [<b>--timeout</b>=<i>timeval</i>]</p>
<p>Add an ICMP block for <i>icmptype</i>. This option can be specified multiple times. If a timeout is supplied, the rule will be active for the specified amount of time and will be removed automatically afterwards. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>.</p><p>The <i>icmptype</i> is the one of the icmp types firewalld supports. To get a listing of supported icmp types: <b>firewall-cmd --get-icmptypes</b></p>
<p>The <b>--timeout</b> option is not combinable with the <b>--permanent</b> option.</p> <p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--remove-icmp-block</b>=<i>icmptype</i></p>
<p>Remove the ICMP block for <i>icmptype</i>. This option can be specified multiple times.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--query-icmp-block</b>=<i>icmptype</i></p>
<p>Return whether an ICMP block for <i>icmptype</i> has been added. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--list-forward-ports</b></p>
<p>List <i>IPv4</i> forward ports added as a space separated list.</p><p>For <i>IPv6</i> forward ports, please use the rich language.</p> <p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--add-forward-port</b>=port=<i>portid</i>[-<i>portid</i>]:proto=<i>protocol</i>[:toport=<i>portid</i>[-<i>portid</i>]][:toaddr=<i>address</i>[/<i>mask</i>]] [<b>--timeout</b>=<i>timeval</i>]</p>
<p>Add the <i>IPv4</i> forward port. This option can be specified multiple times. If a timeout is supplied, the rule will be active for the specified amount of time and will be removed automatically afterwards. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>.</p><p>The port can either be a single port number <i>portid</i> or a port range <i>portid</i>-<i>portid</i>. The protocol can either be <i>tcp</i>, <i>udp</i>, <i>sctp</i> or <i>dccp</i>. The destination address is a simple IP address.</p>
<p>The <b>--timeout</b> option is not combinable with the <b>--permanent</b> option.</p>
<p>For <i>IPv6</i> forward ports, please use the rich language.</p>
<p><i>Note:</i> IP forwarding will be implicitly enabled if <b>toaddr</b> is specified.</p>
<p><i>Note:</i> When this option is used with <b>--policy</b>, it's impossible for the firewall backend to determine the egress zone. See section <i>UNKNOWN DESTINATIONS</i> for more information.</p> <p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--remove-forward-port</b>=port=<i>portid</i>[-<i>portid</i>]:proto=<i>protocol</i>[:toport=<i>portid</i>[-<i>portid</i>]][:toaddr=<i>address</i>[/<i>mask</i>]]</p>
<p>Remove the <i>IPv4</i> forward port. This option can be specified multiple times.</p><p>For <i>IPv6</i> forward ports, please use the rich language.</p> <p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--query-forward-port</b>=port=<i>portid</i>[-<i>portid</i>]:proto=<i>protocol</i>[:toport=<i>portid</i>[-<i>portid</i>]][:toaddr=<i>address</i>[/<i>mask</i>]]</p>
<p>Return whether the <i>IPv4</i> forward port has been added. Returns 0 if true, 1 otherwise.</p><p>For <i>IPv6</i> forward ports, please use the rich language.</p> <p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--add-masquerade</b> [<b>--timeout</b>=<i>timeval</i>]</p>
<p>Enable <i>IPv4</i> masquerade. If a timeout is supplied, masquerading will be active for the specified amount of time. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>. Masquerading is useful if the machine is a router and machines connected over an interface in another zone should be able to use the first connection.</p><p>The <b>--timeout</b> option is not combinable with the <b>--permanent</b> option.</p>
<p>For <i>IPv6</i> masquerading, please use the rich language.</p>
<p><i>Note:</i> IP forwarding will be implicitly enabled.</p>
<p><i>Note (Linux &lt; 5.5):</i> For the iptables backend, a policy may not enable masquerade if an ingress zone has assigned interfaces. This restriction does not exist for the nftables backend, but does require Linux v5.5+ to function properly; otherwise it will silently fail.</p> <p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--remove-masquerade</b></p>
<p>Disable <i>IPv4</i> masquerade. If the masquerading was enabled with a timeout, it will be disabled also.</p><p>For <i>IPv6</i> masquerading, please use the rich language.</p> <p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--query-masquerade</b></p>
<p>Return whether <i>IPv4</i> masquerading has been enabled. Returns 0 if true, 1 otherwise.</p><p>For <i>IPv6</i> masquerading, please use the rich language.</p> <p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--list-rich-rules</b></p>
<p>List rich language rules added as a newline separated list.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--add-rich-rule</b>='<i>rule</i>' [<b>--timeout</b>=<i>timeval</i>]</p>
<p>Add rich language rule '<i>rule</i>'. This option can be specified multiple times. If a timeout is supplied, the <i>rule</i> will be active for the specified amount of time and will be removed automatically afterwards. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>.</p><p>For the rich language rule syntax, please have a look at <b><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></b>(5).</p>
<p>The <b>--timeout</b> option is not combinable with the <b>--permanent</b> option.</p> <p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--remove-rich-rule</b>='<i>rule</i>'</p>
<p>Remove rich language rule '<i>rule</i>'. This option can be specified multiple times.</p><p>For the rich language rule syntax, please have a look at <b><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></b>(5).</p> <p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--query-rich-rule</b>='<i>rule</i>'</p>
<p>Return whether a rich language rule '<i>rule</i>' has been added. Returns 0 if true, 1 otherwise.</p><p>For the rich language rule syntax, please have a look at <b><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></b>(5).</p> <h3>Options to Adapt and Query Zones</h3>
<p>Options in this section affect only one particular zone. If used with <b>--zone</b>=<i>zone</i> option, they affect the specified zone. If the option is omitted, they affect default zone (see <b>--get-default-zone</b>).</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] <b>--add-icmp-block-inversion</b></p>
<p>Enable ICMP block inversion.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] <b>--remove-icmp-block-inversion</b></p>
<p>Disable ICMP block inversion.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] <b>--query-icmp-block-inversion</b></p>
<p>Return whether ICMP block inversion is enabled. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] <b>--add-forward</b></p>
<p>Enable intra zone forwarding.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] <b>--remove-forward</b></p>
<p>Disable intra zone forwarding.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] <b>--query-forward</b></p>
<p>Return whether intra zone forwarding is enabled. Returns 0 if true, 1 otherwise.</p>
<p><b>--permanent</b> [<b>--zone</b>=<i>zone</i>] <b>--get-priority</b></p>
<p>Get the priority of the zone.</p>
<p><b>--permanent</b> [<b>--zone</b>=<i>zone</i>] <b>--set-priority</b></p>
<p>Set the zone's priority for packet classification. This will set both the ingress and egress priority.</p>
<p><b>--permanent</b> [<b>--zone</b>=<i>zone</i>] <b>--get-ingress-priority</b></p>
<p>Get the ingress priority of the zone.</p>
<p><b>--permanent</b> [<b>--zone</b>=<i>zone</i>] <b>--set-ingress-priority</b></p>
<p>Set the zone's ingress priority for packet classification.</p>
<p><b>--permanent</b> [<b>--zone</b>=<i>zone</i>] <b>--get-egress-priority</b></p>
<p>Get the egress priority of the zone.</p>
<p><b>--permanent</b> [<b>--zone</b>=<i>zone</i>] <b>--set-egress-priority</b></p>
<p>Set the zone's egress priority for packet classification.</p> <h3>Options to Adapt and Query Policies</h3>
<p>Options in this section affect only one particular policy. It's required to specify <b>--policy</b>=<i>policy</i> with these options.</p>
<p><b>--permanent</b> <b>--policy</b>=<i>policy</i> <b>--get-priority</b></p>
<p>Get the priority.</p>
<p><b>--permanent</b> <b>--policy</b>=<i>policy</i> <b>--set-priority</b>=<i>priority</i></p>
<p>Set the priority. The priority determines the relative ordering of policies. This is an integer value between -32768 and 32767 where -1 is the default value for new policies and 0 is reserved for internal use.</p><p>If a priority is &lt; 0, then the policy's rules will execute before all rules in all zones.</p>
<p>If a priority is &gt; 0, then the policy's rules will execute after all rules in all zones.</p> <p>[<b>--permanent</b>] <b>--policy</b>=<i>policy</i> <b>--list-ingress-zones</b></p>
<p>List ingress zones added as a space separated list.</p>
<p>[<b>--permanent</b>] <b>--policy</b>=<i>policy</i> <b>--add-ingress-zone</b>=<i>zone</i></p>
<p>Add an ingress zone. This option can be specified multiple times.</p><p>The ingress zone is one of the firewalld provided zones or one of the pseudo-zones: HOST, ANY.</p>
<p>HOST is used for traffic originating from the host machine, i.e. the host running firewalld.</p>
<p>ANY is used for traffic originating from any zone. This can be thought of as a wild card for zones. However it does not include traffic originating from the host machine - use HOST for that.</p> <p>[<b>--permanent</b>] <b>--policy</b>=<i>policy</i> <b>--remove-ingress-zone</b>=<i>zone</i></p>
<p>Remove an ingress zone. This option can be specified multiple times.</p>
<p>[<b>--permanent</b>] <b>--policy</b>=<i>policy</i> <b>--query-ingress-zone</b>=<i>zone</i></p>
<p>Return whether <i>zone</i> has been added. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--permanent</b>] <b>--policy</b>=<i>policy</i> <b>--list-egress-zones</b></p>
<p>List egress zones added as a space separated list.</p>
<p>[<b>--permanent</b>] <b>--policy</b>=<i>policy</i> <b>--add-egress-zone</b>=<i>zone</i></p>
<p>Add an egress zone. This option can be specified multiple times.</p><p>The egress zone is one of the firewalld provided zones or one of the pseudo-zones: HOST, ANY.</p>
<p>For clarification on HOST and ANY see option <b>--add-ingress-zone</b>.</p> <p>[<b>--permanent</b>] <b>--policy</b>=<i>policy</i> <b>--remove-egress-zone</b>=<i>zone</i></p>
<p>Remove an egress zone. This option can be specified multiple times.</p>
<p>[<b>--permanent</b>] <b>--policy</b>=<i>policy</i> <b>--query-egress-zone</b>=<i>zone</i></p>
<p>Return whether <i>zone</i> has been added. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--permanent</b>] <b>--policy</b>=<i>policy</i>|<b>--policy-set</b>=<i>policy-set</i> <b>--add-disable</b></p>
<p>Administratively disable a policy. A disabled policy will not activate.</p>
<p>[<b>--permanent</b>] <b>--policy</b>=<i>policy</i>|<b>--policy-set</b>=<i>policy-set</i> <b>--remove-disable</b></p>
<p>Remove the administratively disable from a policy. Allows a policy to activate.</p>
<p>[<b>--permanent</b>] <b>--policy</b>=<i>policy</i> <b>--query-disable</b></p>
<p>Return if the policy is administratively disabled.</p> <h3>Options to Handle Bindings of Interfaces</h3>
<p>Binding an interface to a zone means that this zone settings are used to restrict traffic via the interface.</p>
<p>Options in this section affect only one particular zone. If used with <b>--zone</b>=<i>zone</i> option, they affect the zone <i>zone</i>. If the option is omitted, they affect default zone (see <b>--get-default-zone</b>).</p>
<p>For a list of predefined zones use <b>firewall-cmd --get-zones</b>.</p>
<p>An interface name is a string up to 16 characters long, that may not contain <b>' '</b>, <b>'/'</b>, <b>'!'</b> and <b>'*'</b>.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] <b>--list-interfaces</b></p>
<p>List interfaces that are bound to zone <i>zone</i> as a space separated list. If zone is omitted, default zone will be used.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] <b>--add-interface</b>=<i>interface</i></p>
<p>Bind interface <i>interface</i> to zone <i>zone</i>. If zone is omitted, default zone will be used.</p><p>If the interface is under control of NetworkManager, it is at first connected to change the zone for the connection that is using the interface. If this fails, the zone binding is created in firewalld and the limitations below apply. For interfaces that are not under control of NetworkManager, firewalld tries to change the ZONE setting in the ifcfg file, if the file exists.</p>
<p>As a end user you don't need this in most cases, because NetworkManager (or legacy network service) adds interfaces into zones automatically (according to <b>ZONE=</b> option from ifcfg-<i>interface</i> file) if <i>NM_CONTROLLED=no</i> is not set. You should do it only if there's no /etc/sysconfig/network-scripts/ifcfg-<i>interface</i> file. If there is such file and you add interface to zone with this <b>--add-interface</b> option, make sure the zone is the same in both cases, otherwise the behavior would be undefined. Please also have a look at the <b><a href="/docs/linux/man/1-firewalld/">firewalld</a></b>(1) man page in the <i>Concepts</i> section. For permanent association of interface with a zone, see also 'How to set or change a zone for a connection?' in <b><a href="/docs/linux/man/5-firewalld-zones/">firewalld.zones</a></b>(5).</p> <p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] <b>--change-interface</b>=<i>interface</i></p>
<p>If the interface is under control of NetworkManager, it is at first connected to change the zone for the connection that is using the interface. If this fails, the zone binding is created in firewalld and the limitations below apply. For interfaces that are not under control of NetworkManager, firewalld tries to change the ZONE setting in the ifcfg file, if the file exists.</p><p>Change zone the interface <i>interface</i> is bound to to zone <i>zone</i>. It's basically <b>--remove-interface</b> followed by <b>--add-interface</b>. If the interface has not been bound to a zone before, it behaves like <b>--add-interface</b>. If zone is omitted, default zone will be used.</p> <p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] <b>--query-interface</b>=<i>interface</i></p>
<p>Query whether interface <i>interface</i> is bound to zone <i>zone</i>. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--permanent</b>] <b>--remove-interface</b>=<i>interface</i></p>
<p>If the interface is under control of NetworkManager, it is at first connected to change the zone for the connection that is using the interface. If this fails, the zone binding is created in firewalld and the limitations below apply.</p><p>For the addition or change of interfaces that are not under control of NetworkManager: firewalld tries to change the ZONE setting in the ifcfg file, if an ifcfg file exists that is using the interface.</p>
<p>Only for the removal of interfaces that are not under control of NetworkManager: firewalld is not trying to change the ZONE setting in the ifcfg file. This is needed to make sure that an ifdown of the interface will not result in a reset of the zone setting to the default zone. Only the zone binding is then removed in firewalld then.</p>
<p>Remove binding of interface <i>interface</i> from zone it was previously added to.</p> <h3>Options to Handle Bindings of Sources</h3>
<p>Binding a source to a zone means that this zone settings will be used to restrict traffic from this source.</p>
<p>A source address or address range is either an IP address or a network IP address with a mask for IPv4 or IPv6 or a MAC address or an ipset with the ipset: prefix. For IPv4, the mask can be a network mask or a plain number. For IPv6 the mask is a plain number. The use of host names is not supported.</p>
<p>Options in this section affect only one particular zone. If used with <b>--zone</b>=<i>zone</i> option, they affect the zone <i>zone</i>. If the option is omitted, they affect default zone (see <b>--get-default-zone</b>).</p>
<p>For a list of predefined zones use <b>firewall-cmd </b><b>[</b><b>--permanent</b>]<b> --get-zones</b>.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] <b>--list-sources</b></p>
<p>List sources that are bound to zone <i>zone</i> as a space separated list. If zone is omitted, default zone will be used.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] <b>--add-source</b>=<i>source</i>[/<i>mask</i>]|<i>MAC</i>|ipset:<i>ipset</i></p>
<p>Bind the source to zone <i>zone</i>. If zone is omitted, default zone will be used.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--change-source</b>=<i>source</i>[/<i>mask</i>]|<i>MAC</i>|ipset:<i>ipset</i></p>
<p>Change zone the source is bound to to zone <i>zone</i>. It's basically <b>--remove-source</b> followed by <b>--add-source</b>. If the source has not been bound to a zone before, it behaves like <b>--add-source</b>. If zone is omitted, default zone will be used.</p>
<p>[<b>--permanent</b>] [<b>--zone</b>=<i>zone</i>] <b>--query-source</b>=<i>source</i>[/<i>mask</i>]|<i>MAC</i>|ipset:<i>ipset</i></p>
<p>Query whether the source is bound to the zone <i>zone</i>. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--permanent</b>] <b>--remove-source</b>=<i>source</i>[/<i>mask</i>]|<i>MAC</i>|ipset:<i>ipset</i></p>
<p>Remove binding of the source from zone it was previously added to.</p> <h3>IPSet Options</h3>
<p><b>--get-ipset-types</b></p>
<p>Print the supported ipset types.</p>
<p><b>--permanent</b> <b>--new-ipset</b>=<i>ipset</i> <b>--type</b>=<i>type</i> [<b>--family</b>=<i>inet</i>|<i>inet6</i>] [<b>--option</b>=<i>key</i>[=<i>value</i>]]</p>
<p>Add a new permanent and empty ipset with specifying the type and optional the family and options like <i>timeout</i>, <i>hashsize</i> and <i>maxelem</i>. For more information please have a look at <b><a href="/docs/linux/man/8-ipset/">ipset</a></b>(8) man page.</p><p>ipset names must be alphanumeric and may additionally include characters: '_' and '-'.</p> <p><b>--permanent</b> <b>--new-ipset-from-file</b>=<i>filename</i> [<b>--name</b>=<i>ipset</i>]</p>
<p>Add a new permanent ipset from a prepared ipset file with an optional name override.</p>
<p><b>--permanent</b> <b>--delete-ipset</b>=<i>ipset</i></p>
<p>Delete an existing permanent ipset.</p>
<p><b>--permanent</b> <b>--load-ipset-defaults</b>=<i>ipset</i></p>
<p>Load ipset default settings or report NO_DEFAULTS error.</p>
<p>[<b>--permanent</b>] <b>--info-ipset=</b><b></b><i>ipset</i></p>
<p>Print information about the ipset <i>ipset</i>. The output format is:</p> <pre><i>ipset</i>
  type: <i>type</i>
  options: <i>option1[=value1]</i> ..
  entries: <i>entry1</i> ..
              </pre>  <p>[<b>--permanent</b>] <b>--get-ipsets</b></p>
<p>Print predefined ipsets as a space separated list.</p>
<p><b>--permanent</b> <b>--ipset</b>=<i>ipset</i> <b>--set-description</b>=<i>description</i></p>
<p>Set new description to ipset</p>
<p><b>--permanent</b> <b>--ipset</b>=<i>ipset</i> <b>--get-description</b></p>
<p>Print description for ipset</p>
<p><b>--permanent</b> <b>--ipset</b>=<i>ipset</i> <b>--set-short</b>=<i>description</i></p>
<p>Set short description to ipset</p>
<p><b>--permanent</b> <b>--ipset</b>=<i>ipset</i> <b>--get-short</b></p>
<p>Print short description for ipset</p>
<p>[<b>--permanent</b>] <b>--ipset</b>=<i>ipset</i> <b>--add-entry</b>=<i>entry</i></p>
<p>Add a new entry to the ipset.</p><p>Adding an entry to an ipset with option <i>timeout</i> is permitted, but these entries are not tracked by firewalld.</p> <p>[<b>--permanent</b>] <b>--ipset</b>=<i>ipset</i> <b>--remove-entry</b>=<i>entry</i></p>
<p>Remove an entry from the ipset.</p>
<p>[<b>--permanent</b>] <b>--ipset</b>=<i>ipset</i> <b>--query-entry</b>=<i>entry</i></p>
<p>Return whether the entry has been added to an ipset. Returns 0 if true, 1 otherwise.</p><p>Querying an ipset with a timeout will yield an error. Entries are not tracked for ipsets with a timeout.</p> <p>[<b>--permanent</b>] <b>--ipset</b>=<i>ipset</i> <b>--get-entries</b></p>
<p>List all entries of the ipset.</p>
<p>[<b>--permanent</b>] <b>--ipset</b>=<i>ipset</i> <b>--add-entries-from-file</b>=<i>filename</i></p>
<p>Add a new entries to the ipset from the file. For all entries that are listed in the file but already in the ipset, a warning will be printed.</p><p>The file should contain an entry per line. Lines starting with an hash or semicolon are ignored. Also empty lines.</p> <p>[<b>--permanent</b>] <b>--ipset</b>=<i>ipset</i> <b>--remove-entries-from-file</b>=<i>filename</i></p>
<p>Remove existing entries from the ipset from the file. For all entries that are listed in the file but not in the ipset, a warning will be printed.</p><p>The file should contain an entry per line. Lines starting with an hash or semicolon are ignored. Also empty lines.</p> <p><b>--permanent</b> <b>--path-ipset=</b><b></b><i>ipset</i></p>
<p>Print path of the ipset configuration file.</p> <h3>Service Options</h3>
<p>Options in this section affect only one particular service.</p>
<p>[<b>--permanent</b>] <b>--info-service=</b><b></b><i>service</i></p>
<p>Print information about the service <i>service</i>. The output format is:</p> <pre><i>service</i>
  ports: <i>port1</i> ..
  protocols: <i>protocol1</i> ..
  source-ports: <i>source-port1</i> ..
  helpers: <i>helper1</i> ..
  destination: <i>ipv1</i>:<i>address1</i> ..
              </pre>  <p>The following options are only usable in the permanent configuration.</p>
<p><b>--permanent</b> <b>--new-service</b>=<i>service</i></p>
<p>Add a new permanent and empty service.</p><p>Service names must be alphanumeric and may additionally include characters: '_' and '-'.</p> <p><b>--permanent</b> <b>--new-service-from-file</b>=<i>filename</i> [<b>--name</b>=<i>service</i>]</p>
<p>Add a new permanent service from a prepared service file with an optional name override.</p>
<p><b>--permanent</b> <b>--delete-service</b>=<i>service</i></p>
<p>Delete an existing permanent service.</p>
<p><b>--permanent</b> <b>--load-service-defaults</b>=<i>service</i></p>
<p>Load service default settings or report NO_DEFAULTS error.</p>
<p><b>--permanent</b> <b>--path-service=</b><b></b><i>service</i></p>
<p>Print path of the service configuration file.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--set-description</b>=<i>description</i></p>
<p>Set new description to service</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--get-description</b></p>
<p>Print description for service</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--set-short</b>=<i>description</i></p>
<p>Set short description to service</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--get-short</b></p>
<p>Print short description for service</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--add-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Add a new port to the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--remove-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Remove a port from the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--query-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Return whether the port has been added to the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--get-ports</b></p>
<p>List ports added to the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--add-protocol</b>=<i>protocol</i></p>
<p>Add a new protocol to the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--remove-protocol</b>=<i>protocol</i></p>
<p>Remove a protocol from the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--query-protocol</b>=<i>protocol</i></p>
<p>Return whether the protocol has been added to the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--get-protocols</b></p>
<p>List protocols added to the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--add-source-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Add a new source port to the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--remove-source-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Remove a source port from the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--query-source-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Return whether the source port has been added to the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--get-source-ports</b></p>
<p>List source ports added to the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--add-helper</b>=<i>helper</i></p>
<p>Add a new helper to the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--remove-helper</b>=<i>helper</i></p>
<p>Remove a helper from the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--query-helper</b>=<i>helper</i></p>
<p>Return whether the helper has been added to the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--get-service-helpers</b></p>
<p>List helpers added to the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--set-destination</b>=<i>ipv</i>:<i>address</i>[/<i>mask</i>]</p>
<p>Set destination for ipv to address[/mask] in the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--remove-destination</b>=<i>ipv</i></p>
<p>Remove the destination for ipv from the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--query-destination</b>=<i>ipv</i>:<i>address</i>[/<i>mask</i>]</p>
<p>Return whether the destination ipv to address[/mask] has been set in the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--get-destinations</b></p>
<p>List destinations added to the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--add-include</b>=<i>service</i></p>
<p>Add a new include to the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--remove-include</b>=<i>service</i></p>
<p>Remove a include from the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--query-include</b>=<i>service</i></p>
<p>Return whether the include has been added to the permanent service.</p>
<p><b>--permanent</b> <b>--service</b>=<i>service</i> <b>--get-includes</b></p>
<p>List includes added to the permanent service.</p> <h3>Helper Options</h3>
<p>Options in this section affect only one particular helper.</p>
<p>[<b>--permanent</b>] <b>--info-helper=</b><b></b><i>helper</i></p>
<p>Print information about the helper <i>helper</i>. The output format is:</p> <pre><i>helper</i>
  family: <i>family</i>
  module: <i>module</i>
  ports: <i>port1</i> ..
              </pre>  <p>The following options are only usable in the permanent configuration.</p>
<p><b>--permanent</b> <b>--new-helper</b>=<i>helper</i> <b>--module</b>=<i>nf_conntrack_module</i> [<b>--family</b>=<i>ipv4</i>|<i>ipv6</i>]</p>
<p>Add a new permanent helper with module and optionally family defined.</p><p>Helper names must be alphanumeric and may additionally include characters: '-'.</p> <p><b>--permanent</b> <b>--new-helper-from-file</b>=<i>filename</i> [<b>--name</b>=<i>helper</i>]</p>
<p>Add a new permanent helper from a prepared helper file with an optional name override.</p>
<p><b>--permanent</b> <b>--delete-helper</b>=<i>helper</i></p>
<p>Delete an existing permanent helper.</p>
<p><b>--permanent</b> <b>--load-helper-defaults</b>=<i>helper</i></p>
<p>Load helper default settings or report NO_DEFAULTS error.</p>
<p><b>--permanent</b> <b>--path-helper=</b><b></b><i>helper</i></p>
<p>Print path of the helper configuration file.</p>
<p>[<b>--permanent</b>] <b>--get-helpers</b></p>
<p>Print predefined helpers as a space separated list.</p>
<p><b>--permanent</b> <b>--helper</b>=<i>helper</i> <b>--set-description</b>=<i>description</i></p>
<p>Set new description to helper</p>
<p><b>--permanent</b> <b>--helper</b>=<i>helper</i> <b>--get-description</b></p>
<p>Print description for helper</p>
<p><b>--permanent</b> <b>--helper</b>=<i>helper</i> <b>--set-short</b>=<i>description</i></p>
<p>Set short description to helper</p>
<p><b>--permanent</b> <b>--helper</b>=<i>helper</i> <b>--get-short</b></p>
<p>Print short description for helper</p>
<p><b>--permanent</b> <b>--helper</b>=<i>helper</i> <b>--add-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Add a new port to the permanent helper.</p>
<p><b>--permanent</b> <b>--helper</b>=<i>helper</i> <b>--remove-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Remove a port from the permanent helper.</p>
<p><b>--permanent</b> <b>--helper</b>=<i>helper</i> <b>--query-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Return whether the port has been added to the permanent helper.</p>
<p><b>--permanent</b> <b>--helper</b>=<i>helper</i> <b>--get-ports</b></p>
<p>List ports added to the permanent helper.</p>
<p><b>--permanent</b> <b>--helper</b>=<i>helper</i> <b>--set-module</b>=<i>description</i></p>
<p>Set module description for helper</p>
<p><b>--permanent</b> <b>--helper</b>=<i>helper</i> <b>--get-module</b></p>
<p>Print module description for helper</p>
<p><b>--permanent</b> <b>--helper</b>=<i>helper</i> <b>--set-family</b>=<i>description</i></p>
<p>Set family description for helper</p>
<p><b>--permanent</b> <b>--helper</b>=<i>helper</i> <b>--get-family</b></p>
<p>Print family description of helper</p> <h3>Internet Control Message Protocol (ICMP) type Options</h3>
<p>Options in this section affect only one particular icmptype.</p>
<p>[<b>--permanent</b>] <b>--info-icmptype=</b><b></b><i>icmptype</i></p>
<p>Print information about the icmptype <i>icmptype</i>. The output format is:</p> <pre><i>icmptype</i>
  destination: <i>ipv1</i> ..
              </pre>  <p>The following options are only usable in the permanent configuration.</p>
<p><b>--permanent</b> <b>--new-icmptype</b>=<i>icmptype</i></p>
<p>Add a new permanent and empty icmptype.</p><p>ICMP type names must be alphanumeric and may additionally include characters: '_' and '-'.</p> <p><b>--permanent</b> <b>--new-icmptype-from-file</b>=<i>filename</i> [<b>--name</b>=<i>icmptype</i>]</p>
<p>Add a new permanent icmptype from a prepared icmptype file with an optional name override.</p>
<p><b>--permanent</b> <b>--delete-icmptype</b>=<i>icmptype</i></p>
<p>Delete an existing permanent icmptype.</p>
<p><b>--permanent</b> <b>--load-icmptype-defaults</b>=<i>icmptype</i></p>
<p>Load icmptype default settings or report NO_DEFAULTS error.</p>
<p><b>--permanent</b> <b>--icmptype</b>=<i>icmptype</i> <b>--set-description</b>=<i>description</i></p>
<p>Set new description to icmptype</p>
<p><b>--permanent</b> <b>--icmptype</b>=<i>icmptype</i> <b>--get-description</b></p>
<p>Print description for icmptype</p>
<p><b>--permanent</b> <b>--icmptype</b>=<i>icmptype</i> <b>--set-short</b>=<i>description</i></p>
<p>Set short description to icmptype</p>
<p><b>--permanent</b> <b>--icmptype</b>=<i>icmptype</i> <b>--get-short</b></p>
<p>Print short description for icmptype</p>
<p><b>--permanent</b> <b>--icmptype</b>=<i>icmptype</i> <b>--add-destination</b>=<i>ipv</i></p>
<p>Enable destination for ipv in permanent icmptype. ipv is one of <i>ipv4</i> or <i>ipv6</i>.</p>
<p><b>--permanent</b> <b>--icmptype</b>=<i>icmptype</i> <b>--remove-destination</b>=<i>ipv</i></p>
<p>Disable destination for ipv in permanent icmptype. ipv is one of <i>ipv4</i> or <i>ipv6</i>.</p>
<p><b>--permanent</b> <b>--icmptype</b>=<i>icmptype</i> <b>--query-destination</b>=<i>ipv</i></p>
<p>Return whether destination for ipv is enabled in permanent icmptype. ipv is one of <i>ipv4</i> or <i>ipv6</i>.</p>
<p><b>--permanent</b> <b>--icmptype</b>=<i>icmptype</i> <b>--get-destinations</b></p>
<p>List destinations in permanent icmptype.</p>
<p><b>--permanent</b> <b>--path-icmptype=</b><b></b><i>icmptype</i></p>
<p>Print path of the icmptype configuration file.</p> <h3>Direct Options</h3>
<p><b>DEPRECATED</b> <br/>
</p> <p>The direct interface has been deprecated. It will be removed in a future release. It is superseded by policies, see <b>firewalld.policies</b>(5).</p> <p>The direct options give a more direct access to the firewall. These options require user to know basic iptables concepts, i.e. <i>table</i> (filter/mangle/nat/...), <i>chain</i> (INPUT/OUTPUT/FORWARD/...), <i>commands</i> (-A/-D/-I/...), <i>parameters</i> (-p/-s/-d/-j/...) and <i>targets</i> (ACCEPT/DROP/REJECT/...).</p>
<p>Direct options should be used only as a last resort when it's not possible to use for example <b>--add-service</b>=<i>service</i> or <b>--add-rich-rule</b>='<i>rule</i>'.</p>
<p><b>Warning</b>: Direct rules behavior is different depending on the value of <i>FirewallBackend</i>. See <i>CAVEATS</i> in <b><a href="/docs/linux/man/5-firewalld-direct/">firewalld.direct</a></b>(5).</p>
<p>The first argument of each option has to be <i>ipv4</i> or <i>ipv6</i> or <i>eb</i>. With <i>ipv4</i> it will be for IPv4 (<b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8)), with <i>ipv6</i> for IPv6 (<b><a href="/docs/linux/man/8-ip6tables/">ip6tables</a></b>(8)) and with <i>eb</i> for ethernet bridges (<b><a href="/docs/linux/man/8-ebtables/">ebtables</a></b>(8)).</p>
<p>[<b>--permanent</b>] <b>--direct</b> <b>--get-all-chains</b></p>
<p>Get all chains added to all tables. This option concerns only chains previously added with <b>--direct --add-chain</b>.</p>
<p>[<b>--permanent</b>] <b>--direct</b> <b>--get-chains</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i></p>
<p>Get all chains added to table <i>table</i> as a space separated list. This option concerns only chains previously added with <b>--direct --add-chain</b>.</p>
<p>[<b>--permanent</b>] <b>--direct</b> <b>--add-chain</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i></p>
<p>Add a new chain with name <i>chain</i> to table <i>table</i>. Make sure there's no other chain with this name already.</p><p>There already exist basic chains to use with direct options, for example <i>INPUT_direct</i> chain (see <i>iptables-save | grep direct</i> output for all of them). These chains are jumped into before chains for zones, i.e. every rule put into <i>INPUT_direct</i> will be checked before rules in zones.</p> <p>[<b>--permanent</b>] <b>--direct</b> <b>--remove-chain</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i></p>
<p>Remove chain with name <i>chain</i> from table <i>table</i>. Only chains previously added with <b>--direct --add-chain</b> can be removed this way.</p>
<p>[<b>--permanent</b>] <b>--direct</b> <b>--query-chain</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i></p>
<p>Return whether a chain with name <i>chain</i> exists in table <i>table</i>. Returns 0 if true, 1 otherwise. This option concerns only chains previously added with <b>--direct --add-chain</b>.</p>
<p>[<b>--permanent</b>] <b>--direct</b> <b>--get-all-rules</b></p>
<p>Get all rules added to all chains in all tables as a newline separated list of the priority and arguments. This option concerns only rules previously added with <b>--direct --add-rule</b>.</p>
<p>[<b>--permanent</b>] <b>--direct</b> <b>--get-rules</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i></p>
<p>Get all rules added to chain <i>chain</i> in table <i>table</i> as a newline separated list of the priority and arguments. This option concerns only rules previously added with <b>--direct --add-rule</b>.</p>
<p>[<b>--permanent</b>] <b>--direct</b> <b>--add-rule</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i> <i>priority</i> <i>args</i></p>
<p>Add a rule with the arguments <i>args</i> to chain <i>chain</i> in table <i>table</i> with priority <i>priority</i>.</p><p>The <i>priority</i> is used to order rules. Priority 0 means add rule on top of the chain, with a higher priority the rule will be added further down. Rules with the same priority are on the same level and the order of these rules is not fixed and may change. If you want to make sure that a rule will be added after another one, use a low priority for the first and a higher for the following.</p> <p>[<b>--permanent</b>] <b>--direct</b> <b>--remove-rule</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i> <i>priority</i> <i>args</i></p>
<p>Remove a rule with <i>priority</i> and the arguments <i>args</i> from chain <i>chain</i> in table <i>table</i>. Only rules previously added with <b>--direct --add-rule</b> can be removed this way.</p>
<p>[<b>--permanent</b>] <b>--direct</b> <b>--remove-rules</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i></p>
<p>Remove all rules in the chain with name <i>chain</i> exists in table <i>table</i>. This option concerns only rules previously added with <b>--direct --add-rule</b> in this chain.</p>
<p>[<b>--permanent</b>] <b>--direct</b> <b>--query-rule</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i> <i>priority</i> <i>args</i></p>
<p>Return whether a rule with <i>priority</i> and the arguments <i>args</i> exists in chain <i>chain</i> in table <i>table</i>. Returns 0 if true, 1 otherwise. This option concerns only rules previously added with <b>--direct --add-rule</b>.</p>
<p><b>--direct</b> <b>--passthrough</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>args</i></p>
<p>Pass a command through to the firewall. <i>args</i> can be all <b>iptables</b>, <b>ip6tables</b> and <b>ebtables</b> command line arguments. This command is untracked, which means that firewalld is not able to provide information about this command later on, also not a listing of the untracked passthoughs.</p>
<p>[<b>--permanent</b>] <b>--direct</b> <b>--get-all-passthroughs</b></p>
<p>Get all passthrough rules as a newline separated list of the ipv value and arguments.</p>
<p>[<b>--permanent</b>] <b>--direct</b> <b>--get-passthroughs</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> }</p>
<p>Get all passthrough rules for the ipv value as a newline separated list of the priority and arguments.</p>
<p>[<b>--permanent</b>] <b>--direct</b> <b>--add-passthrough</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>args</i></p>
<p>Add a passthrough rule with the arguments <i>args</i> for the ipv value.</p>
<p>[<b>--permanent</b>] <b>--direct</b> <b>--remove-passthrough</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>args</i></p>
<p>Remove a passthrough rule with the arguments <i>args</i> for the ipv value.</p>
<p>[<b>--permanent</b>] <b>--direct</b> <b>--query-passthrough</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>args</i></p>
<p>Return whether a passthrough rule with the arguments <i>args</i> exists for the ipv value. Returns 0 if true, 1 otherwise.</p> <h3>Panic Options</h3>
<p><b>--panic-on</b></p>
<p>Enable panic mode. All incoming and outgoing packets are dropped, active connections will expire. Enable this only if there are serious problems with your network environment. For example if the machine is getting hacked in.</p><p>This is a runtime only change.</p> <p><b>--panic-off</b></p>
<p>Disable panic mode. After disabling panic mode established connections might work again, if panic mode was enabled for a short period of time.</p><p>This is a runtime only change.</p> <p><b>--query-panic</b></p>
<p>Returns 0 if panic mode is enabled, 1 otherwise.</p> <h2>EXAMPLES</h2> <h3>Example 1</h3>
<p>Enable http service in default zone. This is runtime only change, i.e. effective until restart.</p>
 <pre>firewall-cmd --add-service=http
	</pre>  <h3>Example 2</h3>
<p>Enable port 443/tcp immediately and permanently in default zone. To make the change effective immediately and also after restart we need two commands. The first command makes the change in runtime configuration, i.e. makes it effective immediately, until restart. The second command makes the change in permanent configuration, i.e. makes it effective after restart.</p>
 <pre>firewall-cmd --add-port=443/tcp
firewall-cmd --permanent --add-port=443/tcp
	</pre>  <h2>UNKNOWN DESTINATIONS</h2>
<p>Some features occur at a point in the packet processing pipeline when it's impossible to determine the destination of the packet, e.g. prerouting. As a consequence, firewalld can only use the ingress interface/source to dispatch zones and policies. Packets are dispatched without considering the egress.</p>
<p>Since egress cannot be determined the order of precedence is determined the policy's priority.</p>
<p>The following features are subject to this behavior:</p>
<p><b>--add-forward-port</b></p>

<p><b>--add-rich-rule rule ... forward-port ...</b></p>

<p><b>--add-rich-rule rule ... mark ...</b></p>
 <h2>EXIT CODES</h2>
<p>On success 0 is returned. On failure the output is red colored and exit code is either 2 in case of wrong command-line option usage or one of the following error codes in other cases:</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>String</b></td> <td style="text-align: right;"><b>Code</b></td> </tr> <tr> <td>ALREADY_ENABLED</td> <td style="text-align: right;">11</td> </tr> <tr> <td>NOT_ENABLED</td> <td style="text-align: right;">12</td> </tr> <tr> <td>COMMAND_FAILED</td> <td style="text-align: right;">13</td> </tr> <tr> <td>NO_IPV6_NAT</td> <td style="text-align: right;">14</td> </tr> <tr> <td>PANIC_MODE</td> <td style="text-align: right;">15</td> </tr> <tr> <td>ZONE_ALREADY_SET</td> <td style="text-align: right;">16</td> </tr> <tr> <td>UNKNOWN_INTERFACE</td> <td style="text-align: right;">17</td> </tr> <tr> <td>ZONE_CONFLICT</td> <td style="text-align: right;">18</td> </tr> <tr> <td>BUILTIN_CHAIN</td> <td style="text-align: right;">19</td> </tr> <tr> <td>EBTABLES_NO_REJECT</td> <td style="text-align: right;">20</td> </tr> <tr> <td>NOT_OVERLOADABLE</td> <td style="text-align: right;">21</td> </tr> <tr> <td>NO_DEFAULTS</td> <td style="text-align: right;">22</td> </tr> <tr> <td>BUILTIN_ZONE</td> <td style="text-align: right;">23</td> </tr> <tr> <td>BUILTIN_SERVICE</td> <td style="text-align: right;">24</td> </tr> <tr> <td>BUILTIN_ICMPTYPE</td> <td style="text-align: right;">25</td> </tr> <tr> <td>NAME_CONFLICT</td> <td style="text-align: right;">26</td> </tr> <tr> <td>NAME_MISMATCH</td> <td style="text-align: right;">27</td> </tr> <tr> <td>PARSE_ERROR</td> <td style="text-align: right;">28</td> </tr> <tr> <td>ACCESS_DENIED</td> <td style="text-align: right;">29</td> </tr> <tr> <td>UNKNOWN_SOURCE</td> <td style="text-align: right;">30</td> </tr> <tr> <td>RT_TO_PERM_FAILED</td> <td style="text-align: right;">31</td> </tr> <tr> <td>IPSET_WITH_TIMEOUT</td> <td style="text-align: right;">32</td> </tr> <tr> <td>BUILTIN_IPSET</td> <td style="text-align: right;">33</td> </tr> <tr> <td>ALREADY_SET</td> <td style="text-align: right;">34</td> </tr> <tr> <td>MISSING_IMPORT</td> <td style="text-align: right;">35</td> </tr> <tr> <td>DBUS_ERROR</td> <td style="text-align: right;">36</td> </tr> <tr> <td>BUILTIN_HELPER</td> <td style="text-align: right;">37</td> </tr> <tr> <td>NOT_APPLIED</td> <td style="text-align: right;">38</td> </tr> <tr> <td>INVALID_ACTION</td> <td style="text-align: right;">100</td> </tr> <tr> <td>INVALID_SERVICE</td> <td style="text-align: right;">101</td> </tr> <tr> <td>INVALID_PORT</td> <td style="text-align: right;">102</td> </tr> <tr> <td>INVALID_PROTOCOL</td> <td style="text-align: right;">103</td> </tr> <tr> <td>INVALID_INTERFACE</td> <td style="text-align: right;">104</td> </tr> <tr> <td>INVALID_ADDR</td> <td style="text-align: right;">105</td> </tr> <tr> <td>INVALID_FORWARD</td> <td style="text-align: right;">106</td> </tr> <tr> <td>INVALID_ICMPTYPE</td> <td style="text-align: right;">107</td> </tr> <tr> <td>INVALID_TABLE</td> <td style="text-align: right;">108</td> </tr> <tr> <td>INVALID_CHAIN</td> <td style="text-align: right;">109</td> </tr> <tr> <td>INVALID_TARGET</td> <td style="text-align: right;">110</td> </tr> <tr> <td>INVALID_IPV</td> <td style="text-align: right;">111</td> </tr> <tr> <td>INVALID_ZONE</td> <td style="text-align: right;">112</td> </tr> <tr> <td>INVALID_PROPERTY</td> <td style="text-align: right;">113</td> </tr> <tr> <td>INVALID_VALUE</td> <td style="text-align: right;">114</td> </tr> <tr> <td>INVALID_OBJECT</td> <td style="text-align: right;">115</td> </tr> <tr> <td>INVALID_NAME</td> <td style="text-align: right;">116</td> </tr> <tr> <td>INVALID_FILENAME</td> <td style="text-align: right;">117</td> </tr> <tr> <td>INVALID_DIRECTORY</td> <td style="text-align: right;">118</td> </tr> <tr> <td>INVALID_TYPE</td> <td style="text-align: right;">119</td> </tr> <tr> <td>INVALID_SETTING</td> <td style="text-align: right;">120</td> </tr> <tr> <td>INVALID_DESTINATION</td> <td style="text-align: right;">121</td> </tr> <tr> <td>INVALID_RULE</td> <td style="text-align: right;">122</td> </tr> <tr> <td>INVALID_LIMIT</td> <td style="text-align: right;">123</td> </tr> <tr> <td>INVALID_FAMILY</td> <td style="text-align: right;">124</td> </tr> <tr> <td>INVALID_LOG_LEVEL</td> <td style="text-align: right;">125</td> </tr> <tr> <td>INVALID_AUDIT_TYPE</td> <td style="text-align: right;">126</td> </tr> <tr> <td>INVALID_MARK</td> <td style="text-align: right;">127</td> </tr> <tr> <td>INVALID_CONTEXT</td> <td style="text-align: right;">128</td> </tr> <tr> <td>INVALID_COMMAND</td> <td style="text-align: right;">129</td> </tr> <tr> <td>INVALID_USER</td> <td style="text-align: right;">130</td> </tr> <tr> <td>INVALID_UID</td> <td style="text-align: right;">131</td> </tr> <tr> <td>INVALID_MODULE</td> <td style="text-align: right;">132</td> </tr> <tr> <td>INVALID_PASSTHROUGH</td> <td style="text-align: right;">133</td> </tr> <tr> <td>INVALID_MAC</td> <td style="text-align: right;">134</td> </tr> <tr> <td>INVALID_IPSET</td> <td style="text-align: right;">135</td> </tr> <tr> <td>INVALID_ENTRY</td> <td style="text-align: right;">136</td> </tr> <tr> <td>INVALID_OPTION</td> <td style="text-align: right;">137</td> </tr> <tr> <td>INVALID_HELPER</td> <td style="text-align: right;">138</td> </tr> <tr> <td>INVALID_PRIORITY</td> <td style="text-align: right;">139</td> </tr> <tr> <td>INVALID_POLICY</td> <td style="text-align: right;">140</td> </tr> <tr> <td>INVALID_LOG_PREFIX</td> <td style="text-align: right;">141</td> </tr> <tr> <td>INVALID_NFLOG_GROUP</td> <td style="text-align: right;">142</td> </tr> <tr> <td>INVALID_NFLOG_QUEUE</td> <td style="text-align: right;">143</td> </tr> <tr> <td>INVALID_SOURCE</td> <td style="text-align: right;">144</td> </tr> <tr> <td>MISSING_TABLE</td> <td style="text-align: right;">200</td> </tr> <tr> <td>MISSING_CHAIN</td> <td style="text-align: right;">201</td> </tr> <tr> <td>MISSING_PORT</td> <td style="text-align: right;">202</td> </tr> <tr> <td>MISSING_PROTOCOL</td> <td style="text-align: right;">203</td> </tr> <tr> <td>MISSING_ADDR</td> <td style="text-align: right;">204</td> </tr> <tr> <td>MISSING_NAME</td> <td style="text-align: right;">205</td> </tr> <tr> <td>MISSING_SETTING</td> <td style="text-align: right;">206</td> </tr> <tr> <td>MISSING_FAMILY</td> <td style="text-align: right;">207</td> </tr> <tr> <td>RUNNING_BUT_FAILED</td> <td style="text-align: right;">251</td> </tr> <tr> <td>NOT_RUNNING</td> <td style="text-align: right;">252</td> </tr> <tr> <td>NOT_AUTHORIZED</td> <td style="text-align: right;">253</td> </tr> <tr> <td>UNKNOWN_ERROR</td> <td style="text-align: right;">254</td> </tr>
</table>

<p>Note that return codes of <b>--query-*</b> options are special: Successful queries return 0, unsuccessful ones return 1 unless an error occurred in which case the table above applies.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-firewall-applet/">firewall-applet</a></b>(1), <b><a href="/docs/linux/man/1-firewalld/">firewalld</a></b>(1), <b><a href="/docs/linux/man/1-firewall-cmd/">firewall-cmd</a></b>(1), <b><a href="/docs/linux/man/1-firewall-config/">firewall-config</a></b>(1), <b><a href="/docs/linux/man/5-firewalld-conf/">firewalld.conf</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-direct/">firewalld.direct</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-dbus/">firewalld.dbus</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-icmptype/">firewalld.icmptype</a></b>(5), <b><a href="/docs/linux/man/1-firewall-offline-cmd/">firewall-offline-cmd</a></b>(1), <b><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-service/">firewalld.service</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-zone/">firewalld.zone</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-zones/">firewalld.zones</a></b>(5), <b>firewalld.policy</b>(5), <b>firewalld.policies</b>(5), <b><a href="/docs/linux/man/5-firewalld-ipset/">firewalld.ipset</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-helper/">firewalld.helper</a></b>(5)</p> <h2>NOTES</h2>
<p>firewalld home page:</p>
<p><b>http://firewalld.org</b></p> <h2>AUTHORS</h2>
<p><b>Thomas Woerner</b> &lt;twoerner@redhat.com&gt;</p>
<p>Developer</p>
<p><b>Jiri Popelka</b> &lt;jpopelka@redhat.com&gt;</p>
<p>Developer</p>
<p><b>Eric Garver</b> &lt;eric@garver.life&gt;</p>
<p>Developer</p>
