---

title: "firewall-offline-cmd(1)"
name: "firewall-offline-cmd"
section: "1"
letter: "f"
url: "/docs/linux/man/1-firewall-offline-cmd/"
description: "firewall-offline-cmd – firewalld offline command line client"
---

<p>firewall-offline-cmd – firewalld offline command line client</p> <h2>SYNOPSIS</h2>
<pre><code>firewall-offline-cmd [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>firewall-offline-cmd is an offline command line client of the firewalld daemon. It should be used only if the firewalld service is not running. For example to migrate from system-config-firewall/lokkit or in the install environment to configure firewall settings with kickstart.</p>
<p>Some lokkit options can not be automatically converted for firewalld, they will result in an error or warning message. This tool tries to convert as much as possible, but there are limitations for example with custom rules, modules and masquerading.</p>
<p>Check the firewall configuration after using this tool.</p> <h2>OPTIONS</h2>
<p>If no options are given, configuration from <b>/etc/sysconfig/system-config-firewall</b> will be migrated.</p>
<p>Sequence options are the options that can be specified multiple times, the exit code is 0 if there is at least one item that succeeded. The <i>ALREADY_ENABLED</i> (11), <i>NOT_ENABLED</i> (12) and also <i>ZONE_ALREADY_SET</i> (16) errors are treated as succeeded. If there are issues while parsing the items, then these are treated as warnings and will not change the result as long as there is a succeeded one. Without any succeeded item, the exit code will depend on the error codes. If there is exactly one error code, then this is used. If there are more than one then <i>UNKNOWN_ERROR</i> (254) will be used.</p>
<p>The following options are supported:</p> <h3>General Options</h3>
<p><b>-h</b>, <b>--help</b></p>
<p>Prints a short help text and exits.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Prints the version string of firewalld and exits.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Do not print status messages.</p>
<p><b>--default-config</b></p>
<p>Path to firewalld default configuration. This usually defaults to <i>/usr/lib/firewalld</i>.</p>
<p><b>--system-config</b></p>
<p>Path to firewalld system (user) configuration. This usually defaults to <i>/etc/firewalld</i>.</p> <h3>Status Options</h3>
<p><b>--enabled</b></p>
<p>Enable the firewall. This option is a default option and will activate the firewall if not already enabled as long as the option <b>--disabled</b> is not given.</p>
<p><b>--disabled</b></p>
<p>Disable the firewall by disabling the firewalld service.</p>
<p><b>--check-config</b></p>
<p>Run checks on the permanent (default and system) configuration. This includes XML validity and semantics.</p><p>This is may be used with <b>--system-config</b> to check the validity of handwritten configuration files before copying them to the standard location.</p> <p><b>--reset-to-defaults</b></p>
<p>Reset configuration to firewalld's default configuration</p> <h3>Lokkit Compatibility Options</h3>
<p>These options are nearly identical to the options of <b>lokkit</b>.</p>
<p><b>--migrate-system-config-firewall=</b><b></b><i>file</i></p>
<p>Migrate system-config-firewall configuration from the given file. No further</p>
<p><b>--addmodule</b>=<i>module</i></p>
<p>This option will result in a warning message and will be ignored.</p><p>Handling of netfilter helpers has been merged into services completely. Adding or removing netfilter helpers outside of services is therefore not needed anymore. For more information on handling netfilter helpers in services, please have a look at <b><a href="/docs/linux/man/5-firewalld-zone/">firewalld.zone</a></b>(5).</p> <p><b>--removemodule</b></p>
<p>This option will result in a warning message and will be ignored.</p><p>Handling of netfilter helpers has been merged into services completely. Adding or removing netfilter helpers outside of services is therefore not needed anymore. For more information on handling netfilter helpers in services, please have a look at <b><a href="/docs/linux/man/5-firewalld-zone/">firewalld.zone</a></b>(5).</p> <p><b>--remove-service</b>=<i>service</i></p>
<p>Remove a service from the default zone. This option can be specified multiple times.</p><p>The service is one of the firewalld provided services. To get a list of the supported services, use <b>firewall-cmd --get-services</b>.</p> <p><b>-s</b> <i>service</i>, <b>--service</b>=<i>service</i></p>
<p>Add a service to the default zone. This option can be specified multiple times.</p><p>The service is one of the firewalld provided services. To get a list of the supported services, use <b>firewall-cmd --get-services</b>.</p> <p><b>-p</b> <i>portid</i>[-<i>portid</i>]:<i>protocol</i>, <b>--port</b>=<i>portid</i>[-<i>portid</i>]:<i>protocol</i></p>
<p>Add the port to the default zone. This option can be specified multiple times.</p><p>The port can either be a single port number or a port range <i>portid</i>-<i>portid</i>. The protocol can either be <i>tcp</i>, <i>udp</i>, <i>sctp</i> or <i>dccp</i>.</p> <p><b>-t</b> <i>interface</i>, <b>--trust</b>=<i>interface</i></p>
<p>This option will result in a warning message.</p><p>Mark an interface as trusted. This option can be specified multiple times. The interface will be bound to the trusted zone.</p>
<p>If the interface is used in a NetworkManager managed connection or if there is an ifcfg file for this interface, the zone will be changed to the zone defined in the configuration as soon as it gets activated. To change the zone of a connection use <b>nm-connection-editor</b> and set the zone to trusted, for an ifcfg file, use an editor and add &quot;ZONE=trusted&quot;. If the zone is not defined in the ifcfg file, the firewalld default zone will be used.</p> <p><b>-m</b> <i>interface</i>, <b>--masq</b>=<i>interface</i></p>
<p>This option will result in a warning message.</p><p>Masquerading will be enabled in the default zone. The interface argument will be ignored. This is for <i>IPv4</i> only.</p> <p><b>--custom-rules</b>=[<i>type</i>:][<i>table</i>:]<i>filename</i></p>
<p>This option will result in a warning message and will be ignored.</p><p>Custom rule files are not supported by firewalld.</p> <p><b>--forward-port</b>=if=<i>interface</i>:port=<i>port</i>:proto=<i>protocol</i>[:toport=<i>destination port</i>:][:toaddr=<i>destination address</i>]</p>
<p>This option will result in a warning message.</p><p>Add the <i>IPv4</i> forward port in the default zone. This option can be specified multiple times.</p>
<p>The port can either be a single port number <i>portid</i> or a port range <i>portid</i>-<i>portid</i>. The protocol can either be <i>tcp</i>, <i>udp</i>, <i>sctp</i> or <i>dccp</i>. The destination address is an IP address.</p> <p><b>--block-icmp</b>=<i>icmptype</i></p>
<p>This option will result in a warning message.</p><p>Add an ICMP block for <i>icmptype</i> in the default zone. This option can be specified multiple times.</p>
<p>The <i>icmptype</i> is the one of the icmp types firewalld supports. To get a listing of supported icmp types: <b>firewall-cmd --get-icmptypes</b></p> <h3>Log Denied Options</h3>
<p><b>--get-log-denied</b></p>
<p>Print the log denied setting.</p>
<p><b>--set-log-denied</b>=<i>value</i></p>
<p>Add logging rules right before reject and drop rules in the INPUT, FORWARD and OUTPUT chains for the default rules and also final reject and drop rules in zones for the configured link-layer packet type. The possible values are: <i>all</i>, <i>unicast</i>, <i>broadcast</i>, <i>multicast</i> and <i>off</i>. The default setting is <i>off</i>, which disables the logging.</p><p>This is a runtime and permanent change and will also reload the firewall to be able to add the logging rules.</p> <h3>Zone Options</h3>
<p><b>--get-default-zone</b></p>
<p>Print default zone for connections and interfaces.</p>
<p><b>--set-default-zone</b>=<i>zone</i></p>
<p>Set default zone for connections and interfaces where no zone has been selected. Setting the default zone changes the zone for the connections or interfaces, that are using the default zone.</p>
<p><b>--get-zones</b></p>
<p>Print predefined zones as a space separated list.</p>
<p><b>--get-services</b></p>
<p>Print predefined services as a space separated list.</p>
<p><b>--get-icmptypes</b></p>
<p>Print predefined icmptypes as a space separated list.</p>
<p><b>--get-zone-of-interface</b>=<i>interface</i></p>
<p>Print the name of the zone the <i>interface</i> is bound to or <i>no zone</i>.</p>
<p><b>--get-zone-of-source</b>=<i>source</i>[/<i>mask</i>]|<i>MAC</i>|ipset:<i>ipset</i></p>
<p>Print the name of the zone the source is bound to or <i>no zone</i>.</p>
<p><b>--info-zone=</b><b></b><i>zone</i></p>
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
              </pre>  <p><b>--list-all-zones</b></p>
<p>List everything added for or enabled in all zones. The output format is:</p> <pre><i>zone1</i>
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
..
              </pre>  <p><b>--new-zone</b>=<i>zone</i></p>
<p>Add a new permanent zone.</p><p>Zone names must be alphanumeric and may additionally include characters: '_' and '-'.</p> <p><b>--new-zone-from-file</b>=<i>filename</i> [<b>--name</b>=<i>zone</i>]</p>
<p>Add a new permanent zone from a prepared zone file with an optional name override.</p>
<p><b>--path-zone=</b><b></b><i>zone</i></p>
<p>Print path of the zone configuration file.</p>
<p><b>--delete-zone</b>=<i>zone</i></p>
<p>Delete an existing permanent zone.</p> <h3>Policy Options</h3>
<p><b>--get-policies</b></p>
<p>Print predefined policies as a space separated list.</p>
<p><b>--info-policy</b>=<i>policy</i></p>
<p>Print information about the policy <i>policy</i>.</p>
<p><b>--list-all-policies</b></p>
<p>List everything added for or enabled in all policies.</p>
<p><b>--new-policy</b>=<i>policy</i></p>
<p>Add a new permanent policy.</p><p>Policy names must be alphanumeric and may additionally include characters: '_' and '-'.</p> <p><b>--new-policy-from-file</b>=<i>filename</i> [<b>--name</b>=<i>policy</i>]</p>
<p>Add a new permanent policy from a prepared policy file with an optional name override.</p>
<p><b>--path-policy</b>=<i>policy</i></p>
<p>Print path of the policy configuration file.</p>
<p><b>--delete-policy</b>=<i>policy</i></p>
<p>Delete an existing permanent policy.</p>
<p><b>--load-policy-defaults</b>=<i>policy</i></p>
<p>Load the shipped defaults for a policy. Only applies to policies shipped with firewalld. Does not apply to user defined policies.</p> <h3>Options to Adapt and Query Zones and Policies</h3>
<p>Options in this section affect only one particular zone or policy. If used with <b>--zone</b>=<i>zone</i> or <b>--policy</b>=<i>policy</i> option, they affect the specified zone or policy. If both options are omitted, they affect default zone (see <b>--get-default-zone</b>).</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--list-all</b></p>
<p>List everything added or enabled.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--get-target</b></p>
<p>Get the target.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--set-target</b>=<i>target</i></p>
<p>Set the target.</p><p>For zones <i>target</i> is one of: <i>default</i>, <i>ACCEPT</i>, <i>DROP</i>, <i>REJECT</i></p>
<p>For policies <i>target</i> is one of: <i>CONTINUE</i>, <i>ACCEPT</i>, <i>DROP</i>, <i>REJECT</i></p>
<p><i>default</i> is similar to <i>REJECT</i>, but it implicitly allows ICMP packets.</p>
<p><i>ACCEPT</i> allows traffic to be forwarded from the zone, either to the same zone or other zones.</p> <p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--set-description</b>=<i>description</i></p>
<p>Set description.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--get-description</b></p>
<p>Print description.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--set-short</b>=<i>description</i></p>
<p>Set short description.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--get-short</b></p>
<p>Print short description.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--list-services</b></p>
<p>List services added as a space separated list.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--add-service</b>=<i>service</i></p>
<p>Add a service. This option can be specified multiple times.</p><p>The service is one of the firewalld provided services. To get a list of the supported services, use <b>firewall-cmd --get-services</b>.</p>
<p><b>Note</b>: Some services define connection tracking helpers. Helpers that may operate in client mode (e.g. tftp) must be added to an outbound policy instead of a zone to take effect for clients. Otherwise the helper will not be applied to the outbound traffic. The related traffic, as defined by the connection tracking helper, on the return path (ingress) will be allowed by the stateful firewall rules.</p>
<p>An example of an outbound policy for connection tracking helpers:</p>
 <pre># firewall-cmd --new-policy clientConntrack
# firewall-cmd --policy clientConntrack --add-ingress-zone HOST
# firewall-cmd --policy clientConntrack --add-egress-zone ANY
# firewall-cmd --policy clientConntrack --add-service tftp
              </pre>  <p>[<b>--zone</b>=<i>zone</i>] <b>--remove-service-from-zone</b>=<i>service</i></p>
<p>Remove a service from <i>zone</i>. This option can be specified multiple times. If zone is omitted, default zone will be used.</p>
<p>[<b>--policy</b>=<i>policy</i>] <b>--remove-service-from-policy</b>=<i>service</i></p>
<p>Remove a service from <i>policy</i>. This option can be specified multiple times.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--query-service</b>=<i>service</i></p>
<p>Return whether <i>service</i> has been added. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--list-ports</b></p>
<p>List ports added as a space separated list. A port is of the form <i>portid</i>[-<i>portid</i>]/<i>protocol</i>, it can be either a port and protocol pair or a port range with a protocol.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--add-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Add the port. This option can be specified multiple times.</p><p>The port can either be a single port number or a port range <i>portid</i>-<i>portid</i>. The protocol can either be <i>tcp</i>, <i>udp</i>, <i>sctp</i> or <i>dccp</i>.</p> <p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--remove-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Remove the port. This option can be specified multiple times.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--query-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Return whether the port has been added. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--list-protocols</b></p>
<p>List protocols added as a space separated list.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--add-protocol</b>=<i>protocol</i></p>
<p>Add the protocol. This option can be specified multiple times. <i>timeval</i> is either a number (of seconds) or number followed by one of characters <i>s</i> (seconds), <i>m</i> (minutes), <i>h</i> (hours), for example <i>20m</i> or <i>1h</i>.</p><p>The protocol can be any protocol supported by the system. Please have a look at <i>/etc/protocols</i> for supported protocols.</p> <p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--remove-protocol</b>=<i>protocol</i></p>
<p>Remove the protocol. This option can be specified multiple times.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--query-protocol</b>=<i>protocol</i></p>
<p>Return whether the protocol has been added. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--list-icmp-blocks</b></p>
<p>List Internet Control Message Protocol (ICMP) type blocks added as a space separated list.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--add-icmp-block</b>=<i>icmptype</i></p>
<p>Add an ICMP block for <i>icmptype</i>. This option can be specified multiple times.</p><p>The <i>icmptype</i> is the one of the icmp types firewalld supports. To get a listing of supported icmp types: <b>firewall-cmd --get-icmptypes</b></p> <p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--remove-icmp-block</b>=<i>icmptype</i></p>
<p>Remove the ICMP block for <i>icmptype</i>. This option can be specified multiple times.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--query-icmp-block</b>=<i>icmptype</i></p>
<p>Return whether an ICMP block for <i>icmptype</i> has been added. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--list-forward-ports</b></p>
<p>List <i>IPv4</i> forward ports added as a space separated list.</p><p>For <i>IPv6</i> forward ports, please use the rich language.</p> <p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--add-forward-port</b>=port=<i>portid</i>[-<i>portid</i>]:proto=<i>protocol</i>[:toport=<i>portid</i>[-<i>portid</i>]][:toaddr=<i>address</i>[/<i>mask</i>]]</p>
<p>Add the <i>IPv4</i> forward port. This option can be specified multiple times.</p><p>The port can either be a single port number <i>portid</i> or a port range <i>portid</i>-<i>portid</i>. The protocol can either be <i>tcp</i>, <i>udp</i>, <i>sctp</i> or <i>dccp</i>. The destination address is a simple IP address.</p>
<p>For <i>IPv6</i> forward ports, please use the rich language.</p>
<p><i>Note:</i> IP forwarding will be implicitly enabled if <b>toaddr</b> is specified.</p>
<p><i>Note:</i> When this option is used with <b>--policy</b>, it's impossible for the firewall backend to determine the egress zone. See section <i>UNKNOWN DESTINATIONS</i> in <b><a href="/docs/linux/man/1-firewall-cmd/">firewall-cmd</a></b>(1) for more information.</p> <p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--remove-forward-port</b>=port=<i>portid</i>[-<i>portid</i>]:proto=<i>protocol</i>[:toport=<i>portid</i>[-<i>portid</i>]][:toaddr=<i>address</i>[/<i>mask</i>]]</p>
<p>Remove the <i>IPv4</i> forward port. This option can be specified multiple times.</p><p>For <i>IPv6</i> forward ports, please use the rich language.</p> <p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--query-forward-port</b>=port=<i>portid</i>[-<i>portid</i>]:proto=<i>protocol</i>[:toport=<i>portid</i>[-<i>portid</i>]][:toaddr=<i>address</i>[/<i>mask</i>]]</p>
<p>Return whether the <i>IPv4</i> forward port has been added. Returns 0 if true, 1 otherwise.</p><p>For <i>IPv6</i> forward ports, please use the rich language.</p> <p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--list-source-ports</b></p>
<p>List source ports added as a space separated list. A port is of the form <i>portid</i>[-<i>portid</i>]/<i>protocol</i>.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--add-source-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Add the source port. This option can be specified multiple times.</p><p>The port can either be a single port number or a port range <i>portid</i>-<i>portid</i>. The protocol can either be <i>tcp</i>, <i>udp</i>, <i>sctp</i> or <i>dccp</i>.</p> <p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--remove-source-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Remove the source port. This option can be specified multiple times.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--query-source-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Return whether the source port has been added. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--add-masquerade</b></p>
<p>Enable <i>IPv4</i> masquerade. Masquerading is useful if the machine is a router and machines connected over an interface in another zone should be able to use the first connection.</p><p>For <i>IPv6</i> masquerading, please use the rich language.</p>
<p><i>Note:</i> IP forwarding will be implicitly enabled.</p> <p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--remove-masquerade</b></p>
<p>Disable <i>IPv4</i> masquerade.</p><p>For <i>IPv6</i> masquerading, please use the rich language.</p> <p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--query-masquerade</b></p>
<p>Return whether <i>IPv4</i> masquerading has been enabled. Returns 0 if true, 1 otherwise.</p><p>For <i>IPv6</i> masquerading, please use the rich language.</p> <p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--list-rich-rules</b></p>
<p>List rich language rules added as a newline separated list.</p>
<p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--add-rich-rule</b>='<i>rule</i>'</p>
<p>Add rich language rule '<i>rule</i>'. This option can be specified multiple times.</p><p>For the rich language rule syntax, please have a look at <b><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></b>(5).</p> <p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--remove-rich-rule</b>='<i>rule</i>'</p>
<p>Remove rich language rule '<i>rule</i>'. This option can be specified multiple times.</p><p>For the rich language rule syntax, please have a look at <b><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></b>(5).</p> <p>[<b>--zone</b>=<i>zone</i>] [<b>--policy</b>=<i>policy</i>] <b>--query-rich-rule</b>='<i>rule</i>'</p>
<p>Return whether a rich language rule '<i>rule</i>' has been added. Returns 0 if true, 1 otherwise.</p><p>For the rich language rule syntax, please have a look at <b><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></b>(5).</p> <h3>Options to Adapt and Query Zones</h3>
<p>Options in this section affect only one particular zone. If used with <b>--zone</b>=<i>zone</i> option, they affect the specified zone. If the option is omitted, they affect the default zone (see <b>--get-default-zone</b>).</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--add-icmp-block-inversion</b></p>
<p>Enable ICMP block inversion.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--remove-icmp-block-inversion</b></p>
<p>Disable ICMP block inversion.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--query-icmp-block-inversion</b></p>
<p>Return whether ICMP block inversion is enabled. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--add-forward</b></p>
<p>Enable intra zone forwarding.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--remove-forward</b></p>
<p>Disable intra zone forwarding.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--query-forward</b></p>
<p>Return whether intra zone forwarding is enabled. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--get-priority</b></p>
<p>Get the priority of the zone.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--set-priority</b></p>
<p>Set the zone's priority for packet classification. This will set both the ingress and egress priority.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--get-ingress-priority</b></p>
<p>Get the ingress priority of the zone.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--set-ingress-priority</b></p>
<p>Set the zone's ingress priority for packet classification.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--get-egress-priority</b></p>
<p>Get the egress priority of the zone.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--set-egress-priority</b></p>
<p>Set the zone's egress priority for packet classification.</p> <h3>Options to Adapt and Query Policies</h3>
<p>Options in this section affect only one particular policy. It's required to specify <b>--policy</b>=<i>policy</i> with these options.</p>
<p><b>--policy</b>=<i>policy</i> <b>--get-priority</b></p>
<p>Get the priority.</p>
<p><b>--policy</b>=<i>policy</i> <b>--set-priority</b><i>priority</i></p>
<p>Set the priority. The priority determines the relative ordering of policies. This is an integer value between -32768 and 32767 where -1 is the default value for new policies and 0 is reserved for internal use.</p><p>If a priority is &lt; 0, then the policy's rules will execute before all rules in all zones.</p>
<p>If a priority is &gt; 0, then the policy's rules will execute after all rules in all zones.</p> <p><b>--policy</b>=<i>policy</i> <b>--list-ingress-zones</b></p>
<p>List ingress zones added as a space separated list.</p>
<p><b>--policy</b>=<i>policy</i> <b>--add-ingress-zone</b>=<i>zone</i></p>
<p>Add an ingress zone. This option can be specified multiple times.</p><p>The ingress zone is one of the firewalld provided zones or one of the pseudo-zones: HOST, ANY.</p>
<p>HOST is used for traffic originating from the host machine, i.e. the host running firewalld.</p>
<p>ANY is used for traffic originating from any zone. This can be thought of as a wild card for zones. However it does not include traffic originating from the host machine - use HOST for that.</p> <p><b>--policy</b>=<i>policy</i> <b>--remove-ingress-zone</b>=<i>zone</i></p>
<p>Remove an ingress zone. This option can be specified multiple times.</p>
<p><b>--policy</b>=<i>policy</i> <b>--query-ingress-zone</b>=<i>zone</i></p>
<p>Return whether <i>zone</i> has been added. Returns 0 if true, 1 otherwise.</p>
<p><b>--policy</b>=<i>policy</i> <b>--list-egress-zones</b></p>
<p>List egress zones added as a space separated list.</p>
<p><b>--policy</b>=<i>policy</i> <b>--add-egress-zone</b>=<i>zone</i></p>
<p>Add an egress zone. This option can be specified multiple times.</p><p>The egress zone is one of the firewalld provided zones or one of the pseudo-zones: HOST, ANY.</p>
<p>For clarification on HOST and ANY see option <b>--add-ingress-zone</b>.</p> <p><b>--policy</b>=<i>policy</i> <b>--remove-egress-zone</b>=<i>zone</i></p>
<p>Remove an egress zone. This option can be specified multiple times.</p>
<p><b>--policy</b>=<i>policy</i> <b>--query-egress-zone</b>=<i>zone</i></p>
<p>Return whether <i>zone</i> has been added. Returns 0 if true, 1 otherwise.</p>
<p><b>--policy</b>=<i>policy</i>|<b>--policy-set</b>=<i>policy-set</i> <b>--add-disable</b></p>
<p>Administratively disable a policy. A disabled policy will not activate.</p>
<p><b>--policy</b>=<i>policy</i>|<b>--policy-set</b>=<i>policy-set</i> <b>--remove-disable</b></p>
<p>Remove the administratively disable from a policy. Allows a policy to activate.</p>
<p><b>--policy</b>=<i>policy</i> <b>--query-disable</b></p>
<p>Return if the policy is administratively disabled.</p> <h3>Options to Handle Bindings of Interfaces</h3>
<p>Binding an interface to a zone means that this zone settings are used to restrict traffic via the interface.</p>
<p>Options in this section affect only one particular zone. If used with <b>--zone</b>=<i>zone</i> option, they affect the zone <i>zone</i>. If the option is omitted, they affect default zone (see <b>--get-default-zone</b>).</p>
<p>For a list of predefined zones use <b>firewall-cmd --get-zones</b>.</p>
<p>An interface name is a string up to 16 characters long, that may not contain <b>' '</b>, <b>'/'</b>, <b>'!'</b> and <b>'*'</b>.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--list-interfaces</b></p>
<p>List interfaces that are bound to zone <i>zone</i> as a space separated list. If zone is omitted, default zone will be used.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--add-interface</b>=<i>interface</i></p>
<p>Bind interface <i>interface</i> to zone <i>zone</i>. If zone is omitted, default zone will be used.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--change-interface</b>=<i>interface</i></p>
<p>Change zone the interface <i>interface</i> is bound to to zone <i>zone</i>. If zone is omitted, default zone will be used. If old and new zone are the same, the call will be ignored without an error. If the interface has not been bound to a zone before, it will behave like <b>--add-interface</b>.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--query-interface</b>=<i>interface</i></p>
<p>Query whether interface <i>interface</i> is bound to zone <i>zone</i>. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--remove-interface</b>=<i>interface</i></p>
<p>Remove binding of interface <i>interface</i> from zone <i>zone</i>. If zone is omitted, default zone will be used.</p> <h3>Options to Handle Bindings of Sources</h3>
<p>Binding a source to a zone means that this zone settings will be used to restrict traffic from this source.</p>
<p>A source address or address range is either an IP address or a network IP address with a mask for IPv4 or IPv6 or a MAC address or an ipset with the ipset: prefix. For IPv4, the mask can be a network mask or a plain number. For IPv6 the mask is a plain number. The use of host names is not supported.</p>
<p>Options in this section affect only one particular zone. If used with <b>--zone</b>=<i>zone</i> option, they affect the zone <i>zone</i>. If the option is omitted, they affect default zone (see <b>--get-default-zone</b>).</p>
<p>For a list of predefined zones use <b>firewall-cmd --get-zones</b>.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--list-sources</b></p>
<p>List sources that are bound to zone <i>zone</i> as a space separated list. If zone is omitted, default zone will be used.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--add-source</b>=<i>source</i>[/<i>mask</i>]|<i>MAC</i>|ipset:<i>ipset</i></p>
<p>Bind the source to zone <i>zone</i>. If zone is omitted, default zone will be used.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--change-source</b>=<i>source</i>[/<i>mask</i>]|<i>MAC</i>|ipset:<i>ipset</i></p>
<p>Change zone the source is bound to to zone <i>zone</i>. If zone is omitted, default zone will be used. If old and new zone are the same, the call will be ignored without an error. If the source has not been bound to a zone before, it will behave like <b>--add-source</b>.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--query-source</b>=<i>source</i>[/<i>mask</i>]|<i>MAC</i>|ipset:<i>ipset</i></p>
<p>Query whether the source is bound to the zone <i>zone</i>. Returns 0 if true, 1 otherwise.</p>
<p>[<b>--zone</b>=<i>zone</i>] <b>--remove-source</b>=<i>source</i>[/<i>mask</i>]|<i>MAC</i>|ipset:<i>ipset</i></p>
<p>Remove binding of the source from zone <i>zone</i>. If zone is omitted, default zone will be used.</p> <h3>IPSet Options</h3>
<p><b>--new-ipset</b>=<i>ipset</i> <b>--type</b>=<i>ipset type</i> [<b>--option</b>=<i>ipset option</i>[=<i>value</i>]]</p>
<p>Add a new permanent ipset with specifying the type and optional options.</p><p>ipset names must be alphanumeric and may additionally include characters: '_' and '-'.</p> <p><b>--new-ipset-from-file</b>=<i>filename</i> [<b>--name</b>=<i>ipset</i>]</p>
<p>Add a new permanent ipset from a prepared ipset file with an optional name override.</p>
<p><b>--delete-ipset</b>=<i>ipset</i></p>
<p>Delete an existing permanent ipset.</p>
<p><b>--info-ipset=</b><b></b><i>ipset</i></p>
<p>Print information about the ipset <i>ipset</i>. The output format is:</p> <pre><i>ipset</i>
  type: <i>type</i>
  options: <i>option1[=value1]</i> ..
  entries: <i>entry1</i> ..
              </pre>  <p><b>--get-ipsets</b></p>
<p>Print predefined ipsets as a space separated list.</p>
<p><b>--ipset</b>=<i>ipset</i> <b>--add-entry</b>=<i>entry</i></p>
<p>Add a new entry to the ipset.</p>
<p><b>--ipset</b>=<i>ipset</i> <b>--remove-entry</b>=<i>entry</i></p>
<p>Remove an entry from the ipset.</p>
<p><b>--ipset</b>=<i>ipset</i> <b>--query-entry</b>=<i>entry</i></p>
<p>Return whether the entry has been added to an ipset. Returns 0 if true, 1 otherwise.</p>
<p><b>--ipset</b>=<i>ipset</i> <b>--get-entries</b></p>
<p>List all entries of the ipset.</p>
<p><b>--ipset</b>=<i>ipset</i> <b>--add-entries-from-file</b>=<i>filename</i></p>
<p>Add a new entries to the ipset from the file. For all entries that are listed in the file but already in the ipset, a warning will be printed.</p><p>The file should contain an entry per line. Lines starting with an hash or semicolon are ignored. Also empty lines.</p> <p><b>--ipset</b>=<i>ipset</i> <b>--remove-entries-from-file</b>=<i>filename</i></p>
<p>Remove existing entries from the ipset from the file. For all entries that are listed in the file but not in the ipset, a warning will be printed.</p><p>The file should contain an entry per line. Lines starting with an hash or semicolon are ignored. Also empty lines.</p> <p><b>--ipset</b>=<i>ipset</i> <b>--set-description</b>=<i>description</i></p>
<p>Set new description to ipset</p>
<p><b>--ipset</b>=<i>ipset</i> <b>--get-description</b></p>
<p>Print description for ipset</p>
<p><b>--ipset</b>=<i>ipset</i> <b>--set-short</b>=<i>description</i></p>
<p>Set new short description to ipset</p>
<p><b>--ipset</b>=<i>ipset</i> <b>--get-short</b></p>
<p>Print short description for ipset</p>
<p><b>--path-ipset=</b><b></b><i>ipset</i></p>
<p>Print path of the ipset configuration file.</p> <h3>Service Options</h3>
<p><b>--info-service=</b><b></b><i>service</i></p>
<p>Print information about the service <i>service</i>. The output format is:</p> <pre><i>service</i>
  ports: <i>port1</i> ..
  protocols: <i>protocol1</i> ..
  source-ports: <i>source-port1</i> ..
  helpers: <i>helper1</i> ..
  destination: <i>ipv1</i>:<i>address1</i> ..
              </pre>  <p><b>--new-service</b>=<i>service</i></p>
<p>Add a new permanent service.</p><p>Service names must be alphanumeric and may additionally include characters: '_' and '-'.</p> <p><b>--new-service-from-file</b>=<i>filename</i> [<b>--name</b>=<i>service</i>]</p>
<p>Add a new permanent service from a prepared service file with an optional name override.</p>
<p><b>--delete-service</b>=<i>service</i></p>
<p>Delete an existing permanent service.</p>
<p><b>--path-service=</b><b></b><i>service</i></p>
<p>Print path of the service configuration file.</p>
<p><b>--service</b>=<i>service</i> <b>--set-description</b>=<i>description</i></p>
<p>Set new description to service</p>
<p><b>--service</b>=<i>service</i> <b>--get-description</b></p>
<p>Print description for service</p>
<p><b>--service</b>=<i>service</i> <b>--set-short</b>=<i>description</i></p>
<p>Set short description to service</p>
<p><b>--service</b>=<i>service</i> <b>--get-short</b></p>
<p>Print short description for service</p>
<p><b>--service</b>=<i>service</i> <b>--add-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Add a new port to the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--remove-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Remove a port from the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--query-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Return whether the port has been added to the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--get-ports</b></p>
<p>List ports added to the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--add-protocol</b>=<i>protocol</i></p>
<p>Add a new protocol to the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--remove-protocol</b>=<i>protocol</i></p>
<p>Remove a protocol from the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--query-protocol</b>=<i>protocol</i></p>
<p>Return whether the protocol has been added to the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--get-protocols</b></p>
<p>List protocols added to the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--add-source-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Add a new source port to the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--remove-source-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Remove a source port from the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--query-source-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Return whether the source port has been added to the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--get-source-ports</b></p>
<p>List source ports added to the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--add-helper</b>=<i>helper</i></p>
<p>Add a new helper to the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--remove-helper</b>=<i>helper</i></p>
<p>Remove a helper from the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--query-helper</b>=<i>helper</i></p>
<p>Return whether the helper has been added to the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--get-service-helpers</b></p>
<p>List helpers added to the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--set-destination</b>=<i>ipv</i>:<i>address</i>[/<i>mask</i>]</p>
<p>Set destination for ipv to address[/mask] in the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--remove-destination</b>=<i>ipv</i></p>
<p>Remove the destination for ipv from the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--query-destination</b>=<i>ipv</i>:<i>address</i>[/<i>mask</i>]</p>
<p>Return whether the destination ipv to address[/mask] has been set in the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--get-destinations</b></p>
<p>List destinations added to the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--add-include</b>=<i>service</i></p>
<p>Add a new include to the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--remove-include</b>=<i>service</i></p>
<p>Remove a include from the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--query-include</b>=<i>service</i></p>
<p>Return whether the include has been added to the permanent service.</p>
<p><b>--service</b>=<i>service</i> <b>--get-includes</b></p>
<p>List includes added to the permanent service.</p> <h3>Helper Options</h3>
<p>Options in this section affect only one particular helper.</p>
<p><b>--info-helper=</b><b></b><i>helper</i></p>
<p>Print information about the helper <i>helper</i>. The output format is:</p> <pre><i>helper</i>
  family: <i>family</i>
  module: <i>module</i>
  ports: <i>port1</i> ..
              </pre>  <p>The following options are only usable in the permanent configuration.</p>
<p><b>--new-helper</b>=<i>helper</i> <b>--module</b>=<i>nf_conntrack_module</i> [<b>--family</b>=<i>ipv4</i>|<i>ipv6</i>]</p>
<p>Add a new permanent helper with module and optionally family defined.</p><p>Helper names must be alphanumeric and may additionally include characters: '-'.</p> <p><b>--new-helper-from-file</b>=<i>filename</i> [<b>--name</b>=<i>helper</i>]</p>
<p>Add a new permanent helper from a prepared helper file with an optional name override.</p>
<p><b>--delete-helper</b>=<i>helper</i></p>
<p>Delete an existing permanent helper.</p>
<p><b>--load-helper-defaults</b>=<i>helper</i></p>
<p>Load helper default settings or report NO_DEFAULTS error.</p>
<p><b>--path-helper=</b><b></b><i>helper</i></p>
<p>Print path of the helper configuration file.</p>
<p><b>--get-helpers</b></p>
<p>Print predefined helpers as a space separated list.</p>
<p><b>--helper</b>=<i>helper</i> <b>--set-description</b>=<i>description</i></p>
<p>Set new description to helper</p>
<p><b>--helper</b>=<i>helper</i> <b>--get-description</b></p>
<p>Print description for helper</p>
<p><b>--helper</b>=<i>helper</i> <b>--set-short</b>=<i>description</i></p>
<p>Set short description to helper</p>
<p><b>--helper</b>=<i>helper</i> <b>--get-short</b></p>
<p>Print short description for helper</p>
<p><b>--helper</b>=<i>helper</i> <b>--add-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Add a new port to the permanent helper.</p>
<p><b>--helper</b>=<i>helper</i> <b>--remove-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Remove a port from the permanent helper.</p>
<p><b>--helper</b>=<i>helper</i> <b>--query-port</b>=<i>portid</i>[-<i>portid</i>]/<i>protocol</i></p>
<p>Return whether the port has been added to the permanent helper.</p>
<p><b>--helper</b>=<i>helper</i> <b>--get-ports</b></p>
<p>List ports added to the permanent helper.</p>
<p><b>--helper</b>=<i>helper</i> <b>--set-module</b>=<i>description</i></p>
<p>Set module description for helper</p>
<p><b>--helper</b>=<i>helper</i> <b>--get-module</b></p>
<p>Print module description for helper</p>
<p><b>--helper</b>=<i>helper</i> <b>--set-family</b>=<i>description</i></p>
<p>Set family description for helper</p>
<p><b>--helper</b>=<i>helper</i> <b>--get-family</b></p>
<p>Print family description of helper</p> <h3>Internet Control Message Protocol (ICMP) type Options</h3>
<p><b>--info-icmptype=</b><b></b><i>icmptype</i></p>
<p>Print information about the icmptype <i>icmptype</i>. The output format is:</p> <pre><i>icmptype</i>
  destination: <i>ipv1</i> ..
              </pre>  <p><b>--new-icmptype</b>=<i>icmptype</i></p>
<p>Add a new permanent icmptype.</p><p>ICMP type names must be alphanumeric and may additionally include characters: '_' and '-'.</p> <p><b>--new-icmptype-from-file</b>=<i>filename</i> [<b>--name</b>=<i>icmptype</i>]</p>
<p>Add a new permanent icmptype from a prepared icmptype file with an optional name override.</p>
<p><b>--delete-icmptype</b>=<i>icmptype</i></p>
<p>Delete an existing permanent icmptype.</p>
<p><b>--icmptype</b>=<i>icmptype</i> <b>--set-description</b>=<i>description</i></p>
<p>Set new description to icmptype</p>
<p><b>--icmptype</b>=<i>icmptype</i> <b>--get-description</b></p>
<p>Print description for icmptype</p>
<p><b>--icmptype</b>=<i>icmptype</i> <b>--set-short</b>=<i>description</i></p>
<p>Set short description to icmptype</p>
<p><b>--icmptype</b>=<i>icmptype</i> <b>--get-short</b></p>
<p>Print short description for icmptype</p>
<p><b>--icmptype</b>=<i>icmptype</i> <b>--add-destination</b>=<i>ipv</i></p>
<p>Enable destination for ipv in permanent icmptype. ipv is one of <i>ipv4</i> or <i>ipv6</i>.</p>
<p><b>--icmptype</b>=<i>icmptype</i> <b>--remove-destination</b>=<i>ipv</i></p>
<p>Disable destination for ipv in permanent icmptype. ipv is one of <i>ipv4</i> or <i>ipv6</i>.</p>
<p><b>--icmptype</b>=<i>icmptype</i> <b>--query-destination</b>=<i>ipv</i></p>
<p>Return whether destination for ipv is enabled in permanent icmptype. ipv is one of <i>ipv4</i> or <i>ipv6</i>.</p>
<p><b>--icmptype</b>=<i>icmptype</i> <b>--get-destinations</b></p>
<p>List destinations in permanent icmptype.</p>
<p><b>--path-icmptype=</b><b></b><i>icmptype</i></p>
<p>Print path of the icmptype configuration file.</p> <h3>Direct Options</h3>
<p><b>DEPRECATED</b> <br/>
</p> <p>The direct interface has been deprecated. It will be removed in a future release. It is superseded by policies, see <b>firewalld.policies</b>(5).</p> <p>The direct options give a more direct access to the firewall. These options require user to know basic iptables concepts, i.e. <i>table</i> (filter/mangle/nat/...), <i>chain</i> (INPUT/OUTPUT/FORWARD/...), <i>commands</i> (-A/-D/-I/...), <i>parameters</i> (-p/-s/-d/-j/...) and <i>targets</i> (ACCEPT/DROP/REJECT/...).</p>
<p>Direct options should be used only as a last resort when it's not possible to use for example <b>--add-service</b>=<i>service</i> or <b>--add-rich-rule</b>='<i>rule</i>'.</p>
<p><b>Warning</b>: Direct rules behavior is different depending on the value of <i>FirewallBackend</i>. See <i>CAVEATS</i> in <b><a href="/docs/linux/man/5-firewalld-direct/">firewalld.direct</a></b>(5).</p>
<p>The first argument of each option has to be <i>ipv4</i> or <i>ipv6</i> or <i>eb</i>. With <i>ipv4</i> it will be for IPv4 (<b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8)), with <i>ipv6</i> for IPv6 (<b><a href="/docs/linux/man/8-ip6tables/">ip6tables</a></b>(8)) and with <i>eb</i> for ethernet bridges (<b><a href="/docs/linux/man/8-ebtables/">ebtables</a></b>(8)).</p>
<p><b>--direct</b> <b>--get-all-chains</b></p>
<p>Get all chains added to all tables.</p><p>This option concerns only chains previously added with <b>--direct --add-chain</b>.</p> <p><b>--direct</b> <b>--get-chains</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i></p>
<p>Get all chains added to table <i>table</i> as a space separated list.</p><p>This option concerns only chains previously added with <b>--direct --add-chain</b>.</p> <p><b>--direct</b> <b>--add-chain</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i></p>
<p>Add a new chain with name <i>chain</i> to table <i>table</i>.</p><p>There already exist basic chains to use with direct options, for example <i>INPUT_direct</i> chain (see <i>iptables-save | grep direct</i> output for all of them). These chains are jumped into before chains for zones, i.e. every rule put into <i>INPUT_direct</i> will be checked before rules in zones.</p> <p><b>--direct</b> <b>--remove-chain</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i></p>
<p>Remove the chain with name <i>chain</i> from table <i>table</i>.</p>
<p><b>--direct</b> <b>--query-chain</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i></p>
<p>Return whether a chain with name <i>chain</i> exists in table <i>table</i>. Returns 0 if true, 1 otherwise.</p><p>This option concerns only chains previously added with <b>--direct --add-chain</b>.</p> <p><b>--direct</b> <b>--get-all-rules</b></p>
<p>Get all rules added to all chains in all tables as a newline separated list of the priority and arguments.</p>
<p><b>--direct</b> <b>--get-rules</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i></p>
<p>Get all rules added to chain <i>chain</i> in table <i>table</i> as a newline separated list of the priority and arguments.</p>
<p><b>--direct</b> <b>--add-rule</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i> <i>priority</i> <i>args</i></p>
<p>Add a rule with the arguments <i>args</i> to chain <i>chain</i> in table <i>table</i> with priority <i>priority</i>.</p><p>The <i>priority</i> is used to order rules. Priority 0 means add rule on top of the chain, with a higher priority the rule will be added further down. Rules with the same priority are on the same level and the order of these rules is not fixed and may change. If you want to make sure that a rule will be added after another one, use a low priority for the first and a higher for the following.</p> <p><b>--direct</b> <b>--remove-rule</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i> <i>priority</i> <i>args</i></p>
<p>Remove a rule with <i>priority</i> and the arguments <i>args</i> from chain <i>chain</i> in table <i>table</i>.</p>
<p><b>--direct</b> <b>--remove-rules</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i></p>
<p>Remove all rules in the chain with name <i>chain</i> exists in table <i>table</i>.</p><p>This option concerns only rules previously added with <b>--direct --add-rule</b> in this chain.</p> <p><b>--direct</b> <b>--query-rule</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>table</i> <i>chain</i> <i>priority</i> <i>args</i></p>
<p>Return whether a rule with <i>priority</i> and the arguments <i>args</i> exists in chain <i>chain</i> in table <i>table</i>. Returns 0 if true, 1 otherwise.</p>
<p><b>--direct</b> <b>--get-all-passthroughs</b></p>
<p>Get all permanent passthrough as a newline separated list of the ipv value and arguments.</p>
<p><b>--direct</b> <b>--get-passthroughs</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> }</p>
<p>Get all permanent passthrough rules for the ipv value as a newline separated list of the priority and arguments.</p>
<p><b>--direct</b> <b>--add-passthrough</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>args</i></p>
<p>Add a permanent passthrough rule with the arguments <i>args</i> for the ipv value.</p>
<p><b>--direct</b> <b>--remove-passthrough</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>args</i></p>
<p>Remove a permanent passthrough rule with the arguments <i>args</i> for the ipv value.</p>
<p><b>--direct</b> <b>--query-passthrough</b> { <i>ipv4</i> | <i>ipv6</i> | <i>eb</i> } <i>args</i></p>
<p>Return whether a permanent passthrough rule with the arguments <i>args</i> exists for the ipv value. Returns 0 if true, 1 otherwise.</p> <h3>Policy Options</h3>
<p><b>--policy-server</b></p>
<p>Change Polkit actions to 'server' (more restricted)</p>
<p><b>--policy-desktop</b></p>
<p>Change Polkit actions to 'desktop' (less restricted)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-firewall-applet/">firewall-applet</a></b>(1), <b><a href="/docs/linux/man/1-firewalld/">firewalld</a></b>(1), <b><a href="/docs/linux/man/1-firewall-cmd/">firewall-cmd</a></b>(1), <b><a href="/docs/linux/man/1-firewall-config/">firewall-config</a></b>(1), <b><a href="/docs/linux/man/5-firewalld-conf/">firewalld.conf</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-direct/">firewalld.direct</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-dbus/">firewalld.dbus</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-icmptype/">firewalld.icmptype</a></b>(5), <b><a href="/docs/linux/man/1-firewall-offline-cmd/">firewall-offline-cmd</a></b>(1), <b><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-service/">firewalld.service</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-zone/">firewalld.zone</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-zones/">firewalld.zones</a></b>(5), <b>firewalld.policy</b>(5), <b>firewalld.policies</b>(5), <b><a href="/docs/linux/man/5-firewalld-ipset/">firewalld.ipset</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-helper/">firewalld.helper</a></b>(5)</p> <h2>NOTES</h2>
<p>firewalld home page:</p>
<p><b>http://firewalld.org</b></p> <h2>AUTHORS</h2>
<p><b>Thomas Woerner</b> &lt;twoerner@redhat.com&gt;</p>
<p>Developer</p>
<p><b>Jiri Popelka</b> &lt;jpopelka@redhat.com&gt;</p>
<p>Developer</p>
<p><b>Eric Garver</b> &lt;eric@garver.life&gt;</p>
<p>Developer</p>
