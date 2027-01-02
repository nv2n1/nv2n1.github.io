---
title: "firehol-conf(5)"
name: "firehol-conf"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-conf/"
description: "firehol.conf – FireHOL configuration"
---

<p>firehol.conf – FireHOL configuration</p> <h2>DESCRIPTION</h2>
<p>/etc/firehol/firehol.conf is the default configuration file for <a href="/docs/linux/man/1-firehol/">firehol</a>(1). It defines the stateful firewall that will be produced.</p>
<p>A configuration file starts with an optional version indicator which looks like this:</p>
<dl> 
 
<dd> <pre>version 6
    </pre> </dd>
</dl>
<p>See firehol-version(1) for full details.</p>
<p>A configuration file contains one or more interface definitions, which look like this:</p>
<dl> 
 
<dd> <pre> interface eth0 lan
   client all accept # This host can access any remote service
   server ssh accept # Remote hosts can access SSH on local server
   # ...
    </pre> </dd>
</dl>
<p>The above definition has name “lan” and specifies a network interface (eth0). A definition may contain zero or more subcommands. See firehol-interface(5) for full details.</p>
<p>By default FireHOL will try to create both IPv4 and IPv6 rules for each interface. To make this explicit or restrict which rules are created write both interface, ipv4 interface or ipv6 interface.</p>
<p>Note that IPv6 will be disabled silently if your system is not configured to use it. You can test this by looking for the file /proc/net/if_inet6. The <a href="http://www.tldp.org/HOWTO/Linux+IPv6-HOWTO/systemcheck-kernel.html">IPv6 HOWTO</a> has more information.</p>
<p>A configuration file contains zero or more router definitions, which look like this:</p>
<dl> 
 
<dd> <pre>DMZ_IF=eth0
WAN_IF=eth1
router wan2dmz inface ${WAN_IF} outface ${DMZ_IF}
  route http accept  # Hosts on WAN may access HTTP on hosts in DMZ
  server ssh accept  # Hosts on WAN may access SSH on hosts in DMZ
  client pop3 accept # Hosts in DMZ may access POP3 on hosts on WAN
  # ...
    </pre> </dd>
</dl>
<p>The above definition has name “wan2dmz” and specifies incoming and outgoing network interfaces (eth1 and eth0) using variables. A definition may contain zero or more subcommands. Note that a router is not required to specify network interfaces to operate on. See firehol-router(5) for full details.</p>
<p>By default FireHOL will try to create both IPv4 and IPv6 rules for each router. To make this explicit or restrict which rules are created write both router, ipv4 router or ipv6 router.</p>
<p>It is simple to add extra service definitions which can then be used in the same way as those provided as standard. See ADDING SERVICES.</p>
<p>The configuration file is parsed as a <a href="/docs/linux/man/1-bash/">bash</a>(1) script, allowing you to set up and use variables, flow control and external commands.</p>
<p>Special control variables may be set up and used outside of any definition, see firehol-defaults.conf(5) as can the functions in CONFIGURATION HELPER COMMANDS and HELPER COMMANDS.</p> <h2>VARIABLES AVAILABLE</h2>
<p>The following variables are made available in the FireHOL configuration file and can be accessed as ${<i>VARIABLE</i>}.</p>
<dl> 
<dt>UNROUTABLE_IPS</dt> 
<dd>This variable includes the IPs from both PRIVATE_IPS and RESERVED_IPS. It is useful to restrict traffic on interfaces and routers accepting Internet traffic, for example:</dd>
<dd> <pre>interface eth0 internet src not &quot;${UNROUTABLE_IPS}&quot;
    </pre> </dd></dl> <dl> 
<dt>PRIVATE_IPS</dt> 
<dd>This variable includes all the IP addresses defined as Private or Test by <a href="https://tools.ietf.org/html/rfc3330">RFC 3330</a>.</dd>
</dl> <p>You can override the default values by creating a file called /etc/firehol/PRIVATE_IPS.</p> <dl> 
<dt>RESERVED_IPS</dt> 
<dd>This variable includes all the IP addresses defined by <a href="http://www.iana.org/">IANA</a> as reserved.</dd>
</dl> <p>You can override the default values by creating a file called /etc/firehol/RESERVED_IPS.</p>
<p>Now that IPv4 address space has all been allocated there is very little reason that this value will need to change in future.</p> <dl> 
<dt>MULTICAST_IPS</dt> 
<dd>This variable includes all the IP addresses defined as Multicast by <a href="https://tools.ietf.org/html/rfc3330">RFC 3330</a>.</dd>
</dl> <p>You can override the default values by creating a file called /etc/firehol/MULTICAST_IPS.</p> <h2>ADDING SERVICES</h2>
<p>To define new services you add the appropriate lines before using them later in the configuration file.</p>
<p>The following are required:</p> <p>server_<i>myservice</i>_ports=“<i>proto</i>/<i>sports</i>”</p> <p>client_<i>myservice</i>_ports=“<i>cports</i>”</p> <p><i>proto</i> is anything <a href="/docs/linux/man/8-iptables/">iptables</a>(8) accepts e.g. “tcp”, “udp”, “icmp”, including numeric protocol values.</p>
<p><i>sports</i> is the ports the server is listening at. It is a space-separated list of port numbers, names and ranges (from:to). The keyword any will match any server port.</p>
<p><i>cports</i> is the ports the client may use to initiate a connection. It is a space-separated list of port numbers, names and ranges (from:to). The keyword any will match any client port. The keyword default will match default client ports. For the local machine (e.g. a client within an interface) it resolves to <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable net.ipv4.ip_local_port_range (or /proc/sys/net/ipv4/ip_local_port_range). For a remote machine (e.g. a client within an interface or anything in a router) it resolves to the variable DEFAULT_CLIENT_PORTS (see firehol-defaults.conf(5)).</p>
<p>The following are optional:</p> <p>require_<i>myservice</i>_modules=“<i>modules</i>”</p> <p>require_<i>myservice</i>_nat_modules=“<i>nat-modules</i>”</p> <p>The named kernel modules will be loaded when the definition is used. The NAT modules will only be loaded if FIREHOL_NAT is non-zero (see firehol-defaults.conf(5)).</p>
<p>For example, for a service named daftnet that listens at two ports, port 1234 TCP and 1234 UDP where the expected client ports are the default random ports a system may choose, plus the same port numbers the server listens at, with further dynamic ports requiring kernel modules to be loaded:</p>
<dl> 
 
<dd> <pre>    # Setup service
    server_daftnet_ports=&quot;tcp/1234 udp/1234&quot;
    client_daftnet_ports=&quot;default 1234&quot;
    require_daftnet_modules=&quot;ip_conntrack_daftnet&quot;
    require_daftnet_nat_modules=&quot;ip_nat_daftnet
    
    interface eth0 lan0
      server daftnet accept
     
    interface eth1 lan1
      client daftnet reject
    
    router lan2lan inface eth0 outface eth1
      route daftnet accept
    </pre> </dd>
</dl>
<p>Where multiple ports are provides (as per the example), FireHOL simply determines all of the combinations of client and server ports and generates multiple <a href="/docs/linux/man/8-iptables/">iptables</a>(8) statements to match them.</p>
<p>To create more complex rules, or stateless rules, you will need to create a bash function prefixed rules_ e.g. rules_myservice. The best reference is the many such functions in the main <a href="/docs/linux/man/1-firehol/">firehol</a>(1) script.</p>
<p>When adding a service which uses modules, or via a custom function, you may also wish to include the following:</p> <p>ALL_SHOULD_ALSO_RUN=“${ALL_SHOULD_ALSO_RUN} <i>myservice</i>”</p> <p>which will ensure your service is set-up correctly as part of the all service.</p> <p><b>Note</b></p>
<p>To allow definitions to be shared you can instead create files and install them in the /etc/firehol/services directory with a .conf extension.</p>
<p>The first line must read:</p>
<dl> 
 
<dd> <pre>#FHVER: 1:213
    </pre> </dd>
</dl>
<p>1 is the service definition API version. It will be changed if the API is ever modified. The 213 originally referred to a FireHOL 1.x minor version but is no longer checked.</p>
<p>FireHOL will refuse to run if the API version does not match the expected one.</p> <h2>DEFINITIONS</h2>
<dl> 
<dt>•</dt> 
<dd>firehol-interface(5) - interface definition</dd> 
<dt>•</dt> 
<dd>firehol-router(5) - router definition</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt>•</dt> 
<dd>firehol-policy(5) - policy command</dd> 
<dt>•</dt> 
<dd>firehol-protection(5) - protection command</dd> 
<dt>•</dt> 
<dd>firehol-server(5) - server, route commands</dd> 
<dt>•</dt> 
<dd>firehol-client(5) - client command</dd> 
<dt>•</dt> 
<dd>firehol-group(5) - group command</dd>
</dl> <h2>HELPER COMMANDS</h2>
<p>These helpers can be used in interface and router definitions as well as before them:</p>
<dl> 
<dt>•</dt> 
<dd>firehol-iptables(5) - iptables helper</dd> 
<dt>•</dt> 
<dd>firehol-masquerade(5) - masquerade helper</dd>
</dl>
<p>This helper can be used in router definitions as well as before any router or interface:</p>
<dl> 
<dt>•</dt> 
<dd>firehol-tcpmss(5) - tcpmss helper</dd>
</dl> <h2>CONFIGURATION HELPER COMMANDS</h2>
<p>These helpers should only be used outside of interface and router definitions (i.e. before the first interface is defined).</p>
<dl> 
<dt>•</dt> 
<dd>firehol-version(5) - version config helper</dd> 
<dt>•</dt> 
<dd>firehol-action(5) - action config helper</dd> 
<dt>•</dt> 
<dd>firehol-blacklist(5) - blacklist config helper</dd> 
<dt>•</dt> 
<dd>firehol-classify(5) - classify config helper</dd> 
<dt>•</dt> 
<dd>firehol-connmark(5) - connmark config helper</dd> 
<dt>•</dt> 
<dd>firehol-dscp(5) - dscp config helper</dd> 
<dt>•</dt> 
<dd>firehol-mac(5) - mac config helper</dd> 
<dt>•</dt> 
<dd>firehol-mark(5) - mark config helper</dd> 
<dt>•</dt> 
<dd>firehol-nat(5) - nat, snat, dnat, redirect helpers</dd> 
<dt>•</dt> 
<dd>firehol-proxy(5) - transparent proxy/squid helpers</dd> 
<dt>•</dt> 
<dd>firehol-tos(5) - tos config helper</dd> 
<dt>•</dt> 
<dd>firehol-tosfix(5) - tosfix config helper</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol-defaults.conf(5) - control variables</dd> 
<dt>•</dt> 
<dd>firehol-services(5) - services list</dd> 
<dt>•</dt> 
<dd>firehol-actions(5) - actions for rules</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
