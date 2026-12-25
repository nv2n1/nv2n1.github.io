---
title: "nftables(8)"
name: "nftables"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nftables/"
description: "nft – Administration tool of the nftables framework for packet filtering and classification"
---

<p>nft – Administration tool of the nftables framework for packet filtering and classification</p> <h2>SYNOPSIS</h2>
<pre><code>nft [ -nNscaeSupyjtT ] [ -I directory ] [ -f filename | -i | cmd ...]
nft -h
nft -v</code></pre><h2>DESCRIPTION</h2>
<p>nft is the command line tool used to set up, maintain and inspect packet filtering and classification rules in the Linux kernel, in the nftables framework. The Linux kernel subsystem is known as nf_tables, and ‘nf’ stands for Netfilter.</p> <h2>OPTIONS</h2>
<p>The command accepts several different options which are documented here in groups for better understanding of their meaning. You can get information about options by running <b>nft --help</b>.</p>
<p><b>General options:</b></p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help message and all options.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Show version.</p>
<p><b>-V</b></p>
<p>Show long version information, including compile-time configuration.</p>
<p><b>Ruleset input handling options that specify to how to load rulesets:</b></p>
<p><b>-f</b>, <b>--file </b><b></b><i>filename</i></p>
<p>Read input from <i>filename</i>. If <i>filename</i> is -, read from stdin. The directory path to this file is inserted at the beginning the list of directories to be searched for included files (see <b>-I/--includepath</b>).</p>
<p><b>-D</b>, <b>--define </b><b></b><i>name=value</i></p>
<p>Define a variable. You can only combine this option with <i>-f</i>.</p>
<p><b>-i</b>, <b>--interactive</b></p>
<p>Read input from an interactive readline CLI. You can use quit to exit, or use the EOF marker, normally this is CTRL-D.</p>
<p><b>-I</b>, <b>--includepath directory</b></p>
<p>Add the directory <i>directory</i> to the list of directories to be searched for included files. This option may be specified multiple times.</p>
<p><b>-c</b>, <b>--check</b></p>
<p>Check commands validity without actually applying the changes.</p>
<p><b>-o</b>, <b>--optimize</b></p>
<p>Optimize your ruleset. You can combine this option with <i>-c</i> to inspect the proposed optimizations.</p>
<p><b>Ruleset list output formatting that modify the output of the list ruleset command:</b></p>
<p><b>-a</b>, <b>--handle</b></p>
<p>Show object handles in output.</p>
<p><b>-s</b>, <b>--stateless</b></p>
<p>Omit stateful information of rules and stateful objects.</p>
<p><b>-t</b>, <b>--terse</b></p>
<p>Omit contents of sets from output.</p>
<p><b>-S</b>, <b>--service</b></p>
<p>Translate ports to service names as defined by /etc/services.</p>
<p><b>-N</b>, <b>--reversedns</b></p>
<p>Translate IP address to names via reverse DNS lookup. This may slow down your listing since it generates network traffic.</p>
<p><b>-u</b>, <b>--guid</b></p>
<p>Translate numeric UID/GID to names as defined by /etc/passwd and /etc/group.</p>
<p><b>-n</b>, <b>--numeric</b></p>
<p>Print fully numerical output.</p>
<p><b>-y</b>, <b>--numeric-priority</b></p>
<p>Display base chain priority numerically.</p>
<p><b>-p</b>, <b>--numeric-protocol</b></p>
<p>Display layer 4 protocol numerically.</p>
<p><b>-T</b>, <b>--numeric-time</b></p>
<p>Show time, day and hour values in numeric format.</p>
<p><b>Command output formatting:</b></p>
<p><b>-e</b>, <b>--echo</b></p>
<p>When inserting items into the ruleset using <b>add</b>, <b>insert</b> or <b>replace</b> commands, print notifications just like <b>nft monitor</b>.</p>
<p><b>-j</b>, <b>--json</b></p>
<p>Format output in JSON. See <a href="/docs/linux/man/5-libnftables-json/">libnftables-json</a>(5) for a schema description.</p>
<p><b>-d</b>, <b>--debug</b> <i>level</i></p>
<p>Enable debugging output. The debug level can be any of <b>scanner</b>, <b>parser</b>, <b>eval</b>, <b>netlink</b>, <b>mnl</b>, <b>proto-ctx</b>, <b>segtree</b>, <b>all</b>. You can combine more than one by separating by the <i>,</i> symbol, for example <i>-d eval,mnl</i>.</p> <h2>INPUT FILE FORMATS</h2> <h3>LEXICAL CONVENTIONS</h3>
<p>Input is parsed line-wise. When the last character of a line, just before the newline character, is a non-quoted backslash (\), the next line is treated as a continuation. Multiple commands on the same line can be separated using a semicolon (;).</p>
<p>A hash sign (#) begins a comment. All following characters on the same line are ignored.</p>
<p>Identifiers begin with an alphabetic character (a-z,A-Z), followed by zero or more alphanumeric characters (a-z,A-Z,0-9) and the characters slash (/), backslash (\), underscore (_) and dot (.). Identifiers using different characters or clashing with a keyword need to be enclosed in double quotes (&quot;).</p> <h3>INCLUDE FILES</h3> <pre><b>include</b> <i>filename</i></pre> <p>Other files can be included by using the <b>include</b> statement. The directories to be searched for include files can be specified using the <b>-I</b>/<b>--includepath</b> option. You can override this behaviour either by prepending ‘./’ to your path to force inclusion of files located in the current working directory (i.e. relative path) or / for file location expressed as an absolute path.</p>
<p>If <b>-I</b>/<b>--includepath</b> is not specified, then nft relies on the default directory that is specified at compile time. You can retrieve this default directory via the <b>-h</b>/<b>--help</b> option.</p>
<p>Include statements support the usual shell wildcard symbols (<b>,?,[]). Having no matches for an include statement is not an error, if wildcard symbols are used in the include statement. This allows having potentially empty include directories for statements like </b><b></b><b>include &quot;/etc/firewall/rules/</b><b>&quot;</b>. The wildcard matches are loaded in the collation order of the C locale. Files beginning with dot (.) are not matched by include statements.</p> <h3>SYMBOLIC VARIABLES</h3> <pre><b>define</b> <i>variable</i> <b>=</b> <i>expr</i>
<b>undefine</b> <i>variable</i>
<b>redefine</b> <i>variable</i> <b>=</b> <i>expr</i>
<b>$variable</b></pre> <p>Symbolic variables can be defined using the <b>define</b> statement. Variable references are expressions and can be used to initialize other variables. The scope of a definition is the current block and all blocks contained within. Symbolic variables can be undefined using the <b>undefine</b> statement, and modified using the <b>redefine</b> statement.</p>
<p><b>Using symbolic variables</b>.</p>
 <pre>define int_if1 = eth0
define int_if2 = eth1
define int_ifs = { $int_if1, $int_if2 }
redefine int_if2 = wlan0
undefine int_if2
filter input iif $int_ifs accept</pre>  <h2>ADDRESS FAMILIES</h2>
<p>Address families determine the type of packets which are processed. For each address family, the kernel contains so called hooks at specific stages of the packet processing paths, which invoke nftables if rules for these hooks exist.</p>
<table> <tr> <td style="vertical-align: top;"><b>ip</b></td> <td style="vertical-align: top;">IPv4 address family.</td> </tr> <tr> <td style="vertical-align: top;"><b>ip6</b></td> <td style="vertical-align: top;">IPv6 address family.</td> </tr> <tr> <td style="vertical-align: top;"><b>inet</b></td> <td style="vertical-align: top;">Internet (IPv4/IPv6) address family.</td> </tr> <tr> <td style="vertical-align: top;"><b>arp</b></td> <td style="vertical-align: top;">ARP address family, handling IPv4 ARP packets.</td> </tr> <tr> <td style="vertical-align: top;"><b>bridge</b></td> <td style="vertical-align: top;">Bridge address family, handling packets which traverse a bridge device.</td> </tr> <tr> <td style="vertical-align: top;"><b>netdev</b></td> <td style="vertical-align: top;">Netdev address family, handling packets on ingress and egress.</td> </tr>
</table>

<p>All nftables objects exist in address family specific namespaces, therefore all identifiers include an address family. If an identifier is specified without an address family, the <b>ip</b> family is used by default.</p> <h3>IPV4/IPV6/INET ADDRESS FAMILIES</h3>
<p>The IPv4/IPv6/Inet address families handle IPv4, IPv6 or both types of packets. They contain five hooks at different packet processing stages in the network stack.</p>
<p><b>Table 1. IPv4/IPv6/Inet address family hooks</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Hook</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">prerouting</td> <td style="vertical-align: top;">All packets entering the system are processed by the prerouting hook. It is invoked before the routing process and is used for early filtering or changing packet attributes that affect routing.</td> </tr> <tr> <td style="vertical-align: top;">input</td> <td style="vertical-align: top;">Packets delivered to the local system are processed by the input hook.</td> </tr> <tr> <td style="vertical-align: top;">forward</td> <td style="vertical-align: top;">Packets forwarded to a different host are processed by the forward hook.</td> </tr> <tr> <td style="vertical-align: top;">output</td> <td style="vertical-align: top;">Packets sent by local processes are processed by the output hook.</td> </tr> <tr> <td style="vertical-align: top;">postrouting</td> <td style="vertical-align: top;">All packets leaving the system are processed by the postrouting hook.</td> </tr> <tr> <td style="vertical-align: top;">ingress</td> <td style="vertical-align: top;">All packets entering the system are processed by this hook. It is invoked before layer 3 protocol handlers, hence before the prerouting hook, and it can be used for filtering and policing. Ingress is only available for Inet family (since Linux kernel 5.10).</td> </tr>
</table>
 <h3>ARP ADDRESS FAMILY</h3>
<p>The ARP address family handles ARP packets received and sent by the system. It is commonly used to mangle ARP packets for clustering.</p>
<p><b>Table 2. ARP address family hooks</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Hook</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">input</td> <td style="vertical-align: top;">Packets delivered to the local system are processed by the input hook.</td> </tr> <tr> <td style="vertical-align: top;">output</td> <td style="vertical-align: top;">Packets send by the local system are processed by the output hook.</td> </tr>
</table>
 <h3>BRIDGE ADDRESS FAMILY</h3>
<p>The bridge address family handles Ethernet packets traversing bridge devices.</p>
<p>The list of supported hooks is identical to IPv4/IPv6/Inet address families above.</p> <h3>NETDEV ADDRESS FAMILY</h3>
<p>The Netdev address family handles packets from the device ingress and egress path. This family allows you to filter packets of any ethertype such as ARP, VLAN 802.1q, VLAN 802.1ad (Q-in-Q) as well as IPv4 and IPv6 packets.</p>
<p><b>Table 3. Netdev address family hooks</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Hook</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">ingress</td> <td style="vertical-align: top;">All packets entering the system are processed by this hook. It is invoked after the network taps (ie. <b>tcpdump</b>), right after <b>tc</b> ingress and before layer 3 protocol handlers, it can be used for early filtering and policing.</td> </tr> <tr> <td style="vertical-align: top;">egress</td> <td style="vertical-align: top;">All packets leaving the system are processed by this hook. It is invoked after layer 3 protocol handlers and before <b>tc</b> egress. It can be used for late filtering and policing.</td> </tr>
</table>

<p>Tunneled packets (such as <b>vxlan</b>) are processed by netdev family hooks both in decapsulated and encapsulated (tunneled) form. So a packet can be filtered on the overlay network as well as on the underlying network.</p>
<p>Note that the order of netfilter and <b>tc</b> is mirrored on ingress versus egress. This ensures symmetry for NAT and other packet mangling.</p>
<p>Ingress packets which are redirected out some other interface are only processed by netfilter on egress if they have passed through netfilter ingress processing before. Thus, ingress packets which are redirected by <b>tc</b> are not subjected to netfilter. But they are if they are redirected by <b>netfilter</b> on ingress. Conceptually, tc and netfilter can be thought of as layers, with netfilter layered above tc: If the packet hasn’t been passed up from the tc layer to the netfilter layer, it’s not subjected to netfilter on egress.</p> <h2>RULESET</h2> <pre>{<b>list</b> | <b>flush</b>} <b>ruleset</b> [<i>family</i>]</pre> <p>The <b>ruleset</b> keyword is used to identify the whole set of tables, chains, etc. currently in place in kernel. The following <b>ruleset</b> commands exist:</p>
<table> <tr> <td style="vertical-align: top;"><b>list</b></td> <td style="vertical-align: top;">Print the ruleset in human-readable format.</td> </tr> <tr> <td style="vertical-align: top;"><b>flush</b></td> <td style="vertical-align: top;">Clear the whole ruleset. Note that, unlike iptables, this will remove all tables and whatever they contain, effectively leading to an empty ruleset - no packet filtering will happen anymore, so the kernel accepts any valid packet it receives.</td> </tr>
</table>

<p>It is possible to limit <b>list</b> and <b>flush</b> to a specific address family only. For a list of valid family names, see the section called “ADDRESS FAMILIES” above.</p>
<p>By design, <b>list ruleset</b> command output may be used as input to <b>nft -f</b>. Effectively, this is the nft-equivalent of <b>iptables-save</b> and <b>iptables-restore</b>.</p> <h2>TABLES</h2> <pre>{<b>add</b> | <b>create</b>} <b>table</b> [<i>family</i>] <i>table</i> [<b>{</b> [<b>comment</b> <i>comment</i> <b>;</b>] [<b>flags</b> <i>flags</i> <b>;</b>] <b>}</b>]
{<b>delete</b> | <b>destroy</b> | <b>list</b> | <b>flush</b>} <b>table</b> [<i>family</i>] <i>table</i>
<b>list tables</b> [<i>family</i>]
<b>delete table</b> [<i>family</i>] <b>handle</b> <i>handle</i>
<b>destroy table</b> [<i>family</i>] <b>handle</b> <i>handle</i></pre> <p>Tables are containers for chains, sets and stateful objects. They are identified by their address family and their name. The address family must be one of <b>ip</b>, <b>ip6</b>, <b>inet</b>, <b>arp</b>, <b>bridge</b>, <b>netdev</b>. The <b>inet</b> address family is a dummy family which is used to create hybrid IPv4/IPv6 tables. The <b>meta expression nfproto</b> keyword can be used to test which family (ipv4 or ipv6) context the packet is being processed in. When no address family is specified, <b>ip</b> is used by default. The only difference between add and create is that the former will not return an error if the specified table already exists while <b>create</b> will return an error.</p>
<p><b>Table 4. Table flags</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Flag</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">dormant</td> <td style="vertical-align: top;">table is not evaluated any more (base chains are unregistered).</td> </tr> <tr> <td style="vertical-align: top;">owner</td> <td style="vertical-align: top;">table is owned by the creating process.</td> </tr> <tr> <td style="vertical-align: top;">persist</td> <td style="vertical-align: top;">table shall outlive the owning process.</td> </tr>
</table>

<p>Creating a table with flag <b>owner</b> excludes other processes from manipulating it or its contents. By default, it will be removed when the process exits. Setting flag <b>persist</b> will prevent this and the resulting orphaned table will accept a new owner, e.g. a restarting daemon maintaining the table. <br/>
</p>
<p><b>Add, change, delete a table</b>.</p>
 <pre># start nft in interactive mode
nft --interactive
# create a new table.
create table inet mytable
# add a new base chain: get input packets
add chain inet mytable myin { type filter hook input priority filter; }
# add a single counter to the chain
add rule inet mytable myin counter
# disable the table temporarily -- rules are not evaluated anymore
add table inet mytable { flags dormant; }
# make table active again:
add table inet mytable</pre> 
<table> <tr> <td style="vertical-align: top;"><b>add</b></td> <td style="vertical-align: top;">Add a new table for the given family with the given name.</td> </tr> <tr> <td style="vertical-align: top;"><b>delete</b></td> <td style="vertical-align: top;">Delete the specified table.</td> </tr> <tr> <td style="vertical-align: top;"><b>destroy</b></td> <td style="vertical-align: top;">Delete the specified table, it does not fail if it does not exist.</td> </tr> <tr> <td style="vertical-align: top;"><b>list</b></td> <td style="vertical-align: top;">List all chains and rules of the specified table.</td> </tr> <tr> <td style="vertical-align: top;"><b>flush</b></td> <td style="vertical-align: top;">Flush all chains and rules of the specified table.</td> </tr>
</table>
 <h2>CHAINS</h2> <pre>{<b>add</b> | <b>create</b>} <b>chain</b> [<i>family</i>] <i>table</i> <i>chain</i> [<b>{ type</b> <i>type</i> <b>hook</b> <i>hook</i> [<i>DEVICE</i>] <b>priority</b> <i>priority</i> <b>;</b> [<b>policy</b> <i>policy</i> <b>;</b>] [<b>comment</b> <i>comment</i> <b>;</b>] <b>}</b>]
{<b>delete</b> | <b>destroy</b> | <b>list</b> | <b>flush</b>} <b>chain</b> [<i>family</i>] <i>table</i> <i>chain</i>
<b>list chains</b> [<i>family</i>]
<b>delete chain</b> [<i>family</i>] <i>table</i> <b>handle</b> <i>handle</i>
<b>destroy chain</b> [<i>family</i>] <i>table</i> <b>handle</b> <i>handle</i>
<b>rename chain</b> [<i>family</i>] <i>table</i> <i>chain</i> <i>newname</i>
<i>DEVICE</i> := {<b>device</b> <i>DEVICE_NAME</i> | <b>devices = {</b> <i>DEVICE_LIST</i> <b>}</b>}
<i>DEVICE_LIST</i> := <i>DEVICE_NAME</i> [<b>,</b> <i>DEVICE_LIST</i>]
<i>DEVICE_NAME</i> := <i>string</i> | <i>string</i><b>*</b></pre> <p>Chains are containers for rules. They exist in two kinds, base chains and regular chains. A base chain is an entry point for packets from the networking stack, a regular chain may be used as jump target and is used for better rule organization. Regular chains can be anonymous, see <b>VERDICT STATEMENT</b> examples for details.</p>
<table> <tr> <td style="vertical-align: top;"><b>add</b></td> <td style="vertical-align: top;">Add a new chain in the specified table. When a hook and priority value are specified, the chain is created as a base chain and hooked up to the networking stack.</td> </tr> <tr> <td style="vertical-align: top;"><b>create</b></td> <td style="vertical-align: top;">Similar to the <b>add</b> command, but returns an error if the chain already exists.</td> </tr> <tr> <td style="vertical-align: top;"><b>delete</b></td> <td style="vertical-align: top;">Delete the specified chain. The chain must not contain any rules or be used as jump target.</td> </tr> <tr> <td style="vertical-align: top;"><b>destroy</b></td> <td style="vertical-align: top;">Delete the specified chain, it does not fail if it does not exist. The chain must not contain any rules or be used as jump target.</td> </tr> <tr> <td style="vertical-align: top;"><b>rename</b></td> <td style="vertical-align: top;">Rename the specified chain.</td> </tr> <tr> <td style="vertical-align: top;"><b>list</b></td> <td style="vertical-align: top;">List all rules of the specified chain.</td> </tr> <tr> <td style="vertical-align: top;"><b>flush</b></td> <td style="vertical-align: top;">Flush all rules of the specified chain.</td> </tr>
</table>

<p>For base chains, <b>type</b>, <b>hook</b> and <b>priority</b> parameters are mandatory.</p>
<p><b>Table 5. Supported chain types</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Type</b></td> <td style="vertical-align: top;"><b>Families</b></td> <td style="vertical-align: top;"><b>Hooks</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">filter</td> <td style="vertical-align: top;">all</td> <td style="vertical-align: top;">all</td> <td style="vertical-align: top;">Standard chain type to use in doubt.</td> </tr> <tr> <td style="vertical-align: top;">nat</td> <td style="vertical-align: top;">ip, ip6, inet</td> <td style="vertical-align: top;">prerouting, input, output, postrouting</td> <td style="vertical-align: top;">Chains of this type perform Native Address Translation based on conntrack entries. Only the first packet of a connection actually traverses this chain - its rules usually define details of the created conntrack entry (NAT statements for instance).</td> </tr> <tr> <td style="vertical-align: top;">route</td> <td style="vertical-align: top;">ip, ip6, inet</td> <td style="vertical-align: top;">output</td> <td style="vertical-align: top;">If a packet has traversed a chain of this type and is about to be accepted, a new route lookup is performed if relevant parts of the IP header have changed. This allows one to e.g. implement policy routing selectors in nftables.</td> </tr>
</table>

<p>Apart from the special cases illustrated above (e.g. <b>nat</b> type not supporting <b>forward</b> hook or <b>route</b> type only supporting <b>output</b> hook), there are three further quirks worth noticing:</p>

<p>•The netdev family supports merely two combinations, namely <b>filter</b> type with <b>ingress</b> hook and <b>filter</b> type with <b>egress</b> hook. Base chains in this family also require the <i>DEVICE</i> parameter to be present since they exist per interface only.</p>

<p>•The arp family supports only the <b>input</b> and <b>output</b> hooks, both in chains of type <b>filter</b>.</p>

<p>•The inet family also supports the <b>ingress</b> hook (since Linux kernel 5.10), to filter IPv4 and IPv6 packet at the same location as the netdev <b>ingress</b> hook. This inet hook allows you to share sets and maps between the usual <b>prerouting</b>, <b>input</b>, <b>forward</b>, <b>output</b>, <b>postrouting</b> and this <b>ingress</b> hook.</p>
<p>The <b>device</b> parameter accepts a network interface name as a string, and is required when adding a base chain that filters traffic on the ingress or egress hooks. Any ingress or egress chains will only filter traffic from the interface specified in the <b>device</b> parameter. The same base chain may be used for multiple devices by using the <b>devices</b> parameter instead.</p>
<p>With newer kernels there is also basic support for wildcards in <i>DEVICE_NAME</i> by specifying an asterisk suffix. The chain will apply to all interfaces matching the given prefix. Use the <b>list hooks</b> command to see the current status.</p>
<p>The <b>priority</b> parameter accepts a signed integer value or a standard priority name which specifies the order in which chains with the same <b>hook</b> value are traversed (regardless of the table to which they belong). The ordering is ascending: for each hook, chains with lower priority values are evaluated before those with higher ones. The ordering of chains with identical priority is undefined.</p>
<p>With <b>nat</b> type chains, there’s a lower excluding limit of -200 for <b>priority</b> values, because conntrack hooks at this priority and NAT requires it.</p>
<p>Standard priority values can be replaced with easily memorizable names. Not all names make sense in every family with every hook (see the compatibility matrices below) but their numerical value can still be used for prioritizing chains.</p>
<p>These names and values are defined and made available based on what priorities are used by xtables when registering their default chains.</p>
<p>Most of the families use the same values, but bridge uses different ones from the others. See the following tables that describe the values and compatibility.</p>
<p><b>Table 6. Standard priority names, family and hook compatibility matrix</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Value</b></td> <td style="vertical-align: top;"><b>Families</b></td> <td style="vertical-align: top;"><b>Hooks</b></td> </tr> <tr> <td style="vertical-align: top;">raw</td> <td style="vertical-align: top;">-300</td> <td style="vertical-align: top;">ip, ip6, inet</td> <td style="vertical-align: top;">all</td> </tr> <tr> <td style="vertical-align: top;">mangle</td> <td style="vertical-align: top;">-150</td> <td style="vertical-align: top;">ip, ip6, inet</td> <td style="vertical-align: top;">all</td> </tr> <tr> <td style="vertical-align: top;">dstnat</td> <td style="vertical-align: top;">-100</td> <td style="vertical-align: top;">ip, ip6, inet</td> <td style="vertical-align: top;">prerouting</td> </tr> <tr> <td style="vertical-align: top;">filter</td> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">ip, ip6, inet, arp, netdev</td> <td style="vertical-align: top;">all</td> </tr> <tr> <td style="vertical-align: top;">security</td> <td style="vertical-align: top;">50</td> <td style="vertical-align: top;">ip, ip6, inet</td> <td style="vertical-align: top;">all</td> </tr> <tr> <td style="vertical-align: top;">srcnat</td> <td style="vertical-align: top;">100</td> <td style="vertical-align: top;">ip, ip6, inet</td> <td style="vertical-align: top;">postrouting</td> </tr>
</table>

<p><b>Table 7. Standard priority names and hook compatibility for the bridge family</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Name</td> <td style="vertical-align: top;">Value</td> <td style="vertical-align: top;">Hooks</td> </tr> <tr> <td style="vertical-align: top;">dstnat</td> <td style="vertical-align: top;">-300</td> <td style="vertical-align: top;">prerouting</td> </tr> <tr> <td style="vertical-align: top;">filter</td> <td style="vertical-align: top;">-200</td> <td style="vertical-align: top;">all</td> </tr> <tr> <td style="vertical-align: top;">out</td> <td style="vertical-align: top;">100</td> <td style="vertical-align: top;">output</td> </tr> <tr> <td style="vertical-align: top;">srcnat</td> <td style="vertical-align: top;">300</td> <td style="vertical-align: top;">postrouting</td> </tr>
</table>

<p>Basic arithmetic expressions (addition and subtraction) can also be achieved with these standard names to ease relative prioritizing, e.g. <b>mangle - 5</b> stands for <b>-155</b>. Values will also be printed like this until the value is not further than 10 from the standard value.</p>
<p>Base chains also allow one to set the chain’s <b>policy</b>, i.e. what happens to packets not explicitly accepted or refused in contained rules. Supported policy values are <b>accept</b> (which is the default) or <b>drop</b>.</p> <h2>RULES</h2> <pre>{<b>add</b> | <b>insert</b>} <b>rule</b> [<i>family</i>] <i>table</i> <i>chain</i> [<b>handle</b> <i>handle</i> | <b>index</b> <i>index</i>] <i>statement</i> ... [<b>comment</b> <i>comment</i>]
<b>replace rule</b> [<i>family</i>] <i>table</i> <i>chain</i> <b>handle</b> <i>handle</i> <i>statement</i> ... [<b>comment</b> <i>comment</i>]
{<b>delete</b> | <b>reset</b>} <b>rule</b> [<i>family</i>] <i>table</i> <i>chain</i> <b>handle</b> <i>handle</i>
<b>destroy rule</b> [<i>family</i>] <i>table</i> <i>chain</i> <b>handle</b> <i>handle</i>
<b>reset rules</b> [<i>family</i>] [<i>table</i> [<i>chain</i>]]</pre> <p>Rules are added to chains in the given table. If the family is not specified, the ip family is used. Rules are constructed from two kinds of components according to a set of grammatical rules: expressions and statements.</p>
<p>The add and insert commands support an optional location specifier, which is either a <i>handle</i> or the <i>index</i> (starting at zero) of an existing rule. Internally, rule locations are always identified by <i>handle</i> and the translation from <i>index</i> happens in userspace. This has two potential implications in case a concurrent ruleset change happens after the translation was done: The effective rule index might change if a rule was inserted or deleted before the referred one. If the referred rule was deleted, the command is rejected by the kernel just as if an invalid <i>handle</i> was given.</p>
<p>A <i>comment</i> is a single word or a double-quoted (&quot;) multi-word string which can be used to make notes regarding the actual rule. <b>Note:</b> If you use bash for adding rules, you have to escape the quotation marks, e.g. \&quot;enable ssh for servers\&quot;.</p>
<table> <tr> <td style="vertical-align: top;"><b>add</b></td> <td style="vertical-align: top;">Add a new rule described by the list of statements. The rule is appended to the given chain unless a location is specified, in which case the rule is inserted after the specified rule.</td> </tr> <tr> <td style="vertical-align: top;"><b>insert</b></td> <td style="vertical-align: top;">Same as <b>add</b> except the rule is inserted at the beginning of the chain or before the specified rule.</td> </tr> <tr> <td style="vertical-align: top;"><b>replace</b></td> <td style="vertical-align: top;">Similar to <b>add</b>, but the rule replaces the specified rule.</td> </tr> <tr> <td style="vertical-align: top;"><b>delete</b></td> <td style="vertical-align: top;">Delete the specified rule.</td> </tr> <tr> <td style="vertical-align: top;"><b>destroy</b></td> <td style="vertical-align: top;">Delete the specified rule, it does not fail if it does not exist.</td> </tr> <tr> <td style="vertical-align: top;"><b>reset</b></td> <td style="vertical-align: top;">Reset rule-contained state, e.g. counter and quota statement values.</td> </tr>
</table>

<p><b>add a rule to ip table output chain</b>.</p>
 <pre>nft add rule filter output ip daddr 192.168.0.0/24 accept # 'ip filter' is assumed
# same command, slightly more verbose
nft add rule ip filter output ip daddr 192.168.0.0/24 accept</pre> <p><b>delete rule from inet table</b>.</p>
 <pre># nft -a list ruleset
table inet filter {
        chain input {
                type filter hook input priority filter; policy accept;
                ct state established,related accept # handle 4
                ip saddr 10.1.1.1 tcp dport ssh accept # handle 5
          ...
# delete the rule with handle 5
nft delete rule inet filter input handle 5</pre>  <h2>OVERALL EVALUATION OF THE RULESET</h2>
<p>This is a summary of how the ruleset is evaluated.</p>

<p>•Even if a packet is accepted by the ruleset it may still get discarded by other means, for example Linux generally ignores various ICMP types and there are sysctl options like net.ipv{4,6}.conf.*.forwarding or net.ipv4.conf.*.rp_filter.</p>

<p>•Tables are merely a concept of nftables to structure the ruleset. They are not relevant to the evaluation of the ruleset.</p>

<p>•Packets traverse the network stack and at various hooks (see the section called “ADDRESS FAMILIES” above for lists of hooks per address family) they’re evaluated by any base chains attached to these hooks.</p>

<p>•Base chains may call regular chains (via <b>jump</b> and <b>goto</b>). Regular chains can call other regular chains. Evaluation continues in the called chain. Chains residing in a different table cannot be called.</p>

<p>•For each hook, the attached chains are evaluated in order of their priorities. Chains with lower priority values are evaluated before those with higher ones. The order of chains with the same priority value is undefined.</p>

<p>•An <b>accept</b> verdict (including an implict one via the base chain’s policy) ends the evaluation of the current base chain. It is not relevant if the <b>accept</b> verdict is issued in the base chain itself or a regular chain called from the base chain. The packet advances to the next base chain. Thus a packet is ultimately accepted if and only if no (matching) rule or base chain policy issues a <b>drop</b> verdict. All this applies to verdict-like statements that imply <b>accept</b>, for example the NAT statements.</p>

<p>•A <b>drop</b> verdict (including an implict one via the base chain’s policy) immediately ends the evaluation of the whole ruleset. No further chains of any hook are consulted. It is therefore not possible to have a <b>drop</b> verdict changed to an <b>accept</b> in a later chain. This also applies to other terminal statements that imply <b>drop</b>, for example <b>reject</b>. Thus, if any base chain uses drop as its policy, the same base chain (or a regular chain directly or indirectly called by it) must contain at least one matching <b>accept</b> rule or the packet will be dropped.</p>

<p>•Given the semantics of <b>accept</b>/<b>drop</b> and only with respect to the utlimate decision of whether a packet is accepted or dropped, the ordering of the various base chains per hook via their priorities matters only in so far, as any of them modifies the packet or its meta data and that has an influence on the verdicts issued by the chains – other than that, the ordering shouldn’t matter (except for performance and other side effects). It also means that short-circuiting the ultimate decision is only possible via <b>drop</b> verdicts (respectively verdict-like statements that imply <b>drop</b>, for example <b>reject</b>).</p>

<p>•A <b>jump</b> verdict causes the current position to be stored in the call stack of chains and evaluation to continue at the beginning of the called regular chain. Called chains must be from the same table and cannot be base chains. When the end of the called chain is reached, an implicit <b>return</b> verdict is issued. Other verdicts (respectively verdict-like statements) are processed as described above and below.</p>

<p>•A <b>goto</b> verdict is equal to <b>jump</b> except that the current position is not stored in the call stack of chains.</p>

<p>•A <b>return</b> verdict ends the evaluation of the current chain, pops the most recently added position from the call stack of chains and causes evaluation to continue after that position. When there’s no position to pop (which is the case when the current chain is either the base chain or a regular chain that was reached solely via <b>goto</b> verdicts) it ends the evaluation of the current base chain (and any regular chains called from it) using the base chain’s policy as implicit verdict.</p>

<p>•Examples for <b>jump</b>/<b>goto</b>/<b>return</b>:</p>

<p>•<i>base</i> {<b>jump</b>}→ <i>regular-1</i> {<b>jump</b>}→ <i>regular-2</i> At the end of <i>regular-2</i> or when a <b>return</b> is issued in that, evaluation continues after the <b>jump</b> position in <i>regular-1</i>. At the end of <i>regular-1</i> or when a <b>return</b> is issued in that, evaluation continues after the <b>jump</b> position in <i>base</i>.</p>

<p>•<i>base</i> {<b>jump</b>}→ <i>regular-1</i> {<b>goto</b>}→ <i>regular-2</i> At the end of <i>regular-2</i> or when a <b>return</b> is issued in that, evaluation continues after the <b>jump</b> position in <i>base</i>.</p>

<p>•<i>base</i> {<b>jump</b>}→ <i>regular-1</i> {<b>jump</b>}→ <i>regular-2</i> {<b>goto</b>}→ <i>regular-3</i> At the end of <i>regular-3</i> or when a <b>return</b> is issued in that, evaluation continues after the <b>jump</b> position in <i>regular-1</i>. At the end of <i>regular-1</i> or when a <b>return</b> is issued in that, evaluation continues after the <b>jump</b> position in <i>base</i>.</p>

<p>•<i>base</i> {<b>jump</b>}→ <i>regular-1</i> {<b>goto</b>}→ <i>regular-2</i> {<b>goto</b>}→ <i>regular-3</i> At the end of <i>regular-3</i> or when a <b>return</b> is issued in that, evaluation continues after the <b>jump</b> position in <i>base</i>.</p>

<p>•Verdicts (that is: <b>accept</b>, <b>drop</b>, <b>jump</b>, <b>goto</b>, <b>return</b> and <b>continue</b>) as well as statements that imply a verdict (like <b>reject</b> or the NAT statements) also end the evaluation of any later statements in their respective rules (respectively cause an error when loading such rules). For example in ... counter accept the counter statement is processed, but in ... accept counter it is not. This does not apply to the comment statement, which is always evaluated.</p> <h2>SETS</h2>
<p>nftables offers two kinds of set concepts. Anonymous sets are sets that have no specific name. The set members are enclosed in curly braces, with commas to separate elements when creating the rule the set is used in. Once that rule is removed, the set is removed as well. They cannot be updated, i.e. once an anonymous set is declared it cannot be changed anymore except by removing/altering the rule that uses the anonymous set.</p>
<p><b>Using anonymous sets to accept particular subnets and ports</b>.</p>
 <pre>nft add rule filter input ip saddr { 10.0.0.0/8, 192.168.0.0/16 } tcp dport { 22, 443 } accept</pre> <p>Named sets are sets that need to be defined first before they can be referenced in rules. Unlike anonymous sets, elements can be added to or removed from a named set at any time. Sets are referenced from rules using an @ prefixed to the sets name.</p>
<p><b>Using named sets to accept addresses and ports</b>.</p>
 <pre>nft add rule filter input ip saddr @allowed_hosts tcp dport @allowed_ports accept</pre> <p>The sets allowed_hosts and allowed_ports need to be created first. The next section describes nft set syntax in more detail.</p>
 <pre><b>add set</b> [<i>family</i>] <i>table</i> <i>set</i> <b>{ type</b> <i>type</i> | <b>typeof</b> <i>expression</i> <b>;</b> [<b>flags</b> <i>flags</i> <b>;</b>] [<b>timeout</b> <i>timeout</i> <b>;</b>] [<b>gc-interval</b> <i>gc-interval</i> <b>;</b>] [<b>elements = {</b> <i>element</i>[<b>,</b> ...] <b>} ;</b>] [<b>size</b> <i>size</i> <b>;</b>] [<b>comment</b> <i>comment</i> <b>;</b><i>] [</i><i></i><b>policy</b><i> 'policy</i> <b>;</b>] [<b>auto-merge ;</b>] <b>}</b>
{<b>delete</b> | <b>destroy</b> | <b>list</b> | <b>flush</b> | <b>reset</b> } <b>set</b> [<i>family</i>] <i>table</i> <i>set</i>
<b>list sets</b> [<i>family</i>] [<i>table</i>]
<b>delete set</b> [<i>family</i>] <i>table</i> <b>handle</b> <i>handle</i>
{<b>add</b> | <b>delete</b> | <b>destroy</b> } <b>element</b> [<i>family</i>] <i>table</i> <i>set</i> <b>{</b> <i>element</i>[<b>,</b> ...] <b>}</b></pre> <p>Sets are element containers of a user-defined data type, they are uniquely identified by a user-defined name and attached to tables. Their behaviour can be tuned with the flags that can be specified at set creation time.</p>
<p>See Set and Map flags below for more details.</p>
<table> <tr> <td style="vertical-align: top;"><b>add</b></td> <td style="vertical-align: top;">Add a new set in the specified table. See the Set specification table below for more information about how to specify properties of a set.</td> </tr> <tr> <td style="vertical-align: top;"><b>delete</b></td> <td style="vertical-align: top;">Delete the specified set.</td> </tr> <tr> <td style="vertical-align: top;"><b>destroy</b></td> <td style="vertical-align: top;">Delete the specified set, it does not fail if it does not exist.</td> </tr> <tr> <td style="vertical-align: top;"><b>list</b></td> <td style="vertical-align: top;">Display the elements in the specified set.</td> </tr> <tr> <td style="vertical-align: top;"><b>flush</b></td> <td style="vertical-align: top;">Remove all elements from the specified set.</td> </tr> <tr> <td style="vertical-align: top;"><b>reset</b></td> <td style="vertical-align: top;">Reset state in all contained elements, e.g. counter and quota statement values.</td> </tr>
</table>

<p><b>Table 8. Set specifications</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">type</td> <td style="vertical-align: top;">data type of set elements</td> <td style="vertical-align: top;">string: ipv4_addr, ipv6_addr, ether_addr, inet_proto, inet_service, mark</td> </tr> <tr> <td style="vertical-align: top;">typeof</td> <td style="vertical-align: top;">data type of set element</td> <td style="vertical-align: top;">expression to derive the data type from</td> </tr> <tr> <td style="vertical-align: top;">flags</td> <td style="vertical-align: top;">set flags</td> <td style="vertical-align: top;">string: constant, dynamic, interval, timeout. Used to describe the sets properties.</td> </tr> <tr> <td style="vertical-align: top;">timeout</td> <td style="vertical-align: top;">time an element stays in the set, mandatory if set is added to from the packet path (ruleset)</td> <td style="vertical-align: top;">string, decimal followed by unit. Units are: d, h, m, s</td> </tr> <tr> <td style="vertical-align: top;">gc-interval</td> <td style="vertical-align: top;">garbage collection interval, only available when timeout or flag timeout are active</td> <td style="vertical-align: top;">string, decimal followed by unit. Units are: d, h, m, s</td> </tr> <tr> <td style="vertical-align: top;">elements</td> <td style="vertical-align: top;">elements contained by the set</td> <td style="vertical-align: top;">set data type</td> </tr> <tr> <td style="vertical-align: top;">size</td> <td style="vertical-align: top;">maximum number of elements in the set, mandatory if set is added to from the packet path (ruleset)</td> <td style="vertical-align: top;">unsigned integer (64 bit)</td> </tr> <tr> <td style="vertical-align: top;">policy</td> <td style="vertical-align: top;">set policy</td> <td style="vertical-align: top;">string: performance [default], memory</td> </tr> <tr> <td style="vertical-align: top;">auto-merge</td> <td style="vertical-align: top;">automatic merge of adjacent/overlapping set elements (only for interval sets)</td> <td style="vertical-align: top;"></td> </tr>
</table>

<p>The <b>gc-interval</b> doesn’t affect element timeout, but it does affect memory reclaim. A large set that rarely has elements that time out can use a higher (less frequent) garbage collection to save cpu time, whereas sets that see many updates with short-lived elements will benefit from a lower interval. Lower intervals ensure the set stays below its maximum size. Internally, a timed-out entry stays around until it is removed by the garbage collector, which also decrements the sets element count. This also means that it is possible to have a set that can not accept more elements, even if all elements timed out, if the <b>gc-interval</b> is set too large.</p>
<p>The <b>size</b> defines the upper limit of the amount of elements that the set can support. Mandatory for sets that are added to from the ruleset with the <b>add</b> and <b>update</b> keywords. Providing the <b>size</b> keyword for sets that are only added to via <b>nft add element</b> allows for a more compact (memory conserving) set implementation selection, but it is not required.</p>
<p>The optional <b>policy</b> keyword can be used to request a more memory-conserving set implementation.</p>
<p><b>auto-merge</b> instructs the nftables frontend to merge adjacent and overlapping ranges. Example: When the set contains range <b>1.2.3.1-1.2.3.4</b>, then adding element <b>1.2.3.2</b> has no effect. Adding <b>1.2.3.5</b> changes the existing range to cover <b>1.2.3.1-1.2.3.5</b>. Without this flag, <b>1.2.3.2</b> can not be added and <b>1.2.3.5</b> is inserted as a new entry.</p>
<p>Equality of a value with a set is given if the value matches exactly one value in the set (which for intervals means that it’s contained in any of them). See the section called “BITMASK TYPE” for the subtle differences between syntactically similarly looking equiality checks of sets and bitmasks.</p> <h2>MAPS</h2> <pre><b>add map</b> [<i>family</i>] <i>table</i> <i>map</i> <b>{ type</b> <i>type</i> | <b>typeof</b> <i>expression</i> [<b>flags</b> <i>flags</i> <b>;</b>] [<b>elements = {</b> <i>element</i>[<b>,</b> ...] <b>} ;</b>] [<b>size</b> <i>size</i> <b>;</b>] [<b>comment</b> <i>comment</i> <b>;</b><i>] [</i><i></i><b>policy</b><i> 'policy</i> <b>;</b>] <b>}</b>
{<b>delete</b> | <b>destroy</b> | <b>list</b> | <b>flush</b> | <b>reset</b> } <b>map</b> [<i>family</i>] <i>table</i> <i>map</i>
<b>list maps</b> [<i>family</i>] [<i>table</i>]</pre> <p>Maps store data based on some specific key used as input. They are uniquely identified by a user-defined name and attached to tables.</p>
<table> <tr> <td style="vertical-align: top;"><b>add</b></td> <td style="vertical-align: top;">Add a new map in the specified table.</td> </tr> <tr> <td style="vertical-align: top;"><b>delete</b></td> <td style="vertical-align: top;">Delete the specified map.</td> </tr> <tr> <td style="vertical-align: top;"><b>destroy</b></td> <td style="vertical-align: top;">Delete the specified map, it does not fail if it does not exist.</td> </tr> <tr> <td style="vertical-align: top;"><b>list</b></td> <td style="vertical-align: top;">Display the elements in the specified map.</td> </tr> <tr> <td style="vertical-align: top;"><b>flush</b></td> <td style="vertical-align: top;">Remove all elements from the specified map.</td> </tr> <tr> <td style="vertical-align: top;"><b>reset</b></td> <td style="vertical-align: top;">Reset state in all contained elements, e.g. counter and quota statement values.</td> </tr>
</table>

<p><b>Table 9. Map specifications</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">type</td> <td style="vertical-align: top;">data type of map elements</td> <td style="vertical-align: top;">string: ipv4_addr, ipv6_addr, ether_addr, inet_proto, inet_service, mark, counter, quota. Counter and quota can’t be used as keys</td> </tr> <tr> <td style="vertical-align: top;">typeof</td> <td style="vertical-align: top;">data type of set element</td> <td style="vertical-align: top;">expression to derive the data type from</td> </tr> <tr> <td style="vertical-align: top;">flags</td> <td style="vertical-align: top;">map flags</td> <td style="vertical-align: top;">string, same as set flags</td> </tr> <tr> <td style="vertical-align: top;">elements</td> <td style="vertical-align: top;">elements contained by the map</td> <td style="vertical-align: top;">map data type</td> </tr> <tr> <td style="vertical-align: top;">size</td> <td style="vertical-align: top;">maximum number of elements in the map</td> <td style="vertical-align: top;">unsigned integer (64 bit)</td> </tr> <tr> <td style="vertical-align: top;">policy</td> <td style="vertical-align: top;">map policy</td> <td style="vertical-align: top;">string: performance [default], memory</td> </tr>
</table>

<p>Users can specify the properties/features that the set/map must support. This allows the kernel to pick an optimal internal representation. If a required flag is missing, the ruleset might still work, as nftables will auto-enable features if it can infer this from the ruleset. This may not work for all cases, however, so it is recommended to specify all required features in the set/map definition manually. Also, some features are mutually exclusive. For example, it is not possible for a set to support intervals and insertion from the packet path.</p>
<p><b>Table 10. Set and Map flags</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Flag</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">constant</td> <td style="vertical-align: top;">Set contents will never change after creation</td> </tr> <tr> <td style="vertical-align: top;">dynamic</td> <td style="vertical-align: top;">Set must support updates from the packet path with the <b>add</b>, <b>update</b> or <b>delete</b> keywords.</td> </tr> <tr> <td style="vertical-align: top;">interval</td> <td style="vertical-align: top;">Set must be able to store intervals (ranges). Cannot be combined with the <b>dynamic</b> flag.</td> </tr> <tr> <td style="vertical-align: top;">timeout</td> <td style="vertical-align: top;">Set must support element timeouts (auto-removal of elements once they expire).</td> </tr>
</table>
 <h2>ELEMENTS</h2> <pre>{<b>add</b> | <b>create</b> | <b>delete</b> | <b>destroy</b> | <b>get</b> | <b>reset</b> } <b>element</b> [<i>family</i>] <i>table</i> <i>set</i> <b>{</b> <i>ELEMENT</i>[<b>,</b> ...] <b>}</b>
<i>ELEMENT</i> := <i>key_expression</i> <i>OPTIONS</i> [<b>:</b> <i>value_expression</i>]
<i>OPTIONS</i> := [<b>timeout</b> <i>TIMESPEC</i>] [<b>expires</b> <i>TIMESPEC</i>] [<b>comment</b> <i>string</i>]
<i>TIMESPEC</i> := [<i>num</i><b>d</b>][<i>num</i><b>h</b>][<i>num</i><b>m</b>][<i>num</i>[<b>s</b>]]</pre> <p>Element-related commands allow one to change contents of named sets and maps. <i>key_expression</i> is typically a value matching the set type. <i>value_expression</i> is not allowed in sets but mandatory when adding to maps, where it matches the data part in its type definition. When deleting from maps, it may be specified but is optional as <i>key_expression</i> uniquely identifies the element.</p>
<p><b>create</b> command is similar to <b>add</b> with the exception that none of the listed elements may already exist.</p>
<p><b>get</b> command is useful to check if an element is contained in a set which may be non-trivial in very large and/or interval sets. In the latter case, the containing interval is returned instead of just the element itself.</p>
<p><b>reset</b> command resets state attached to the given element(s), e.g. counter and quota statement values.</p>
<p><b>Table 11. Element options</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Option</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">timeout</td> <td style="vertical-align: top;">timeout value for sets/maps with flag <b>timeout</b></td> </tr> <tr> <td style="vertical-align: top;">expires</td> <td style="vertical-align: top;">the time until given element expires, useful for ruleset replication only</td> </tr> <tr> <td style="vertical-align: top;">comment</td> <td style="vertical-align: top;">per element comment field</td> </tr>
</table>
 <h2>FLOWTABLES</h2> <pre>{<b>add</b> | <b>create</b>} <b>flowtable</b> [<i>family</i>] <i>table</i> <i>flowtable</i> <b>{ hook</b> <i>hook</i> <b>priority</b> <i>priority</i> <b>; devices = {</b> <i>DEVICE_LIST</i> <b>} ; }</b>
<b>list flowtables</b> [<i>family</i>] [<i>table</i>]
{<b>delete</b> | <b>destroy</b> | <b>list</b>} <b>flowtable</b> [<i>family</i>] <i>table</i> <i>flowtable</i>
<b>delete</b> <b>flowtable</b> [<i>family</i>] <i>table</i> <b>handle</b> <i>handle</i>
<i>DEVICE_LIST</i> := <i>DEVICE_NAME</i> [<b>,</b> <i>DEVICE_LIST</i>]
<i>DEVICE_NAME</i> := <i>string</i> | <i>string</i><b>*</b></pre> <p>Flowtables allow you to accelerate packet forwarding in software. Flowtables entries are represented through a tuple that is composed of the input interface, source and destination address, source and destination port; and layer 3/4 protocols. Each entry also caches the destination interface and the gateway address - to update the destination link-layer address - to forward packets. The ttl and hoplimit fields are also decremented. Hence, flowtables provides an alternative path that allow packets to bypass the classic forwarding path. Flowtables reside in the ingress <b>hook</b> that is located before the prerouting <b>hook</b>. You can select which flows you want to offload through the flow expression from the forward chain. Flowtables are identified by their address family and their name. The address family must be one of ip, ip6, or inet. The inet address family is a dummy family which is used to create hybrid IPv4/IPv6 tables. When no address family is specified, ip is used by default.</p>
<p>The <b>priority</b> can be a signed integer or <b>filter</b> which stands for 0. Addition and subtraction can be used to set relative priority, e.g. filter + 5 equals to 5.</p>
<p>With newer kernels there is basic support for wildcards in <i>DEVICE_LIST</i> by specifying an asterisk suffix. The flowtable will apply to all interfaces matching the given prefix. Use the <b>list hooks</b> command to see the current status.</p>
<table> <tr> <td style="vertical-align: top;"><b>add</b></td> <td style="vertical-align: top;">Add a new flowtable for the given family with the given name.</td> </tr> <tr> <td style="vertical-align: top;"><b>delete</b></td> <td style="vertical-align: top;">Delete the specified flowtable.</td> </tr> <tr> <td style="vertical-align: top;"><b>destroy</b></td> <td style="vertical-align: top;">Delete the specified flowtable, it does not fail if it does not exist.</td> </tr> <tr> <td style="vertical-align: top;"><b>list</b></td> <td style="vertical-align: top;">List all flowtables.</td> </tr>
</table>
 <h2>STATEFUL OBJECTS</h2> <pre>{<b>add</b> | <b>delete</b> | <b>destroy</b> | <b>list</b> | <b>reset</b>} <b>counter</b> [<i>family</i>] <i>table</i> <i>object</i>
{<b>add</b> | <b>delete</b> | <b>destroy</b> | <b>list</b> | <b>reset</b>} <b>quota</b> [<i>family</i>] <i>table</i> <i>object</i>
{<b>add</b> | <b>delete</b> | <b>destroy</b> | <b>list</b>} <b>limit</b> [<i>family</i>] <i>table</i> <i>object</i>
<b>delete</b> <i>counter</i> [<i>family</i>] <i>table</i> <b>handle</b> <i>handle</i>
<b>delete</b> <i>quota</i> [<i>family</i>] <i>table</i> <b>handle</b> <i>handle</i>
<b>delete</b> <i>limit</i> [<i>family</i>] <i>table</i> <b>handle</b> <i>handle</i>
<b>destroy</b> <i>counter</i> [<i>family</i>] <i>table</i> <b>handle</b> <i>handle</i>
<b>destroy</b> <i>quota</i> [<i>family</i>] <i>table</i> <b>handle</b> <i>handle</i>
<b>destroy</b> <i>limit</i> [<i>family</i>] <i>table</i> <b>handle</b> <i>handle</i>
<b>list</b> { <b>counters</b> | <b>limits</b> | <b>quotas</b> } [<i>family</i>] [<i>table</i>]
<b>reset</b> { <b>counters</b> | <b>quotas</b> } [<i>family</i>] [<i>table</i>]</pre> <p>Stateful objects are attached to tables and are identified by a unique name. They group stateful information from rules, to reference them in rules the keywords &quot;type name&quot; are used e.g. &quot;counter name&quot;.</p>
<table> <tr> <td style="vertical-align: top;"><b>add</b></td> <td style="vertical-align: top;">Add a new stateful object in the specified table.</td> </tr> <tr> <td style="vertical-align: top;"><b>delete</b></td> <td style="vertical-align: top;">Delete the specified object.</td> </tr> <tr> <td style="vertical-align: top;"><b>destroy</b></td> <td style="vertical-align: top;">Delete the specified object, it does not fail if it does not exist.</td> </tr> <tr> <td style="vertical-align: top;"><b>list</b></td> <td style="vertical-align: top;">Display stateful information the object holds.</td> </tr> <tr> <td style="vertical-align: top;"><b>reset</b></td> <td style="vertical-align: top;">List-and-reset stateful object.</td> </tr>
</table>
 <h3>CT HELPER</h3> <pre><b>add</b> <b>ct helper</b> [<i>family</i>] <i>table</i> <i>name</i> <b>{ type</b> <i>type</i> <b>protocol</b> <i>protocol</i> <b>;</b> [<b>l3proto</b> <i>family</i> <b>;</b>] <b>}</b>
<b>delete</b> <b>ct helper</b> [<i>family</i>] <i>table</i> <i>name</i>
<b>list</b> <b>ct helpers</b></pre> <p>Ct helper is used to define connection tracking helpers that can then be used in combination with the <b>ct helper set</b> statement. <i>type</i> and <i>protocol</i> are mandatory, l3proto is derived from the table family by default, i.e. in the inet table the kernel will try to load both the ipv4 and ipv6 helper backends, if they are supported by the kernel.</p>
<p><b>Table 12. conntrack helper specifications</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">type</td> <td style="vertical-align: top;">name of helper type</td> <td style="vertical-align: top;">quoted string (e.g. &quot;ftp&quot;)</td> </tr> <tr> <td style="vertical-align: top;">protocol</td> <td style="vertical-align: top;">layer 4 protocol of the helper</td> <td style="vertical-align: top;">string (e.g. ip)</td> </tr> <tr> <td style="vertical-align: top;">l3proto</td> <td style="vertical-align: top;">layer 3 protocol of the helper</td> <td style="vertical-align: top;">address family (e.g. ip)</td> </tr> <tr> <td style="vertical-align: top;">comment</td> <td style="vertical-align: top;">per ct helper comment field</td> <td style="vertical-align: top;">string</td> </tr>
</table>

<p><b>defining and assigning ftp helper</b>.</p>
 <pre>Unlike iptables, helper assignment needs to be performed after the conntrack
lookup has completed, for example with the default 0 hook priority.
table inet myhelpers {
  ct helper ftp-standard {
     type &quot;ftp&quot; protocol tcp
  }
  chain prerouting {
      type filter hook prerouting priority filter;
      tcp dport 21 ct helper set &quot;ftp-standard&quot;
  }
}</pre>  <h3>CT TIMEOUT</h3> <pre><b>add</b> <b>ct timeout</b>  [<i>family</i>] <i>table</i> <i>name</i> <b>{ protocol</b> <i>protocol</i> <b>; policy = {</b> <i>state</i><b>:</b> <i>value</i> [<b>,</b> ...] <b>} ;</b> [<b>l3proto</b> <i>family</i> <b>;</b>] <b>}</b>
<b>delete</b> <b>ct timeout</b> [<i>family</i>] <i>table</i> <i>name</i>
<b>list</b> <b>ct timeouts</b></pre> <p>Ct timeout is used to update connection tracking timeout values.Timeout policies are assigned with the <b>ct timeout set</b> statement. <i>protocol</i> and <i>policy</i> are mandatory, l3proto is derived from the table family by default.</p>
<p><b>Table 13. conntrack timeout specifications</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">protocol</td> <td style="vertical-align: top;">layer 4 protocol of the timeout object</td> <td style="vertical-align: top;">string (e.g. ip)</td> </tr> <tr> <td style="vertical-align: top;">state</td> <td style="vertical-align: top;">connection state name</td> <td style="vertical-align: top;">string (e.g. &quot;established&quot;)</td> </tr> <tr> <td style="vertical-align: top;">value</td> <td style="vertical-align: top;">timeout value for connection state</td> <td style="vertical-align: top;">unsigned integer</td> </tr> <tr> <td style="vertical-align: top;">l3proto</td> <td style="vertical-align: top;">layer 3 protocol of the timeout object</td> <td style="vertical-align: top;">address family (e.g. ip)</td> </tr> <tr> <td style="vertical-align: top;">comment</td> <td style="vertical-align: top;">per ct timeout comment field</td> <td style="vertical-align: top;">string</td> </tr>
</table>

<p>tcp connection state names that can have a specific timeout value are:</p>
<p><i>close</i>, <i>close_wait</i>, <i>established</i>, <i>fin_wait</i>, <i>last_ack</i>, <i>retrans</i>, <i>syn_recv</i>, <i>syn_sent</i>, <i>time_wait</i> and <i>unack</i>.</p>
<p>You can use <i>sysctl -a |grep net.netfilter.nf_conntrack_tcp_timeout_</i> to view and change the system-wide defaults. <i>ct timeout</i> allows for flow-specific settings, without changing the global timeouts.</p>
<p>For example, tcp port 53 could have much lower settings than other traffic.</p>
<p>udp state names that can have a specific timeout value are <i>replied</i> and <i>unreplied</i>.</p>
<p><b>defining and assigning ct timeout policy</b>.</p>
 <pre>table ip filter {
        ct timeout customtimeout {
                protocol tcp;
                l3proto ip
                policy = { established: 2m, close: 20s }
        }
        chain output {
                type filter hook output priority filter; policy accept;
                ct timeout set &quot;customtimeout&quot;
        }
}</pre> <p><b>testing the updated timeout policy</b>.</p>
 <pre>% conntrack -E
It should display:
[UPDATE] tcp      6 120 ESTABLISHED src=172.16.19.128 dst=172.16.19.1
sport=22 dport=41360 [UNREPLIED] src=172.16.19.1 dst=172.16.19.128
sport=41360 dport=22</pre>  <h3>CT EXPECTATION</h3> <pre><b>add</b> <b>ct expectation</b>  [<i>family</i>] <i>table</i> <i>name</i> <b>{ protocol</b> <i>protocol</i> <b>; dport</b> <i>dport</i> <b>; timeout</b> <i>timeout</i> <b>; size</b> <i>size</i> <b>;</b> [<b>l3proto</b> <i>family</i> <b>;</b>] <b>}</b>
<b>delete</b> <b>ct expectation</b>  [<i>family</i>] <i>table</i> <i>name</i>
<b>list</b> <b>ct expectations</b></pre> <p>Ct expectation is used to create connection expectations. Expectations are assigned with the <b>ct expectation set</b> statement. <i>protocol</i>, <i>dport</i>, <i>timeout</i> and <i>size</i> are mandatory, l3proto is derived from the table family by default.</p>
<p><b>Table 14. conntrack expectation specifications</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">protocol</td> <td style="vertical-align: top;">layer 4 protocol of the expectation object</td> <td style="vertical-align: top;">string (e.g. ip)</td> </tr> <tr> <td style="vertical-align: top;">dport</td> <td style="vertical-align: top;">destination port of expected connection</td> <td style="vertical-align: top;">unsigned integer</td> </tr> <tr> <td style="vertical-align: top;">timeout</td> <td style="vertical-align: top;">timeout value for expectation</td> <td style="vertical-align: top;">unsigned integer</td> </tr> <tr> <td style="vertical-align: top;">size</td> <td style="vertical-align: top;">size value for expectation</td> <td style="vertical-align: top;">unsigned integer</td> </tr> <tr> <td style="vertical-align: top;">l3proto</td> <td style="vertical-align: top;">layer 3 protocol of the expectation object</td> <td style="vertical-align: top;">address family (e.g. ip)</td> </tr> <tr> <td style="vertical-align: top;">comment</td> <td style="vertical-align: top;">per ct expectation comment field</td> <td style="vertical-align: top;">string</td> </tr>
</table>

<p><b>defining and assigning ct expectation policy</b>.</p>
 <pre>table ip filter {
        ct expectation expect {
                protocol udp
                dport 9876
                timeout 2m
                size 8
                l3proto ip
        }
        chain input {
                type filter hook input priority filter; policy accept;
                ct expectation set &quot;expect&quot;
        }
}</pre>  <h3>COUNTER</h3> <pre><b>add</b> <b>counter</b> [<i>family</i>] <i>table</i> <i>name</i> [<b>{</b> [ <b>packets</b> <i>packets</i> <b>bytes</b> <i>bytes</i> <i>;</i> ] [ <b>comment</b> <i>comment</i> <i>;</i> <b>}</b>]
<b>delete</b> <b>counter</b> [<i>family</i>] <i>table</i> <i>name</i>
<b>list</b> <b>counters</b></pre> <p><b>Table 15. Counter specifications</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">packets</td> <td style="vertical-align: top;">initial count of packets</td> <td style="vertical-align: top;">unsigned integer (64 bit)</td> </tr> <tr> <td style="vertical-align: top;">bytes</td> <td style="vertical-align: top;">initial count of bytes</td> <td style="vertical-align: top;">unsigned integer (64 bit)</td> </tr> <tr> <td style="vertical-align: top;">comment</td> <td style="vertical-align: top;">per counter comment field</td> <td style="vertical-align: top;">string</td> </tr>
</table>

<p><b>Using named counters</b>.</p>
 <pre>nft add counter filter http
nft add rule filter input tcp dport 80 counter name \&quot;http\&quot;</pre> <p><b>Using named counters with maps</b>.</p>
 <pre>nft add counter filter http
nft add counter filter https
nft add rule filter input counter name tcp dport map { 80 : \&quot;http\&quot;, 443 : \&quot;https\&quot; }</pre>  <h3>QUOTA</h3> <pre><b>add</b> <b>quota</b> [<i>family</i>] <i>table</i> <i>name</i> <b>{</b> [<b>over</b>|<b>until</b>] <i>bytes</i> <i>BYTE_UNIT</i> [ <b>used</b> <i>bytes</i> <i>BYTE_UNIT</i> ] <i>;</i> [ <b>comment</b> <i>comment</i> <i>;</i> ] <b>}</b>
BYTE_UNIT := bytes | kbytes | mbytes
<b>delete</b> <b>quota</b> [<i>family</i>] <i>table</i> <i>name</i>
<b>list</b> <b>quotas</b></pre> <p><b>Table 16. Quota specifications</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">quota</td> <td style="vertical-align: top;">quota limit, used as the quota name</td> <td style="vertical-align: top;">Two arguments, unsigned integer (64 bit) and string: bytes, kbytes, mbytes. &quot;over&quot; and &quot;until&quot; go before these arguments</td> </tr> <tr> <td style="vertical-align: top;">used</td> <td style="vertical-align: top;">initial value of used quota</td> <td style="vertical-align: top;">Two arguments, unsigned integer (64 bit) and string: bytes, kbytes, mbytes</td> </tr> <tr> <td style="vertical-align: top;">comment</td> <td style="vertical-align: top;">per quota comment field</td> <td style="vertical-align: top;">string</td> </tr>
</table>

<p><b>Using named quotas</b>.</p>
 <pre>nft add quota filter user123 { over 20 mbytes }
nft add rule filter input ip saddr 192.168.10.123 quota name \&quot;user123\&quot;</pre> <p><b>Using named quotas with maps</b>.</p>
 <pre>nft add quota filter user123 { over 20 mbytes }
nft add quota filter user124 { over 20 mbytes }
nft add rule filter input quota name ip saddr map { 192.168.10.123 : \&quot;user123\&quot;, 192.168.10.124 : \&quot;user124\&quot; }</pre>  <h2>EXPRESSIONS</h2>
<p>Expressions represent values, either constants like network addresses, port numbers, etc., or data gathered from the packet during ruleset evaluation. Expressions can be combined using binary, logical, relational and other types of expressions to form complex or relational (match) expressions. They are also used as arguments to certain types of operations, like NAT, packet marking etc.</p>
<p>Each expression has a data type, which determines the size, parsing and representation of symbolic values and type compatibility with other expressions.</p> <h3>DESCRIBE COMMAND</h3> <pre><b>describe</b> <i>expression</i> | <i>data type</i></pre> <p>The <b>describe</b> command shows information about the type of an expression and its data type. A data type may also be given, in which nft will display more information about the type.</p>
<p><b>The describe command</b>.</p>
 <pre>$ nft describe tcp flags
payload expression, datatype tcp_flag (TCP flag) (basetype bitmask, integer), 8 bits
predefined symbolic constants:
fin                           0x01
syn                           0x02
rst                           0x04
psh                           0x08
ack                           0x10
urg                           0x20
ecn                           0x40
cwr                           0x80</pre>  <h2>DATA TYPES</h2>
<p>Data types determine the size, parsing and representation of symbolic values and type compatibility of expressions. A number of global data types exist, in addition some expression types define further data types specific to the expression type. Most data types have a fixed size, some however may have a dynamic size, f.i. the string type. Some types also have predefined symbolic constants. Those can be listed using the nft <b>describe</b> command:</p>
 <pre>$ nft describe ct_state
datatype ct_state (conntrack state) (basetype bitmask, integer), 32 bits
pre-defined symbolic constants (in hexadecimal):
invalid                         0x00000001
new ...</pre> <p>Types may be derived from lower order types, f.i. the IPv4 address type is derived from the integer type, meaning an IPv4 address can also be specified as an integer value.</p>
<p>In certain contexts (set and map definitions), it is necessary to explicitly specify a data type. Each type has a name which is used for this.</p> <h3>INTEGER TYPE</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Size</b></td> <td style="vertical-align: top;"><b>Base type</b></td> </tr> <tr> <td style="vertical-align: top;">Integer</td> <td style="vertical-align: top;">integer</td> <td style="vertical-align: top;">variable</td> <td style="vertical-align: top;">-</td> </tr>
</table>

<p>The integer type is used for numeric values. It may be specified as a decimal, hexadecimal or octal number. The integer type does not have a fixed size, its size is determined by the expression for which it is used.</p> <h3>BITMASK TYPE</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Size</b></td> <td style="vertical-align: top;"><b>Base type</b></td> </tr> <tr> <td style="vertical-align: top;">Bitmask</td> <td style="vertical-align: top;">bitmask</td> <td style="vertical-align: top;">variable</td> <td style="vertical-align: top;">integer</td> </tr>
</table>

<p>The bitmask type (<b>bitmask</b>) is used for bitmasks.</p>
<p>In expressions the bits of a bitmask may be specified as <b></b><i>bit</i><b>[,</b><b></b><i>bit</i><b>]...</b> with <i>bit</i> being the value of the bit or a pre-defined symbolic constant, if any (for example <b>ct state</b>’s bit 0x1 has the symbolic constant new).</p>
<p>Equality of a value with such bitmask is given, if the value has any of the bitmask’s bits set (and optionally others).</p>
<p>The syntax <b></b><i>expression</i><b> </b><b></b><i>value</i><b> / </b><b></b><i>mask</i> is identical to <b></b><i>expression</i><b> and </b><b></b><i>mask</i><b> == </b><b></b><i>value</i>. For example tcp flags syn,ack / syn,ack,fin,rst is the same as tcp flags and (syn|ack|fin|rst) == syn|ack.</p>
<p>Note that <b></b><i>expression</i><b> </b><b></b><i>bit</i><b>[,</b><b></b><i>bit</i><b>]...</b> is not generally the same as <b></b><i>expression</i><b> {</b><b></b><i>bit</i><b>[,</b><b></b><i>bit</i><b>]...}</b> and analogously with a named set. The latter forms are lookups in a set and will match only if the set contains exactly one value that matches. They are however effectively the same (with matching bitmasks typically being faster) when all bits are semantically mutually exclusive.</p>
<p>Examples: * <b>tcp flags syn,ack</b> matches packets that have the SYN, the ACK or both SYN and ACK flags set. Other flags are ignored. <b>tcp flags { syn, ack }</b> matches packets that have either only the SYN or only the ACK flag set. All other flags must be unset. * <b>ct state established,related</b> and <b>ct state { established, related } * match exactly the same packets, because the bits of *ct state</b> are all mutually exclusive.</p>
<p>As usual, the the <b>nft describe</b> command may be used to get details on a data type, which for bitmasks shows the symbolic names and values of the bits.</p> <h3>STRING TYPE</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Size</b></td> <td style="vertical-align: top;"><b>Base type</b></td> </tr> <tr> <td style="vertical-align: top;">String</td> <td style="vertical-align: top;">string</td> <td style="vertical-align: top;">variable</td> <td style="vertical-align: top;">-</td> </tr>
</table>

<p>The string type is used for character strings. A string begins with an alphabetic character (a-zA-Z) followed by zero or more alphanumeric characters or the characters /, -, _ and .. In addition, anything enclosed in double quotes (&quot;) is recognized as a string.</p>
<p><b>String specification</b>.</p>
 <pre># Interface name
filter input iifname eth0
# Weird interface name
filter input iifname &quot;(eth0)&quot;</pre>  <h3>LINK LAYER ADDRESS TYPE</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Size</b></td> <td style="vertical-align: top;"><b>Base type</b></td> </tr> <tr> <td style="vertical-align: top;">Link layer address</td> <td style="vertical-align: top;">lladdr</td> <td style="vertical-align: top;">variable</td> <td style="vertical-align: top;">integer</td> </tr>
</table>

<p>The link layer address type is used for link layer addresses. Link layer addresses are specified as a variable amount of groups of two hexadecimal digits separated using colons (:).</p>
<p><b>Link layer address specification</b>.</p>
 <pre># Ethernet destination MAC address
filter input ether daddr 20:c9:d0:43:12:d9</pre>  <h3>IPV4 ADDRESS TYPE</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Size</b></td> <td style="vertical-align: top;"><b>Base type</b></td> </tr> <tr> <td style="vertical-align: top;">IPV4 address</td> <td style="vertical-align: top;">ipv4_addr</td> <td style="vertical-align: top;">32 bit</td> <td style="vertical-align: top;">integer</td> </tr>
</table>

<p>The IPv4 address type is used for IPv4 addresses. Addresses are specified in either dotted decimal, dotted hexadecimal, dotted octal, decimal, hexadecimal, octal notation or as a host name. A host name will be resolved using the standard system resolver.</p>
<p><b>IPv4 address specification</b>.</p>
 <pre># dotted decimal notation
filter output ip daddr 127.0.0.1
# host name
filter output ip daddr localhost</pre>  <h3>IPV6 ADDRESS TYPE</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Size</b></td> <td style="vertical-align: top;"><b>Base type</b></td> </tr> <tr> <td style="vertical-align: top;">IPv6 address</td> <td style="vertical-align: top;">ipv6_addr</td> <td style="vertical-align: top;">128 bit</td> <td style="vertical-align: top;">integer</td> </tr>
</table>

<p>The IPv6 address type is used for IPv6 addresses. Addresses are specified as a host name or as hexadecimal halfwords separated by colons. Addresses might be enclosed in square brackets (&quot;[]&quot;) to differentiate them from port numbers.</p>
<p><b>IPv6 address specification</b>.</p>
 <pre># abbreviated loopback address
filter output ip6 daddr ::1</pre> <p><b>IPv6 address specification with bracket notation</b>.</p>
 <pre># without [] the port number (22) would be parsed as part of the
# ipv6 address
ip6 nat prerouting tcp dport 2222 dnat to [1ce::d0]:22</pre>  <h3>BOOLEAN TYPE</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Size</b></td> <td style="vertical-align: top;"><b>Base type</b></td> </tr> <tr> <td style="vertical-align: top;">Boolean</td> <td style="vertical-align: top;">boolean</td> <td style="vertical-align: top;">1 bit</td> <td style="vertical-align: top;">integer</td> </tr>
</table>

<p>The boolean type is a syntactical helper type in userspace. Its use is in the right-hand side of a (typically implicit) relational expression to change the expression on the left-hand side into a boolean check (usually for existence).</p>
<p><b>Table 17. The following keywords will automatically resolve into a boolean type with given value</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Value</b></td> </tr> <tr> <td style="vertical-align: top;">exists</td> <td style="vertical-align: top;">1</td> </tr> <tr> <td style="vertical-align: top;">missing</td> <td style="vertical-align: top;">0</td> </tr>
</table>

<p><b>Table 18. expressions support a boolean comparison</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Expression</b></td> <td style="vertical-align: top;"><b>Behaviour</b></td> </tr> <tr> <td style="vertical-align: top;">fib</td> <td style="vertical-align: top;">Check route existence.</td> </tr> <tr> <td style="vertical-align: top;">exthdr</td> <td style="vertical-align: top;">Check IPv6 extension header existence.</td> </tr> <tr> <td style="vertical-align: top;">tcp option</td> <td style="vertical-align: top;">Check TCP option header existence.</td> </tr>
</table>

<p><b>Boolean specification</b>.</p>
 <pre># match if route exists
filter input fib daddr . iif check exists
# match only non-fragmented packets in IPv6 traffic
filter input exthdr frag missing
# match if TCP timestamp option is present
filter input tcp option timestamp exists</pre>  <h3>ICMP TYPE TYPE</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Size</b></td> <td style="vertical-align: top;"><b>Base type</b></td> </tr> <tr> <td style="vertical-align: top;">ICMP Type</td> <td style="vertical-align: top;">icmp_type</td> <td style="vertical-align: top;">8 bit</td> <td style="vertical-align: top;">integer</td> </tr>
</table>

<p>The ICMP Type type is used to conveniently specify the ICMP header’s type field.</p>
<p><b>Table 19. Keywords may be used when specifying the ICMP type</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Value</b></td> </tr> <tr> <td style="vertical-align: top;">echo-reply</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">destination-unreachable</td> <td style="vertical-align: top;">3</td> </tr> <tr> <td style="vertical-align: top;">source-quench</td> <td style="vertical-align: top;">4</td> </tr> <tr> <td style="vertical-align: top;">redirect</td> <td style="vertical-align: top;">5</td> </tr> <tr> <td style="vertical-align: top;">echo-request</td> <td style="vertical-align: top;">8</td> </tr> <tr> <td style="vertical-align: top;">router-advertisement</td> <td style="vertical-align: top;">9</td> </tr> <tr> <td style="vertical-align: top;">router-solicitation</td> <td style="vertical-align: top;">10</td> </tr> <tr> <td style="vertical-align: top;">time-exceeded</td> <td style="vertical-align: top;">11</td> </tr> <tr> <td style="vertical-align: top;">parameter-problem</td> <td style="vertical-align: top;">12</td> </tr> <tr> <td style="vertical-align: top;">timestamp-request</td> <td style="vertical-align: top;">13</td> </tr> <tr> <td style="vertical-align: top;">timestamp-reply</td> <td style="vertical-align: top;">14</td> </tr> <tr> <td style="vertical-align: top;">info-request</td> <td style="vertical-align: top;">15</td> </tr> <tr> <td style="vertical-align: top;">info-reply</td> <td style="vertical-align: top;">16</td> </tr> <tr> <td style="vertical-align: top;">address-mask-request</td> <td style="vertical-align: top;">17</td> </tr> <tr> <td style="vertical-align: top;">address-mask-reply</td> <td style="vertical-align: top;">18</td> </tr>
</table>

<p><b>ICMP Type specification</b>.</p>
 <pre># match ping packets
filter output icmp type { echo-request, echo-reply }</pre>  <h3>ICMP CODE TYPE</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Size</b></td> <td style="vertical-align: top;"><b>Base type</b></td> </tr> <tr> <td style="vertical-align: top;">ICMP Code</td> <td style="vertical-align: top;">icmp_code</td> <td style="vertical-align: top;">8 bit</td> <td style="vertical-align: top;">integer</td> </tr>
</table>

<p>The ICMP Code type is used to conveniently specify the ICMP header’s code field.</p> <h3>ICMPV6 TYPE TYPE</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Size</b></td> <td style="vertical-align: top;"><b>Base type</b></td> </tr> <tr> <td style="vertical-align: top;">ICMPv6 Type</td> <td style="vertical-align: top;">icmpv6_type</td> <td style="vertical-align: top;">8 bit</td> <td style="vertical-align: top;">integer</td> </tr>
</table>

<p>The ICMPv6 Type type is used to conveniently specify the ICMPv6 header’s type field.</p>
<p><b>Table 20. keywords may be used when specifying the ICMPv6 type:</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Value</b></td> </tr> <tr> <td style="vertical-align: top;">destination-unreachable</td> <td style="vertical-align: top;">1</td> </tr> <tr> <td style="vertical-align: top;">packet-too-big</td> <td style="vertical-align: top;">2</td> </tr> <tr> <td style="vertical-align: top;">time-exceeded</td> <td style="vertical-align: top;">3</td> </tr> <tr> <td style="vertical-align: top;">parameter-problem</td> <td style="vertical-align: top;">4</td> </tr> <tr> <td style="vertical-align: top;">echo-request</td> <td style="vertical-align: top;">128</td> </tr> <tr> <td style="vertical-align: top;">echo-reply</td> <td style="vertical-align: top;">129</td> </tr> <tr> <td style="vertical-align: top;">mld-listener-query</td> <td style="vertical-align: top;">130</td> </tr> <tr> <td style="vertical-align: top;">mld-listener-report</td> <td style="vertical-align: top;">131</td> </tr> <tr> <td style="vertical-align: top;">mld-listener-done</td> <td style="vertical-align: top;">132</td> </tr> <tr> <td style="vertical-align: top;">mld-listener-reduction</td> <td style="vertical-align: top;">132</td> </tr> <tr> <td style="vertical-align: top;">nd-router-solicit</td> <td style="vertical-align: top;">133</td> </tr> <tr> <td style="vertical-align: top;">nd-router-advert</td> <td style="vertical-align: top;">134</td> </tr> <tr> <td style="vertical-align: top;">nd-neighbor-solicit</td> <td style="vertical-align: top;">135</td> </tr> <tr> <td style="vertical-align: top;">nd-neighbor-advert</td> <td style="vertical-align: top;">136</td> </tr> <tr> <td style="vertical-align: top;">nd-redirect</td> <td style="vertical-align: top;">137</td> </tr> <tr> <td style="vertical-align: top;">router-renumbering</td> <td style="vertical-align: top;">138</td> </tr> <tr> <td style="vertical-align: top;">ind-neighbor-solicit</td> <td style="vertical-align: top;">141</td> </tr> <tr> <td style="vertical-align: top;">ind-neighbor-advert</td> <td style="vertical-align: top;">142</td> </tr> <tr> <td style="vertical-align: top;">mld2-listener-report</td> <td style="vertical-align: top;">143</td> </tr>
</table>

<p><b>ICMPv6 Type specification</b>.</p>
 <pre># match ICMPv6 ping packets
filter output icmpv6 type { echo-request, echo-reply }</pre>  <h3>ICMPV6 CODE TYPE</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Size</b></td> <td style="vertical-align: top;"><b>Base type</b></td> </tr> <tr> <td style="vertical-align: top;">ICMPv6 Code</td> <td style="vertical-align: top;">icmpv6_code</td> <td style="vertical-align: top;">8 bit</td> <td style="vertical-align: top;">integer</td> </tr>
</table>

<p>The ICMPv6 Code type is used to conveniently specify the ICMPv6 header’s code field.</p> <h3>CONNTRACK TYPES</h3>
<p><b>Table 21. overview of types used in ct expression and statement</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Size</b></td> <td style="vertical-align: top;"><b>Base type</b></td> </tr> <tr> <td style="vertical-align: top;">conntrack state</td> <td style="vertical-align: top;">ct_state</td> <td style="vertical-align: top;">4 byte</td> <td style="vertical-align: top;">bitmask</td> </tr> <tr> <td style="vertical-align: top;">conntrack direction</td> <td style="vertical-align: top;">ct_dir</td> <td style="vertical-align: top;">8 bit</td> <td style="vertical-align: top;">integer</td> </tr> <tr> <td style="vertical-align: top;">conntrack status</td> <td style="vertical-align: top;">ct_status</td> <td style="vertical-align: top;">4 byte</td> <td style="vertical-align: top;">bitmask</td> </tr> <tr> <td style="vertical-align: top;">conntrack event bits</td> <td style="vertical-align: top;">ct_event</td> <td style="vertical-align: top;">4 byte</td> <td style="vertical-align: top;">bitmask</td> </tr> <tr> <td style="vertical-align: top;">conntrack label</td> <td style="vertical-align: top;">ct_label</td> <td style="vertical-align: top;">128 bit</td> <td style="vertical-align: top;">bitmask</td> </tr>
</table>

<p>For each of the types above, keywords are available for convenience:</p>
<p><b>Table 22. conntrack state (ct_state)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Value</b></td> </tr> <tr> <td style="vertical-align: top;">invalid</td> <td style="vertical-align: top;">1</td> </tr> <tr> <td style="vertical-align: top;">established</td> <td style="vertical-align: top;">2</td> </tr> <tr> <td style="vertical-align: top;">related</td> <td style="vertical-align: top;">4</td> </tr> <tr> <td style="vertical-align: top;">new</td> <td style="vertical-align: top;">8</td> </tr> <tr> <td style="vertical-align: top;">untracked</td> <td style="vertical-align: top;">64</td> </tr>
</table>

<p><b>Table 23. conntrack direction (ct_dir)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Value</b></td> </tr> <tr> <td style="vertical-align: top;">original</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">reply</td> <td style="vertical-align: top;">1</td> </tr>
</table>

<p><b>Table 24. conntrack status (ct_status)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Value</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">expected</td> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Expected connection; conntrack helper set it up</td> </tr> <tr> <td style="vertical-align: top;">seen-reply</td> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Conntrack has seen packets in both directions</td> </tr> <tr> <td style="vertical-align: top;">assured</td> <td style="vertical-align: top;">4</td> <td style="vertical-align: top;">Conntrack entry will not be removed if hash table is full</td> </tr> <tr> <td style="vertical-align: top;">confirmed</td> <td style="vertical-align: top;">8</td> <td style="vertical-align: top;">Initial packet processed</td> </tr> <tr> <td style="vertical-align: top;">snat</td> <td style="vertical-align: top;">16</td> <td style="vertical-align: top;">Original source address differs from reply destination</td> </tr> <tr> <td style="vertical-align: top;">dnat</td> <td style="vertical-align: top;">32</td> <td style="vertical-align: top;">Original destination differs from reply source</td> </tr> <tr> <td style="vertical-align: top;">seq-adjust</td> <td style="vertical-align: top;">64</td> <td style="vertical-align: top;">tcp sequence number rewrite due to conntrack helper or synproxy</td> </tr> <tr> <td style="vertical-align: top;">snat-done</td> <td style="vertical-align: top;">128</td> <td style="vertical-align: top;">tried to find matching snat/masquerade rule</td> </tr> <tr> <td style="vertical-align: top;">dnat-done</td> <td style="vertical-align: top;">256</td> <td style="vertical-align: top;">tried to find matching dnat/redirect rule</td> </tr> <tr> <td style="vertical-align: top;">dying</td> <td style="vertical-align: top;">512</td> <td style="vertical-align: top;">Connection about to be deleted</td> </tr> <tr> <td style="vertical-align: top;">fixed-timeout</td> <td style="vertical-align: top;">1024</td> <td style="vertical-align: top;">entry expires even if traffic is active</td> </tr> <tr> <td style="vertical-align: top;">helper</td> <td style="vertical-align: top;">8192</td> <td style="vertical-align: top;">connection is monitored by conntrack helper</td> </tr> <tr> <td style="vertical-align: top;">offload</td> <td style="vertical-align: top;">16384</td> <td style="vertical-align: top;">connection is offloaded to a flow table</td> </tr> <tr> <td style="vertical-align: top;">hw-offload</td> <td style="vertical-align: top;">32768</td> <td style="vertical-align: top;">connection is offloaded to hardware</td> </tr>
</table>

<p><b>Table 25. conntrack event bits (ct_event)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Value</b></td> </tr> <tr> <td style="vertical-align: top;">new</td> <td style="vertical-align: top;">1</td> </tr> <tr> <td style="vertical-align: top;">related</td> <td style="vertical-align: top;">2</td> </tr> <tr> <td style="vertical-align: top;">destroy</td> <td style="vertical-align: top;">4</td> </tr> <tr> <td style="vertical-align: top;">reply</td> <td style="vertical-align: top;">8</td> </tr> <tr> <td style="vertical-align: top;">assured</td> <td style="vertical-align: top;">16</td> </tr> <tr> <td style="vertical-align: top;">protoinfo</td> <td style="vertical-align: top;">32</td> </tr> <tr> <td style="vertical-align: top;">helper</td> <td style="vertical-align: top;">64</td> </tr> <tr> <td style="vertical-align: top;">mark</td> <td style="vertical-align: top;">128</td> </tr> <tr> <td style="vertical-align: top;">seqadj</td> <td style="vertical-align: top;">256</td> </tr> <tr> <td style="vertical-align: top;">secmark</td> <td style="vertical-align: top;">512</td> </tr> <tr> <td style="vertical-align: top;">label</td> <td style="vertical-align: top;">1024</td> </tr>
</table>

<p>Possible keywords for conntrack label type (ct_label) are read at runtime from /etc/connlabel.conf.</p> <h3>DCCP PKTTYPE TYPE</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Size</b></td> <td style="vertical-align: top;"><b>Base type</b></td> </tr> <tr> <td style="vertical-align: top;">DCCP packet type</td> <td style="vertical-align: top;">dccp_pkttype</td> <td style="vertical-align: top;">4 bit</td> <td style="vertical-align: top;">integer</td> </tr>
</table>

<p>The DCCP packet type abstracts the different legal values of the respective four bit field in the DCCP header, as stated by RFC4340. Note that possible values 10-15 are considered reserved and therefore not allowed to be used. In iptables' <b>dccp</b> match, these values are aliased <i>INVALID</i>. With nftables, one may simply match on the numeric value range, i.e. <b>10-15</b>.</p>
<p><b>Table 26. keywords may be used when specifying the DCCP packet type</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Value</b></td> </tr> <tr> <td style="vertical-align: top;">request</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">response</td> <td style="vertical-align: top;">1</td> </tr> <tr> <td style="vertical-align: top;">data</td> <td style="vertical-align: top;">2</td> </tr> <tr> <td style="vertical-align: top;">ack</td> <td style="vertical-align: top;">3</td> </tr> <tr> <td style="vertical-align: top;">dataack</td> <td style="vertical-align: top;">4</td> </tr> <tr> <td style="vertical-align: top;">closereq</td> <td style="vertical-align: top;">5</td> </tr> <tr> <td style="vertical-align: top;">close</td> <td style="vertical-align: top;">6</td> </tr> <tr> <td style="vertical-align: top;">reset</td> <td style="vertical-align: top;">7</td> </tr> <tr> <td style="vertical-align: top;">sync</td> <td style="vertical-align: top;">8</td> </tr> <tr> <td style="vertical-align: top;">syncack</td> <td style="vertical-align: top;">9</td> </tr>
</table>
 <h2>PRIMARY EXPRESSIONS</h2>
<p>The lowest order expression is a primary expression, representing either a constant or a single datum from a packet’s payload, meta data or a stateful module. <br/>
</p> <h3>META EXPRESSIONS</h3> <pre><b>meta</b> {<b>length</b> | <b>nfproto</b> | <b>l4proto</b> | <b>protocol</b> | <b>priority</b>}
[<b>meta</b>] {<b>mark</b> | <b>iif</b> | <b>iifname</b> | <b>iiftype</b> | <b>oif</b> | <b>oifname</b> | <b>oiftype</b> | <b>skuid</b> | <b>skgid</b> | <b>nftrace</b> | <b>rtclassid</b> | <b>ibrname</b> | <b>obrname</b> | <b>pkttype</b> | <b>cpu</b> | <b>iifgroup</b> | <b>oifgroup</b> | <b>cgroup</b> | <b>random</b> | <b>ipsec</b> | <b>iifkind</b> | <b>oifkind</b> | <b>time</b> | <b>hour</b> | <b>day</b> }</pre> <p>A meta expression refers to meta data associated with a packet.</p>
<p>There are two types of meta expressions: unqualified and qualified meta expressions. Qualified meta expressions require the meta keyword before the meta key, unqualified meta expressions can be specified by using the meta key directly or as qualified meta expressions. Meta l4proto is useful to match a particular transport protocol that is part of either an IPv4 or IPv6 packet. It will also skip any IPv6 extension headers present in an IPv6 packet.</p>
<p>meta iif, oif, iifname and oifname are used to match the interface a packet arrived on or is about to be sent out on.</p>
<p>iif and oif are used to match on the interface index, whereas iifname and oifname are used to match on the interface name. This is not the same — assuming the rule</p>
 <pre>filter input meta iif &quot;foo&quot;</pre> <p>Then this rule can only be added if the interface &quot;foo&quot; exists. Also, the rule will continue to match even if the interface &quot;foo&quot; is renamed to &quot;bar&quot;.</p>
<p>This is because internally the interface index is used. In case of dynamically created interfaces, such as tun/tap or dialup interfaces (ppp for example), it might be better to use iifname or oifname instead.</p>
<p>In these cases, the name is used so the interface doesn’t have to exist to add such a rule, it will stop matching if the interface gets renamed and it will match again in case interface gets deleted and later a new interface with the same name is created.</p>
<p>Like with iptables, wildcard matching on interface name prefixes is available for <b>iifname</b> and <b>oifname</b> matches by appending an asterisk (*) character. Note however that unlike iptables, nftables does not accept interface names consisting of the wildcard character only - users are supposed to just skip those always matching expressions. In order to match on literal asterisk character, one may escape it using backslash (\).</p>
<p><b>Table 27. Meta expression types</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">length</td> <td style="vertical-align: top;">Length of the packet in bytes</td> <td style="vertical-align: top;">integer (32-bit)</td> </tr> <tr> <td style="vertical-align: top;">nfproto</td> <td style="vertical-align: top;">real hook protocol family, useful only in inet table</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">l4proto</td> <td style="vertical-align: top;">layer 4 protocol, skips ipv6 extension headers</td> <td style="vertical-align: top;">integer (8 bit)</td> </tr> <tr> <td style="vertical-align: top;">protocol</td> <td style="vertical-align: top;">EtherType protocol value</td> <td style="vertical-align: top;">ether_type</td> </tr> <tr> <td style="vertical-align: top;">priority</td> <td style="vertical-align: top;">TC packet priority</td> <td style="vertical-align: top;">tc_handle</td> </tr> <tr> <td style="vertical-align: top;">mark</td> <td style="vertical-align: top;">Packet mark</td> <td style="vertical-align: top;">mark</td> </tr> <tr> <td style="vertical-align: top;">iif</td> <td style="vertical-align: top;">Input interface index</td> <td style="vertical-align: top;">iface_index</td> </tr> <tr> <td style="vertical-align: top;">iifname</td> <td style="vertical-align: top;">Input interface name</td> <td style="vertical-align: top;">ifname</td> </tr> <tr> <td style="vertical-align: top;">iiftype</td> <td style="vertical-align: top;">Input interface type</td> <td style="vertical-align: top;">iface_type</td> </tr> <tr> <td style="vertical-align: top;">oif</td> <td style="vertical-align: top;">Output interface index</td> <td style="vertical-align: top;">iface_index</td> </tr> <tr> <td style="vertical-align: top;">oifname</td> <td style="vertical-align: top;">Output interface name</td> <td style="vertical-align: top;">ifname</td> </tr> <tr> <td style="vertical-align: top;">oiftype</td> <td style="vertical-align: top;">Output interface hardware type</td> <td style="vertical-align: top;">iface_type</td> </tr> <tr> <td style="vertical-align: top;">sdif</td> <td style="vertical-align: top;">Slave device input interface index</td> <td style="vertical-align: top;">iface_index</td> </tr> <tr> <td style="vertical-align: top;">sdifname</td> <td style="vertical-align: top;">Slave device interface name</td> <td style="vertical-align: top;">ifname</td> </tr> <tr> <td style="vertical-align: top;">skuid</td> <td style="vertical-align: top;">UID associated with originating socket</td> <td style="vertical-align: top;">uid</td> </tr> <tr> <td style="vertical-align: top;">skgid</td> <td style="vertical-align: top;">GID associated with originating socket</td> <td style="vertical-align: top;">gid</td> </tr> <tr> <td style="vertical-align: top;">rtclassid</td> <td style="vertical-align: top;">Routing realm</td> <td style="vertical-align: top;">realm</td> </tr> <tr> <td style="vertical-align: top;">ibrname</td> <td style="vertical-align: top;">Input bridge interface name</td> <td style="vertical-align: top;">ifname</td> </tr> <tr> <td style="vertical-align: top;">obrname</td> <td style="vertical-align: top;">Output bridge interface name</td> <td style="vertical-align: top;">ifname</td> </tr> <tr> <td style="vertical-align: top;">pkttype</td> <td style="vertical-align: top;">packet type</td> <td style="vertical-align: top;">pkt_type</td> </tr> <tr> <td style="vertical-align: top;">cpu</td> <td style="vertical-align: top;">cpu number processing the packet</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">iifgroup</td> <td style="vertical-align: top;">incoming device group</td> <td style="vertical-align: top;">devgroup</td> </tr> <tr> <td style="vertical-align: top;">oifgroup</td> <td style="vertical-align: top;">outgoing device group</td> <td style="vertical-align: top;">devgroup</td> </tr> <tr> <td style="vertical-align: top;">cgroup</td> <td style="vertical-align: top;">control group net_cls.classid (for matching on cgroupv2, see <b>socket cgroupv2</b>)</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">random</td> <td style="vertical-align: top;">pseudo-random number</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">ipsec</td> <td style="vertical-align: top;">true if packet was ipsec encrypted</td> <td style="vertical-align: top;">boolean (1 bit)</td> </tr> <tr> <td style="vertical-align: top;">iifkind</td> <td style="vertical-align: top;">Input interface kind</td> <td style="vertical-align: top;"></td> </tr> <tr> <td style="vertical-align: top;">oifkind</td> <td style="vertical-align: top;">Output interface kind</td> <td style="vertical-align: top;"></td> </tr> <tr> <td style="vertical-align: top;">time</td> <td style="vertical-align: top;">Absolute time of packet reception</td> <td style="vertical-align: top;">Integer (32 bit) or string</td> </tr> <tr> <td style="vertical-align: top;">day</td> <td style="vertical-align: top;">Day of week</td> <td style="vertical-align: top;">Integer (8 bit) or string</td> </tr> <tr> <td style="vertical-align: top;">hour</td> <td style="vertical-align: top;">Hour of day</td> <td style="vertical-align: top;">String value in the form HH:MM or HH:MM:SS. Values are expected to be less than 24:00, although for technical reasons, 23:59:60 is accepted, too.</td> </tr>
</table>

<p><b>Table 28. Meta expression specific types</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Type</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">iface_index</td> <td style="vertical-align: top;">Interface index (32 bit number). Can be specified numerically or as name of an existing interface.</td> </tr> <tr> <td style="vertical-align: top;">ifname</td> <td style="vertical-align: top;">Interface name (16 byte string). Does not have to exist.</td> </tr> <tr> <td style="vertical-align: top;">iface_type</td> <td style="vertical-align: top;">Interface type (16 bit number).</td> </tr> <tr> <td style="vertical-align: top;">uid</td> <td style="vertical-align: top;">User ID (32 bit number). Can be specified numerically or as user name.</td> </tr> <tr> <td style="vertical-align: top;">gid</td> <td style="vertical-align: top;">Group ID (32 bit number). Can be specified numerically or as group name.</td> </tr> <tr> <td style="vertical-align: top;">realm</td> <td style="vertical-align: top;">Routing Realm (32 bit number). Can be specified numerically or as symbolic name defined in /etc/iproute2/rt_realms.</td> </tr> <tr> <td style="vertical-align: top;">devgroup_type</td> <td style="vertical-align: top;">Device group (32 bit number). Can be specified numerically or as symbolic name defined in /etc/iproute2/group.</td> </tr> <tr> <td style="vertical-align: top;">pkt_type</td> <td style="vertical-align: top;">Packet type: <b>host</b> (addressed to local host), <b>broadcast</b> (to all), <b>multicast</b> (to group), <b>other</b> (addressed to another host).</td> </tr> <tr> <td style="vertical-align: top;">ifkind</td> <td style="vertical-align: top;">Interface kind (16 byte string). See TYPES in <a href="/docs/linux/man/8-ip-link/">ip-link</a>(8) for a list.</td> </tr> <tr> <td style="vertical-align: top;">time</td> <td style="vertical-align: top;">Either an integer or a date in ISO format. For example: &quot;2019-06-06 17:00&quot;. Hour and seconds are optional and can be omitted if desired. If omitted, midnight will be assumed. The following three would be equivalent: &quot;2019-06-06&quot;, &quot;2019-06-06 00:00&quot; and &quot;2019-06-06 00:00:00&quot;. Use a range expression such as &quot;2019-06-06 10:00&quot;-&quot;2019-06-10 14:00&quot; for matching a time range. When an integer is given, it is assumed to be a UNIX timestamp.</td> </tr> <tr> <td style="vertical-align: top;">day</td> <td style="vertical-align: top;">Either a day of week (&quot;Monday&quot;, &quot;Tuesday&quot;, etc.), or an integer between 0 and 6. Strings are matched case-insensitively, and a full match is not expected (e.g. &quot;Mon&quot; would match &quot;Monday&quot;). When an integer is given, 0 is Sunday and 6 is Saturday. Use a range expression such as &quot;Monday&quot;-&quot;Wednesday&quot; for matching a week day range.</td> </tr> <tr> <td style="vertical-align: top;">hour</td> <td style="vertical-align: top;">A string representing an hour in 24-hour format. Seconds can optionally be specified. For example, 17:00 and 17:00:00 would be equivalent. Use a range expression such as &quot;17:00&quot;-&quot;19:00&quot; for matching a time range.</td> </tr>
</table>

<p><b>Using meta expressions</b>.</p>
 <pre># qualified meta expression
filter output meta oif eth0
filter forward meta iifkind { &quot;tun&quot;, &quot;veth&quot; }
# unqualified meta expression
filter output oif eth0
# incoming packet was subject to ipsec processing
raw prerouting meta ipsec exists accept
# match incoming packet from 03:00 to 14:00 local time
raw prerouting meta hour &quot;03:00&quot;-&quot;14:00&quot; counter accept</pre>  <h3>SOCKET EXPRESSION</h3> <pre><b>socket</b> {<b>transparent</b> | <b>mark</b> | <b>wildcard</b>}
<b>socket</b> <b>cgroupv2</b> <b>level</b> <i>NUM</i></pre> <p>Socket expression can be used to search for an existing open TCP/UDP socket and its attributes that can be associated with a packet. It looks for an established or non-zero bound listening socket (possibly with a non-local address). You can also use it to match on the socket cgroupv2 at a given ancestor level, e.g. if the socket belongs to cgroupv2 <i>a/b</i>, ancestor level 1 checks for a matching on cgroup <i>a</i> and ancestor level 2 checks for a matching on cgroup <i>b</i>.</p>
<p><b>Table 29. Available socket attributes</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">transparent</td> <td style="vertical-align: top;">Value of the IP_TRANSPARENT socket option in the found socket. It can be 0 or 1.</td> <td style="vertical-align: top;">boolean (1 bit)</td> </tr> <tr> <td style="vertical-align: top;">mark</td> <td style="vertical-align: top;">Value of the socket mark (SOL_SOCKET, SO_MARK).</td> <td style="vertical-align: top;">mark</td> </tr> <tr> <td style="vertical-align: top;">wildcard</td> <td style="vertical-align: top;">Indicates whether the socket is wildcard-bound (e.g. 0.0.0.0 or ::0).</td> <td style="vertical-align: top;">boolean (1 bit)</td> </tr> <tr> <td style="vertical-align: top;">cgroupv2</td> <td style="vertical-align: top;">cgroup version 2 for this socket (path from /sys/fs/cgroup)</td> <td style="vertical-align: top;">cgroupv2</td> </tr>
</table>

<p><b>Using socket expression</b>.</p>
 <pre># Mark packets that correspond to a transparent socket. &quot;socket wildcard 0&quot;
# means that zero-bound listener sockets are NOT matched (which is usually
# exactly what you want).
table inet x {
    chain y {
        type filter hook prerouting priority mangle; policy accept;
        socket transparent 1 socket wildcard 0 mark set 0x00000001 accept
    }
}
# Trace packets that corresponds to a socket with a mark value of 15
table inet x {
    chain y {
        type filter hook prerouting priority mangle; policy accept;
        socket mark 0x0000000f nftrace set 1
    }
}
# Set packet mark to socket mark
table inet x {
    chain y {
        type filter hook prerouting priority mangle; policy accept;
        tcp dport 8080 mark set socket mark
    }
}
# Count packets for cgroupv2 &quot;user.slice&quot; at level 1
table inet x {
    chain y {
        type filter hook input priority filter; policy accept;
        socket cgroupv2 level 1 &quot;user.slice&quot; counter
    }
}</pre>  <h3>OSF EXPRESSION</h3> <pre><b>osf</b> [<b>ttl</b> {<b>loose</b> | <b>skip</b>}] {<b>name</b> | <b>version</b>}</pre> <p>The osf expression does passive operating system fingerprinting. This expression compares some data (Window Size, MSS, options and their order, DF, and others) from packets with the SYN bit set.</p>
<p><b>Table 30. Available osf attributes</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">ttl</td> <td style="vertical-align: top;">Do TTL checks on the packet to determine the operating system.</td> <td style="vertical-align: top;">string</td> </tr> <tr> <td style="vertical-align: top;">version</td> <td style="vertical-align: top;">Do OS version checks on the packet.</td> <td style="vertical-align: top;"></td> </tr> <tr> <td style="vertical-align: top;">name</td> <td style="vertical-align: top;">Name of the OS signature to match. All signatures can be found at pf.os file. Use &quot;unknown&quot; for OS signatures that the expression could not detect.</td> <td style="vertical-align: top;">string</td> </tr>
</table>

<p><b>Available ttl values</b>.</p>
 <pre>If no TTL attribute is passed, make a true IP header and fingerprint TTL true comparison. This generally works for LANs.
* loose: Check if the IP header's TTL is less than the fingerprint one. Works for globally-routable addresses.
* skip: Do not compare the TTL at all.</pre> <p><b>Using osf expression</b>.</p>
 <pre># Accept packets that match the &quot;Linux&quot; OS genre signature without comparing TTL.
table inet x {
    chain y {
        type filter hook input priority filter; policy accept;
        osf ttl skip name &quot;Linux&quot;
    }
}</pre>  <h3>FIB EXPRESSIONS</h3> <pre><b>fib</b> <i>FIB_TUPLE</i> <i>FIB_RESULT</i>
<i>FIB_TUPLE</i> := { <b>saddr</b> | <b>daddr</b>} [ <b>.</b> { <b>iif</b> | <b>oif</b> } <b>.</b> <b>mark</b> ]
<i>FIB_RESULT</i>  := { <b>oif</b> | <b>oifname</b> | <b>check</b> | <b>type</b> }</pre> <p>A fib expression queries the fib (forwarding information base) to obtain information such as the output interface index.</p>
<p>The first arguments to the <b>fib</b> expression are the input keys to be passed to the fib lookup function. One of <b>saddr</b> or <b>daddr</b> is mandatory, they are also mutually exclusive.</p>
<p><b>mark</b>, <b>iif</b> and <b>oif</b> keywords are optional modifiers to influence the search result, see the <b>FIB_TUPLE</b> keyword table below for a description. The <b>iif</b> and <b>oif</b> tuple keywords are also mutually exclusive.</p>
<p>The last argument to the <b>fib</b> expression is the desired result type.</p>
<p><b>oif</b> asks to obtain the interface index that would be used to send packets to the packets source (<b>saddr</b> key) or destination (<b>daddr</b> key). If no routing entry is found, the returned interface index is 0.</p>
<p><b>oifname</b> is like <b>oif</b>, but it fills the interface name instead. This is useful to check dynamic interfaces such as ppp devices. If no entry is found, an empty interface name is returned.</p>
<p><b>type</b> returns the address type such as unicast or multicast. A complete list of supported address types can be shown with <b>nft</b> <b>describe</b> <b>fib_addrtype</b>.</p>
<p><b>Table 31. FIB_TUPLE keywords</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>flag</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">daddr</td> <td style="vertical-align: top;">Perform a normal route lookup: search fib for route to the <b>destination address</b> of the packet.</td> </tr> <tr> <td style="vertical-align: top;">saddr</td> <td style="vertical-align: top;">Perform a reverse route lookup: search the fib for route to the <b>source address</b> of the packet.</td> </tr> <tr> <td style="vertical-align: top;">mark</td> <td style="vertical-align: top;">consider the packet mark (nfmark) when querying the fib.</td> </tr> <tr> <td style="vertical-align: top;">iif</td> <td style="vertical-align: top;">if fib lookups provides a route then check its output interface is identical to the packets <b>input</b> interface.</td> </tr> <tr> <td style="vertical-align: top;">oif</td> <td style="vertical-align: top;">if fib lookups provides a route then check its output interface is identical to the packets <b>output</b> interface. This flag can only be used with the <b>type</b> result.</td> </tr>
</table>

<p><b>Table 32. FIB_RESULT keywords</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Result Type</b></td> </tr> <tr> <td style="vertical-align: top;">oif</td> <td style="vertical-align: top;">Output interface index</td> <td style="vertical-align: top;">iface_index</td> </tr> <tr> <td style="vertical-align: top;">check</td> <td style="vertical-align: top;">Output interface check</td> <td style="vertical-align: top;">boolean</td> </tr> <tr> <td style="vertical-align: top;">oifname</td> <td style="vertical-align: top;">Output interface name</td> <td style="vertical-align: top;">ifname</td> </tr> <tr> <td style="vertical-align: top;">type</td> <td style="vertical-align: top;">Address type</td> <td style="vertical-align: top;">fib_addrtype (see <b>nft</b> <b>describe</b> <b>fib_addrtype</b> for a list)</td> </tr>
</table>

<p>The <b>oif</b> and <b>oifname</b> result is only valid in the <b>prerouting</b>, <b>input</b> and <b>forward</b> hooks. The <b>type</b> can be queried from any one of <b>prerouting</b>, <b>input</b>, <b>forward</b> <b>output</b> and <b>postrouting</b>.</p>
<p>For <b>type</b>, the presence of the <b>iif</b> keyword in the <i>FIB_TUPLE</i> modifiers restrict the available hooks to those where the packet is associated with an incoming interface, i.e. <b>prerouting</b>, <b>input</b> and <b>forward</b>. Likewise, the <b>oif</b> keyword in the <i>FIB_TUPLE</i> modifier list will limit the available hooks to <b>forward</b>, <b>output</b> and <b>postrouting</b>.</p>
<p><b>Using fib expressions</b>.</p>
 <pre># drop packets without a reverse path
filter prerouting fib saddr . iif oif missing drop
In this example, 'saddr . iif' looks up a route to the *source address* of the packet and restricts matching
results to the interface that the packet arrived on, then stores the output interface index from the obtained
fib route result.
If no route was found for the source address/input interface combination, the output interface index is zero.
Hence, this rule will drop all packets that do not have a strict reverse path (hypothetical reply packet
would be sent via the interface the tested packet arrived on).
If only 'saddr oif' is used as the input key, then this rule would only drop packets where the fib cannot
find a route. In most setups this will never drop packets because the default route is returned.
# drop packets if the destination ip address is not configured on the incoming interface
filter prerouting fib daddr . iif type != { local, broadcast, multicast } drop
This queries the fib based on the current packets' destination address and the incoming interface.
If the packet is sent to a unicast address that is configured on a different interface, then the packet
will be dropped as such an address would be classified as 'unicast' type.
Without the 'iif' modifier, any address configured on the local machine is 'local', and unicast addresses
not configured on any interface would return the type 'unicast'.
# perform lookup in a specific 'blackhole' table (0xdead, needs ip appropriate ip rule)
filter prerouting meta mark set 0xdead fib daddr . mark type vmap { blackhole : drop, prohibit : jump prohibited, unreachable : drop }</pre>  <h3>ROUTING EXPRESSIONS</h3> <pre><b>rt</b> [<b>ip</b> | <b>ip6</b>] {<b>classid</b> | <b>nexthop</b> | <b>mtu</b> | <b>ipsec</b>}</pre> <p>A routing expression refers to routing data associated with a packet.</p>
<p><b>Table 33. Routing expression types</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">classid</td> <td style="vertical-align: top;">Routing realm</td> <td style="vertical-align: top;">realm</td> </tr> <tr> <td style="vertical-align: top;">nexthop</td> <td style="vertical-align: top;">Routing nexthop</td> <td style="vertical-align: top;">ipv4_addr/ipv6_addr</td> </tr> <tr> <td style="vertical-align: top;">mtu</td> <td style="vertical-align: top;">TCP maximum segment size of route</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">ipsec</td> <td style="vertical-align: top;">route via ipsec tunnel or transport</td> <td style="vertical-align: top;">boolean</td> </tr>
</table>

<p><b>Table 34. Routing expression specific types</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Type</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">realm</td> <td style="vertical-align: top;">Routing Realm (32 bit number). Can be specified numerically or as symbolic name defined in /etc/iproute2/rt_realms.</td> </tr>
</table>

<p><b>Using routing expressions</b>.</p>
 <pre># IP family independent rt expression
filter output rt classid 10
# IP family dependent rt expressions
ip filter output rt nexthop 192.168.0.1
ip6 filter output rt nexthop fd00::1
inet filter output rt ip nexthop 192.168.0.1
inet filter output rt ip6 nexthop fd00::1
# outgoing packet will be encapsulated/encrypted by ipsec
filter output rt ipsec exists</pre>  <h3>IPSEC EXPRESSIONS</h3> <pre><b>ipsec</b> {<b>in</b> | <b>out</b>} [ <b>spnum</b> <i>NUM</i> ]  {<b>reqid</b> | <b>spi</b>}
<b>ipsec</b> {<b>in</b> | <b>out</b>} [ <b>spnum</b> <i>NUM</i> ]  {<b>ip</b> | <b>ip6</b>} {<b>saddr</b> | <b>daddr</b>}</pre> <p>An ipsec expression refers to ipsec data associated with a packet.</p>
<p>The <i>in</i> or <i>out</i> keyword needs to be used to specify if the expression should examine inbound or outbound policies. The <i>in</i> keyword can be used in the prerouting, input and forward hooks. The <i>out</i> keyword applies to forward, output and postrouting hooks. The optional keyword spnum can be used to match a specific state in a chain, it defaults to 0.</p>
<p><b>Table 35. Ipsec expression types</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">reqid</td> <td style="vertical-align: top;">Request ID</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">spi</td> <td style="vertical-align: top;">Security Parameter Index</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">saddr</td> <td style="vertical-align: top;">Source address of the tunnel</td> <td style="vertical-align: top;">ipv4_addr/ipv6_addr</td> </tr> <tr> <td style="vertical-align: top;">daddr</td> <td style="vertical-align: top;">Destination address of the tunnel</td> <td style="vertical-align: top;">ipv4_addr/ipv6_addr</td> </tr>
</table>

<p><b>Note:</b> When using xfrm_interface, this expression is not useable in output hook as the plain packet does not traverse it with IPsec info attached - use a chain in postrouting hook instead.</p> <h3>NUMGEN EXPRESSION</h3> <pre><b>numgen</b> {<b>inc</b> | <b>random</b>} <b>mod</b> <i>NUM</i> [ <b>offset</b> <i>NUM</i> ]</pre> <p>Create a number generator. The <b>inc</b> or <b>random</b> keywords control its operation mode: In <b>inc</b> mode, the last returned value is simply incremented. In <b>random</b> mode, a new random number is returned. The value after <b>mod</b> keyword specifies an upper boundary (read: modulus) which is not reached by returned numbers. The optional <b>offset</b> allows one to increment the returned value by a fixed offset.</p>
<p>A typical use-case for <b>numgen</b> is load-balancing:</p>
<p><b>Using numgen expression</b>.</p>
 <pre># round-robin between 192.168.10.100 and 192.168.20.200:
add rule nat prerouting dnat to numgen inc mod 2 map \
        { 0 : 192.168.10.100, 1 : 192.168.20.200 }
# probability-based with odd bias using intervals:
add rule nat prerouting dnat to numgen random mod 10 map \
        { 0-2 : 192.168.10.100, 3-9 : 192.168.20.200 }</pre>  <h3>HASH EXPRESSIONS</h3> <pre><b>jhash</b> {<b>ip saddr</b> | <b>ip6 daddr</b> | <b>tcp dport</b> | <b>udp sport</b> | <b>ether saddr</b>} [<b>.</b> ...] <b>mod</b> <i>NUM</i> [ <b>seed</b> <i>NUM</i> ] [ <b>offset</b> <i>NUM</i> ]
<b>symhash</b> <b>mod</b> <i>NUM</i> [ <b>offset</b> <i>NUM</i> ]</pre> <p>Use a hashing function to generate a number. The functions available are <b>jhash</b>, known as Jenkins Hash, and <b>symhash</b>, for Symmetric Hash. The <b>jhash</b> requires an expression to determine the parameters of the packet header to apply the hashing, concatenations are possible as well. The value after <b>mod</b> keyword specifies an upper boundary (read: modulus) which is not reached by returned numbers. The optional <b>seed</b> is used to specify an init value used as seed in the hashing function. The optional <b>offset</b> allows one to increment the returned value by a fixed offset.</p>
<p>A typical use-case for <b>jhash</b> and <b>symhash</b> is load-balancing:</p>
<p><b>Using hash expressions</b>.</p>
 <pre># load balance based on source ip between 2 ip addresses:
add rule nat prerouting dnat to jhash ip saddr mod 2 map \
        { 0 : 192.168.10.100, 1 : 192.168.20.200 }
# symmetric load balancing between 2 ip addresses:
add rule nat prerouting dnat to symhash mod 2 map \
        { 0 : 192.168.10.100, 1 : 192.168.20.200 }</pre>  <h2>PAYLOAD EXPRESSIONS</h2>
<p>Payload expressions refer to data from the packet’s payload.</p> <h3>ETHERNET HEADER EXPRESSION</h3> <pre><b>ether</b> {<b>daddr</b> | <b>saddr</b> | <b>type</b>}</pre> <p><b>Table 36. Ethernet header expression types</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">daddr</td> <td style="vertical-align: top;">Destination MAC address</td> <td style="vertical-align: top;">ether_addr</td> </tr> <tr> <td style="vertical-align: top;">saddr</td> <td style="vertical-align: top;">Source MAC address</td> <td style="vertical-align: top;">ether_addr</td> </tr> <tr> <td style="vertical-align: top;">type</td> <td style="vertical-align: top;">EtherType</td> <td style="vertical-align: top;">ether_type</td> </tr>
</table>
 <h3>VLAN HEADER EXPRESSION</h3> <pre><b>vlan</b> {<b>id</b> | <b>dei</b> | <b>pcp</b> | <b>type</b>}
</pre> <p>The vlan expression is used to match on the vlan header fields. This expression will not work in the <b>ip</b>, <b>ip6</b> and <b>inet</b> families, unless the vlan interface is configured with the <b>reorder_hdr off</b> setting. The default is <b>reorder_hdr on</b> which will automatically remove the vlan tag from the packet. See <a href="/docs/linux/man/8-ip-link/">ip-link</a>(8) for more information. For these families its easier to match the vlan interface name instead, using the <b>meta iif</b> or <b>meta iifname</b> expression.</p>
<p><b>Table 37. VLAN header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">id</td> <td style="vertical-align: top;">VLAN ID (VID)</td> <td style="vertical-align: top;">integer (12 bit)</td> </tr> <tr> <td style="vertical-align: top;">dei</td> <td style="vertical-align: top;">Drop Eligible Indicator</td> <td style="vertical-align: top;">integer (1 bit)</td> </tr> <tr> <td style="vertical-align: top;">pcp</td> <td style="vertical-align: top;">Priority code point</td> <td style="vertical-align: top;">integer (3 bit)</td> </tr> <tr> <td style="vertical-align: top;">type</td> <td style="vertical-align: top;">EtherType</td> <td style="vertical-align: top;">ether_type</td> </tr>
</table>
 <h3>ARP HEADER EXPRESSION</h3> <pre><b>arp</b> {<b>htype</b> | <b>ptype</b> | <b>hlen</b> | <b>plen</b> | <b>operation</b> | <b>saddr</b> { <b>ip</b> | <b>ether</b> } | <b>daddr</b> { <b>ip</b> | <b>ether</b> }
</pre> <p><b>Table 38. ARP header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">htype</td> <td style="vertical-align: top;">ARP hardware type</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">ptype</td> <td style="vertical-align: top;">EtherType</td> <td style="vertical-align: top;">ether_type</td> </tr> <tr> <td style="vertical-align: top;">hlen</td> <td style="vertical-align: top;">Hardware address len</td> <td style="vertical-align: top;">integer (8 bit)</td> </tr> <tr> <td style="vertical-align: top;">plen</td> <td style="vertical-align: top;">Protocol address len</td> <td style="vertical-align: top;">integer (8 bit)</td> </tr> <tr> <td style="vertical-align: top;">operation</td> <td style="vertical-align: top;">Operation</td> <td style="vertical-align: top;">arp_op</td> </tr> <tr> <td style="vertical-align: top;">saddr ether</td> <td style="vertical-align: top;">Ethernet sender address</td> <td style="vertical-align: top;">ether_addr</td> </tr> <tr> <td style="vertical-align: top;">daddr ether</td> <td style="vertical-align: top;">Ethernet target address</td> <td style="vertical-align: top;">ether_addr</td> </tr> <tr> <td style="vertical-align: top;">saddr ip</td> <td style="vertical-align: top;">IPv4 sender address</td> <td style="vertical-align: top;">ipv4_addr</td> </tr> <tr> <td style="vertical-align: top;">daddr ip</td> <td style="vertical-align: top;">IPv4 target address</td> <td style="vertical-align: top;">ipv4_addr</td> </tr>
</table>
 <h3>IPV4 HEADER EXPRESSION</h3> <pre><b>ip</b> {<b>version</b> | <b>hdrlength</b> | <b>dscp</b> | <b>ecn</b> | <b>length</b> | <b>id</b> | <b>frag-off</b> | <b>ttl</b> | <b>protocol</b> | <b>checksum</b> | <b>saddr</b> | <b>daddr</b> }
</pre> <p><b>Table 39. IPv4 header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">version</td> <td style="vertical-align: top;">IP header version (4)</td> <td style="vertical-align: top;">integer (4 bit)</td> </tr> <tr> <td style="vertical-align: top;">hdrlength</td> <td style="vertical-align: top;">IP header length including options</td> <td style="vertical-align: top;">integer (4 bit) FIXME scaling</td> </tr> <tr> <td style="vertical-align: top;">dscp</td> <td style="vertical-align: top;">Differentiated Services Code Point</td> <td style="vertical-align: top;">dscp</td> </tr> <tr> <td style="vertical-align: top;">ecn</td> <td style="vertical-align: top;">Explicit Congestion Notification</td> <td style="vertical-align: top;">ecn</td> </tr> <tr> <td style="vertical-align: top;">length</td> <td style="vertical-align: top;">Total packet length</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">id</td> <td style="vertical-align: top;">IP ID</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">frag-off</td> <td style="vertical-align: top;">Fragment offset</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">ttl</td> <td style="vertical-align: top;">Time to live</td> <td style="vertical-align: top;">integer (8 bit)</td> </tr> <tr> <td style="vertical-align: top;">protocol</td> <td style="vertical-align: top;">Upper layer protocol</td> <td style="vertical-align: top;">inet_proto</td> </tr> <tr> <td style="vertical-align: top;">checksum</td> <td style="vertical-align: top;">IP header checksum</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">saddr</td> <td style="vertical-align: top;">Source address</td> <td style="vertical-align: top;">ipv4_addr</td> </tr> <tr> <td style="vertical-align: top;">daddr</td> <td style="vertical-align: top;">Destination address</td> <td style="vertical-align: top;">ipv4_addr</td> </tr>
</table>

<p>Careful with matching on <b>ip length</b>: The Linux kernel might aggregate several packets into one big packet that is larger than MTU. Moreover, if GRO/GSO maximum size is larger than 65535 (see man <a href="/docs/linux/man/8-ip-link/">ip-link</a>(8), specifically gro_ipv4_max_size and gso_ipv4_max_size), then <b>ip length</b> might be 0 for such jumbo packets. <b>meta length</b> allows you to match on the packet length including the IP header size.</p> <h3>ICMP HEADER EXPRESSION</h3> <pre><b>icmp</b> {<b>type</b> | <b>code</b> | <b>checksum</b> | <b>id</b> | <b>sequence</b> | <b>gateway</b> | <b>mtu</b>}</pre> <p>This expression refers to ICMP header fields. When using it in <b>inet</b>, <b>bridge</b> or <b>netdev</b> families, it will cause an implicit dependency on IPv4 to be created. To match on unusual cases like ICMP over IPv6, one has to add an explicit <b>meta protocol ip6</b> match to the rule.</p>
<p><b>Table 40. ICMP header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">type</td> <td style="vertical-align: top;">ICMP type field</td> <td style="vertical-align: top;">icmp_type</td> </tr> <tr> <td style="vertical-align: top;">code</td> <td style="vertical-align: top;">ICMP code field</td> <td style="vertical-align: top;">integer (8 bit)</td> </tr> <tr> <td style="vertical-align: top;">checksum</td> <td style="vertical-align: top;">ICMP checksum field</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">id</td> <td style="vertical-align: top;">ID of echo request/response</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">sequence</td> <td style="vertical-align: top;">sequence number of echo request/response</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">gateway</td> <td style="vertical-align: top;">gateway of redirects</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">mtu</td> <td style="vertical-align: top;">MTU of path MTU discovery</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr>
</table>
 <h3>IGMP HEADER EXPRESSION</h3> <pre><b>igmp</b> {<b>type</b> | <b>mrt</b> | <b>checksum</b> | <b>group</b>}
</pre> <p>This expression refers to IGMP header fields. When using it in <b>inet</b>, <b>bridge</b> or <b>netdev</b> families, it will cause an implicit dependency on IPv4 to be created. To match on unusual cases like IGMP over IPv6, one has to add an explicit <b>meta protocol ip6</b> match to the rule.</p>
<p><b>Table 41. IGMP header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">type</td> <td style="vertical-align: top;">IGMP type field</td> <td style="vertical-align: top;">igmp_type</td> </tr> <tr> <td style="vertical-align: top;">mrt</td> <td style="vertical-align: top;">IGMP maximum response time field</td> <td style="vertical-align: top;">integer (8 bit)</td> </tr> <tr> <td style="vertical-align: top;">checksum</td> <td style="vertical-align: top;">IGMP checksum field</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">group</td> <td style="vertical-align: top;">Group address</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr>
</table>
 <h3>IPV6 HEADER EXPRESSION</h3> <pre><b>ip6</b> {<b>version</b> | <b>dscp</b> | <b>ecn</b> | <b>flowlabel</b> | <b>length</b> | <b>nexthdr</b> | <b>hoplimit</b> | <b>saddr</b> | <b>daddr</b>}
</pre> <p>This expression refers to the ipv6 header fields. Caution when using <b>ip6 nexthdr</b>, the value only refers to the next header, i.e. <b>ip6 nexthdr tcp</b> will only match if the ipv6 packet does not contain any extension headers. Packets that are fragmented or e.g. contain a routing extension headers will not be matched. Please use <b>meta l4proto</b> if you wish to match the real transport header and ignore any additional extension headers instead.</p>
<p><b>Table 42. IPv6 header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">version</td> <td style="vertical-align: top;">IP header version (6)</td> <td style="vertical-align: top;">integer (4 bit)</td> </tr> <tr> <td style="vertical-align: top;">dscp</td> <td style="vertical-align: top;">Differentiated Services Code Point</td> <td style="vertical-align: top;">dscp</td> </tr> <tr> <td style="vertical-align: top;">ecn</td> <td style="vertical-align: top;">Explicit Congestion Notification</td> <td style="vertical-align: top;">ecn</td> </tr> <tr> <td style="vertical-align: top;">flowlabel</td> <td style="vertical-align: top;">Flow label</td> <td style="vertical-align: top;">integer (20 bit)</td> </tr> <tr> <td style="vertical-align: top;">length</td> <td style="vertical-align: top;">Payload length</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">nexthdr</td> <td style="vertical-align: top;">Nexthdr protocol</td> <td style="vertical-align: top;">inet_proto</td> </tr> <tr> <td style="vertical-align: top;">hoplimit</td> <td style="vertical-align: top;">Hop limit</td> <td style="vertical-align: top;">integer (8 bit)</td> </tr> <tr> <td style="vertical-align: top;">saddr</td> <td style="vertical-align: top;">Source address</td> <td style="vertical-align: top;">ipv6_addr</td> </tr> <tr> <td style="vertical-align: top;">daddr</td> <td style="vertical-align: top;">Destination address</td> <td style="vertical-align: top;">ipv6_addr</td> </tr>
</table>

<p>Careful with matching on <b>ip6 length</b>: The Linux kernel might aggregate several packets into one big packet that is larger than MTU. Moreover, if GRO/GSO maximum size is larger than 65535 (see man <a href="/docs/linux/man/8-ip-link/">ip-link</a>(8), specifically gro_max_size and gso_max_size), then <b>ip6 length</b> might be 0 for such jumbo packets. <b>meta length</b> allows you to match on the packet length including the IPv6 header size. <br/>
</p>
<p><b>Using ip6 header expressions</b>.</p>
 <pre># matching if first extension header indicates a fragment
ip6 nexthdr ipv6-frag</pre>  <h3>ICMPV6 HEADER EXPRESSION</h3> <pre><b>icmpv6</b> {<b>type</b> | <b>code</b> | <b>checksum</b> | <b>parameter-problem</b> | <b>packet-too-big</b> | <b>id</b> | <b>sequence</b> | <b>max-delay</b> | <b>taddr</b> | <b>daddr</b>}</pre> <p>This expression refers to ICMPv6 header fields. When using it in <b>inet</b>, <b>bridge</b> or <b>netdev</b> families, it will cause an implicit dependency on IPv6 to be created. To match on unusual cases like ICMPv6 over IPv4, one has to add an explicit <b>meta protocol ip</b> match to the rule.</p>
<p><b>Table 43. ICMPv6 header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">type</td> <td style="vertical-align: top;">ICMPv6 type field</td> <td style="vertical-align: top;">icmpv6_type</td> </tr> <tr> <td style="vertical-align: top;">code</td> <td style="vertical-align: top;">ICMPv6 code field</td> <td style="vertical-align: top;">integer (8 bit)</td> </tr> <tr> <td style="vertical-align: top;">checksum</td> <td style="vertical-align: top;">ICMPv6 checksum field</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">parameter-problem</td> <td style="vertical-align: top;">pointer to problem</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">packet-too-big</td> <td style="vertical-align: top;">oversized MTU</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">id</td> <td style="vertical-align: top;">ID of echo request/response</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">sequence</td> <td style="vertical-align: top;">sequence number of echo request/response</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">max-delay</td> <td style="vertical-align: top;">maximum response delay of MLD queries</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">taddr</td> <td style="vertical-align: top;">target address of neighbor solicit/advert, redirect or MLD</td> <td style="vertical-align: top;">ipv6_addr</td> </tr> <tr> <td style="vertical-align: top;">daddr</td> <td style="vertical-align: top;">destination address of redirect</td> <td style="vertical-align: top;">ipv6_addr</td> </tr>
</table>
 <h3>TCP HEADER EXPRESSION</h3> <pre><b>tcp</b> {<b>sport</b> | <b>dport</b> | <b>sequence</b> | <b>ackseq</b> | <b>doff</b> | <b>reserved</b> | <b>flags</b> | <b>window</b> | <b>checksum</b> | <b>urgptr</b>}
</pre> <p><b>Table 44. TCP header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">sport</td> <td style="vertical-align: top;">Source port</td> <td style="vertical-align: top;">inet_service</td> </tr> <tr> <td style="vertical-align: top;">dport</td> <td style="vertical-align: top;">Destination port</td> <td style="vertical-align: top;">inet_service</td> </tr> <tr> <td style="vertical-align: top;">sequence</td> <td style="vertical-align: top;">Sequence number</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">ackseq</td> <td style="vertical-align: top;">Acknowledgement number</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">doff</td> <td style="vertical-align: top;">Data offset</td> <td style="vertical-align: top;">integer (4 bit) FIXME scaling</td> </tr> <tr> <td style="vertical-align: top;">reserved</td> <td style="vertical-align: top;">Reserved area</td> <td style="vertical-align: top;">integer (4 bit)</td> </tr> <tr> <td style="vertical-align: top;">flags</td> <td style="vertical-align: top;">TCP flags</td> <td style="vertical-align: top;">tcp_flag</td> </tr> <tr> <td style="vertical-align: top;">window</td> <td style="vertical-align: top;">Window</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">checksum</td> <td style="vertical-align: top;">Checksum</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">urgptr</td> <td style="vertical-align: top;">Urgent pointer</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr>
</table>
 <h3>UDP HEADER EXPRESSION</h3> <pre><b>udp</b> {<b>sport</b> | <b>dport</b> | <b>length</b> | <b>checksum</b>}
</pre> <p><b>Table 45. UDP header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">sport</td> <td style="vertical-align: top;">Source port</td> <td style="vertical-align: top;">inet_service</td> </tr> <tr> <td style="vertical-align: top;">dport</td> <td style="vertical-align: top;">Destination port</td> <td style="vertical-align: top;">inet_service</td> </tr> <tr> <td style="vertical-align: top;">length</td> <td style="vertical-align: top;">Total packet length</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">checksum</td> <td style="vertical-align: top;">Checksum</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr>
</table>
 <h3>UDP-LITE HEADER EXPRESSION</h3> <pre><b>udplite</b> {<b>sport</b> | <b>dport</b> | <b>checksum</b>}
</pre> <p><b>Table 46. UDP-Lite header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">sport</td> <td style="vertical-align: top;">Source port</td> <td style="vertical-align: top;">inet_service</td> </tr> <tr> <td style="vertical-align: top;">dport</td> <td style="vertical-align: top;">Destination port</td> <td style="vertical-align: top;">inet_service</td> </tr> <tr> <td style="vertical-align: top;">checksum</td> <td style="vertical-align: top;">Checksum</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr>
</table>
 <h3>SCTP HEADER EXPRESSION</h3> <pre><b>sctp</b> {<b>sport</b> | <b>dport</b> | <b>vtag</b> | <b>checksum</b>}
<b>sctp chunk</b> <i>CHUNK</i> [ <i>FIELD</i> ]
<i>CHUNK</i> := <b>data</b> | <b>init</b> | <b>init-ack</b> | <b>sack</b> | <b>heartbeat</b> |
           <b>heartbeat-ack</b> | <b>abort</b> | <b>shutdown</b> | <b>shutdown-ack</b> | <b>error</b> |
           <b>cookie-echo</b> | <b>cookie-ack</b> | <b>ecne</b> | <b>cwr</b> | <b>shutdown-complete</b>
           | <b>asconf-ack</b> | <b>forward-tsn</b> | <b>asconf</b>
<i>FIELD</i> := <i>COMMON_FIELD</i> | <i>DATA_FIELD</i> | <i>INIT_FIELD</i> | <i>INIT_ACK_FIELD</i> |
           <i>SACK_FIELD</i> | <i>SHUTDOWN_FIELD</i> | <i>ECNE_FIELD</i> | <i>CWR_FIELD</i> |
           <i>ASCONF_ACK_FIELD</i> | <i>FORWARD_TSN_FIELD</i> | <i>ASCONF_FIELD</i>
<i>COMMON_FIELD</i> := <b>type</b> | <b>flags</b> | <b>length</b>
<i>DATA_FIELD</i> := <b>tsn</b> | <b>stream</b> | <b>ssn</b> | <b>ppid</b>
<i>INIT_FIELD</i> := <b>init-tag</b> | <b>a-rwnd</b> | <b>num-outbound-streams</b> |
                <b>num-inbound-streams</b> | <b>initial-tsn</b>
<i>INIT_ACK_FIELD</i> := <i>INIT_FIELD</i>
<i>SACK_FIELD</i> := <b>cum-tsn-ack</b> | <b>a-rwnd</b> | <b>num-gap-ack-blocks</b> |
                <b>num-dup-tsns</b>
<i>SHUTDOWN_FIELD</i> := <b>cum-tsn-ack</b>
<i>ECNE_FIELD</i> := <b>lowest-tsn</b>
<i>CWR_FIELD</i> := <b>lowest-tsn</b>
<i>ASCONF_ACK_FIELD</i> := <b>seqno</b>
<i>FORWARD_TSN_FIELD</i> := <b>new-cum-tsn</b>
<i>ASCONF_FIELD</i> := <b>seqno</b></pre> <p><b>Table 47. SCTP header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">sport</td> <td style="vertical-align: top;">Source port</td> <td style="vertical-align: top;">inet_service</td> </tr> <tr> <td style="vertical-align: top;">dport</td> <td style="vertical-align: top;">Destination port</td> <td style="vertical-align: top;">inet_service</td> </tr> <tr> <td style="vertical-align: top;">vtag</td> <td style="vertical-align: top;">Verification Tag</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">checksum</td> <td style="vertical-align: top;">Checksum</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">chunk</td> <td style="vertical-align: top;">Search chunk in packet</td> <td style="vertical-align: top;">without <i>FIELD</i>, boolean indicating existence</td> </tr>
</table>

<p><b>Table 48. SCTP chunk fields</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Width in bits</b></td> <td style="vertical-align: top;"><b>Chunk</b></td> <td style="vertical-align: top;"><b>Notes</b></td> </tr> <tr> <td style="vertical-align: top;">type</td> <td style="vertical-align: top;">8</td> <td style="vertical-align: top;">all</td> <td style="vertical-align: top;">not useful, defined by chunk type</td> </tr> <tr> <td style="vertical-align: top;">flags</td> <td style="vertical-align: top;">8</td> <td style="vertical-align: top;">all</td> <td style="vertical-align: top;">semantics defined on per-chunk basis</td> </tr> <tr> <td style="vertical-align: top;">length</td> <td style="vertical-align: top;">16</td> <td style="vertical-align: top;">all</td> <td style="vertical-align: top;">length of this chunk in bytes excluding padding</td> </tr> <tr> <td style="vertical-align: top;">tsn</td> <td style="vertical-align: top;">32</td> <td style="vertical-align: top;">data</td> <td style="vertical-align: top;">transmission sequence number</td> </tr> <tr> <td style="vertical-align: top;">stream</td> <td style="vertical-align: top;">16</td> <td style="vertical-align: top;">data</td> <td style="vertical-align: top;">stream identifier</td> </tr> <tr> <td style="vertical-align: top;">ssn</td> <td style="vertical-align: top;">16</td> <td style="vertical-align: top;">data</td> <td style="vertical-align: top;">stream sequence number</td> </tr> <tr> <td style="vertical-align: top;">ppid</td> <td style="vertical-align: top;">32</td> <td style="vertical-align: top;">data</td> <td style="vertical-align: top;">payload protocol identifier</td> </tr> <tr> <td style="vertical-align: top;">init-tag</td> <td style="vertical-align: top;">32</td> <td style="vertical-align: top;">init, init-ack</td> <td style="vertical-align: top;">initiate tag</td> </tr> <tr> <td style="vertical-align: top;">a-rwnd</td> <td style="vertical-align: top;">32</td> <td style="vertical-align: top;">init, init-ack, sack</td> <td style="vertical-align: top;">advertised receiver window credit</td> </tr> <tr> <td style="vertical-align: top;">num-outbound-streams</td> <td style="vertical-align: top;">16</td> <td style="vertical-align: top;">init, init-ack</td> <td style="vertical-align: top;">number of outbound streams</td> </tr> <tr> <td style="vertical-align: top;">num-inbound-streams</td> <td style="vertical-align: top;">16</td> <td style="vertical-align: top;">init, init-ack</td> <td style="vertical-align: top;">number of inbound streams</td> </tr> <tr> <td style="vertical-align: top;">initial-tsn</td> <td style="vertical-align: top;">32</td> <td style="vertical-align: top;">init, init-ack</td> <td style="vertical-align: top;">initial transmit sequence number</td> </tr> <tr> <td style="vertical-align: top;">cum-tsn-ack</td> <td style="vertical-align: top;">32</td> <td style="vertical-align: top;">sack, shutdown</td> <td style="vertical-align: top;">cumulative transmission sequence number acknowledged</td> </tr> <tr> <td style="vertical-align: top;">num-gap-ack-blocks</td> <td style="vertical-align: top;">16</td> <td style="vertical-align: top;">sack</td> <td style="vertical-align: top;">number of Gap Ack Blocks included</td> </tr> <tr> <td style="vertical-align: top;">num-dup-tsns</td> <td style="vertical-align: top;">16</td> <td style="vertical-align: top;">sack</td> <td style="vertical-align: top;">number of duplicate transmission sequence numbers received</td> </tr> <tr> <td style="vertical-align: top;">lowest-tsn</td> <td style="vertical-align: top;">32</td> <td style="vertical-align: top;">ecne, cwr</td> <td style="vertical-align: top;">lowest transmission sequence number</td> </tr> <tr> <td style="vertical-align: top;">seqno</td> <td style="vertical-align: top;">32</td> <td style="vertical-align: top;">asconf-ack, asconf</td> <td style="vertical-align: top;">sequence number</td> </tr> <tr> <td style="vertical-align: top;">new-cum-tsn</td> <td style="vertical-align: top;">32</td> <td style="vertical-align: top;">forward-tsn</td> <td style="vertical-align: top;">new cumulative transmission sequence number</td> </tr>
</table>
 <h3>DCCP HEADER EXPRESSION</h3> <pre><b>dccp</b> {<b>sport</b> | <b>dport</b> | <b>type</b>}
</pre> <p><b>Table 49. DCCP header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">sport</td> <td style="vertical-align: top;">Source port</td> <td style="vertical-align: top;">inet_service</td> </tr> <tr> <td style="vertical-align: top;">dport</td> <td style="vertical-align: top;">Destination port</td> <td style="vertical-align: top;">inet_service</td> </tr> <tr> <td style="vertical-align: top;">type</td> <td style="vertical-align: top;">Packet type</td> <td style="vertical-align: top;">dccp_pkttype</td> </tr>
</table>
 <h3>AUTHENTICATION HEADER EXPRESSION</h3> <pre><b>ah</b> {<b>nexthdr</b> | <b>hdrlength</b> | <b>reserved</b> | <b>spi</b> | <b>sequence</b>}
</pre> <p><b>Table 50. AH header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">nexthdr</td> <td style="vertical-align: top;">Next header protocol</td> <td style="vertical-align: top;">inet_proto</td> </tr> <tr> <td style="vertical-align: top;">hdrlength</td> <td style="vertical-align: top;">AH Header length</td> <td style="vertical-align: top;">integer (8 bit)</td> </tr> <tr> <td style="vertical-align: top;">reserved</td> <td style="vertical-align: top;">Reserved area</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">spi</td> <td style="vertical-align: top;">Security Parameter Index</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">sequence</td> <td style="vertical-align: top;">Sequence number</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr>
</table>
 <h3>ENCRYPTED SECURITY PAYLOAD HEADER EXPRESSION</h3> <pre><b>esp</b> {<b>spi</b> | <b>sequence</b>}
</pre> <p><b>Table 51. ESP header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">spi</td> <td style="vertical-align: top;">Security Parameter Index</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">sequence</td> <td style="vertical-align: top;">Sequence number</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr>
</table>
 <h3>IPCOMP HEADER EXPRESSION</h3>
<p><b>comp</b> {<b>nexthdr</b> | <b>flags</b> | <b>cpi</b>}</p>
<p><b>Table 52. IPComp header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">nexthdr</td> <td style="vertical-align: top;">Next header protocol</td> <td style="vertical-align: top;">inet_proto</td> </tr> <tr> <td style="vertical-align: top;">flags</td> <td style="vertical-align: top;">Flags</td> <td style="vertical-align: top;">bitmask</td> </tr> <tr> <td style="vertical-align: top;">cpi</td> <td style="vertical-align: top;">compression Parameter Index</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr>
</table>
 <h3>GRE HEADER EXPRESSION</h3> <pre><b>gre</b> {<b>flags</b> | <b>version</b> | <b>protocol</b>}
<b>gre</b> <b>ip</b> {<b>version</b> | <b>hdrlength</b> | <b>dscp</b> | <b>ecn</b> | <b>length</b> | <b>id</b> | <b>frag-off</b> | <b>ttl</b> | <b>protocol</b> | <b>checksum</b> | <b>saddr</b> | <b>daddr</b> }
<b>gre</b> <b>ip6</b> {<b>version</b> | <b>dscp</b> | <b>ecn</b> | <b>flowlabel</b> | <b>length</b> | <b>nexthdr</b> | <b>hoplimit</b> | <b>saddr</b> | <b>daddr</b>}</pre> <p>The gre expression is used to match on the gre header fields. This expression also allows one to match on the IPv4 or IPv6 packet within the gre header.</p>
<p><b>Table 53. GRE header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">flags</td> <td style="vertical-align: top;">checksum, routing, key, sequence and strict source route flags</td> <td style="vertical-align: top;">integer (5 bit)</td> </tr> <tr> <td style="vertical-align: top;">version</td> <td style="vertical-align: top;">gre version field, 0 for GRE and 1 for PPTP</td> <td style="vertical-align: top;">integer (3 bit)</td> </tr> <tr> <td style="vertical-align: top;">protocol</td> <td style="vertical-align: top;">EtherType of encapsulated packet</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr>
</table>

<p><b>Matching inner IPv4 destination address encapsulated in gre</b>.</p>
 <pre>netdev filter ingress gre ip daddr 9.9.9.9 counter</pre>  <h3>GENEVE HEADER EXPRESSION</h3> <pre><b>geneve</b> {<b>vni</b> | <b>flags</b>}
<b>geneve</b> <b>ether</b> {<b>daddr</b> | <b>saddr</b> | <b>type</b>}
<b>geneve</b> <b>vlan</b> {<b>id</b> | <b>dei</b> | <b>pcp</b> | <b>type</b>}
<b>geneve</b> <b>ip</b> {<b>version</b> | <b>hdrlength</b> | <b>dscp</b> | <b>ecn</b> | <b>length</b> | <b>id</b> | <b>frag-off</b> | <b>ttl</b> | <b>protocol</b> | <b>checksum</b> | <b>saddr</b> | <b>daddr</b> }
<b>geneve</b> <b>ip6</b> {<b>version</b> | <b>dscp</b> | <b>ecn</b> | <b>flowlabel</b> | <b>length</b> | <b>nexthdr</b> | <b>hoplimit</b> | <b>saddr</b> | <b>daddr</b>}
<b>geneve</b> <b>tcp</b> {<b>sport</b> | <b>dport</b> | <b>sequence</b> | <b>ackseq</b> | <b>doff</b> | <b>reserved</b> | <b>flags</b> | <b>window</b> | <b>checksum</b> | <b>urgptr</b>}
<b>geneve</b> <b>udp</b> {<b>sport</b> | <b>dport</b> | <b>length</b> | <b>checksum</b>}</pre> <p>The geneve expression is used to match on the geneve header fields. The geneve header encapsulates a ethernet frame within a <b>udp</b> packet. This expression requires that you restrict the matching to <b>udp</b> packets (usually at port 6081 according to IANA-assigned ports).</p>
<p><b>Table 54. GENEVE header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">protocol</td> <td style="vertical-align: top;">EtherType of encapsulated packet</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">vni</td> <td style="vertical-align: top;">Virtual Network ID (VNI)</td> <td style="vertical-align: top;">integer (24 bit)</td> </tr>
</table>

<p><b>Matching inner TCP destination port encapsulated in geneve</b>.</p>
 <pre>netdev filter ingress udp dport 4789 geneve tcp dport 80 counter</pre>  <h3>GRETAP HEADER EXPRESSION</h3> <pre><b>gretap</b> {<b>vni</b> | <b>flags</b>}
<b>gretap</b> <b>ether</b> {<b>daddr</b> | <b>saddr</b> | <b>type</b>}
<b>gretap</b> <b>vlan</b> {<b>id</b> | <b>dei</b> | <b>pcp</b> | <b>type</b>}
<b>gretap</b> <b>ip</b> {<b>version</b> | <b>hdrlength</b> | <b>dscp</b> | <b>ecn</b> | <b>length</b> | <b>id</b> | <b>frag-off</b> | <b>ttl</b> | <b>protocol</b> | <b>checksum</b> | <b>saddr</b> | <b>daddr</b> }
<b>gretap</b> <b>ip6</b> {<b>version</b> | <b>dscp</b> | <b>ecn</b> | <b>flowlabel</b> | <b>length</b> | <b>nexthdr</b> | <b>hoplimit</b> | <b>saddr</b> | <b>daddr</b>}
<b>gretap</b> <b>tcp</b> {<b>sport</b> | <b>dport</b> | <b>sequence</b> | <b>ackseq</b> | <b>doff</b> | <b>reserved</b> | <b>flags</b> | <b>window</b> | <b>checksum</b> | <b>urgptr</b>}
<b>gretap</b> <b>udp</b> {<b>sport</b> | <b>dport</b> | <b>length</b> | <b>checksum</b>}</pre> <p>The gretap expression is used to match on the encapsulated ethernet frame within the gre header. Use the <b>gre</b> expression to match on the <b>gre</b> header fields.</p>
<p><b>Matching inner TCP destination port encapsulated in gretap</b>.</p>
 <pre>netdev filter ingress gretap tcp dport 80 counter</pre>  <h3>VXLAN HEADER EXPRESSION</h3> <pre><b>vxlan</b> {<b>vni</b> | <b>flags</b>}
<b>vxlan</b> <b>ether</b> {<b>daddr</b> | <b>saddr</b> | <b>type</b>}
<b>vxlan</b> <b>vlan</b> {<b>id</b> | <b>dei</b> | <b>pcp</b> | <b>type</b>}
<b>vxlan</b> <b>ip</b> {<b>version</b> | <b>hdrlength</b> | <b>dscp</b> | <b>ecn</b> | <b>length</b> | <b>id</b> | <b>frag-off</b> | <b>ttl</b> | <b>protocol</b> | <b>checksum</b> | <b>saddr</b> | <b>daddr</b> }
<b>vxlan</b> <b>ip6</b> {<b>version</b> | <b>dscp</b> | <b>ecn</b> | <b>flowlabel</b> | <b>length</b> | <b>nexthdr</b> | <b>hoplimit</b> | <b>saddr</b> | <b>daddr</b>}
<b>vxlan</b> <b>tcp</b> {<b>sport</b> | <b>dport</b> | <b>sequence</b> | <b>ackseq</b> | <b>doff</b> | <b>reserved</b> | <b>flags</b> | <b>window</b> | <b>checksum</b> | <b>urgptr</b>}
<b>vxlan</b> <b>udp</b> {<b>sport</b> | <b>dport</b> | <b>length</b> | <b>checksum</b>}</pre> <p>The vxlan expression is used to match on the vxlan header fields. The vxlan header encapsulates a ethernet frame within a <b>udp</b> packet. This expression requires that you restrict the matching to <b>udp</b> packets (usually at port 4789 according to IANA-assigned ports).</p>
<p><b>Table 55. VXLAN header expression</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">flags</td> <td style="vertical-align: top;">vxlan flags</td> <td style="vertical-align: top;">integer (8 bit)</td> </tr> <tr> <td style="vertical-align: top;">vni</td> <td style="vertical-align: top;">Virtual Network ID (VNI)</td> <td style="vertical-align: top;">integer (24 bit)</td> </tr>
</table>

<p><b>Matching inner TCP destination port encapsulated in vxlan</b>.</p>
 <pre>netdev filter ingress udp dport 4789 vxlan tcp dport 80 counter</pre>  <h3>RAW PAYLOAD EXPRESSION</h3> <pre><b>@</b><i>base</i><b>,</b><i>offset</i><b>,</b><i>length</i></pre> <p>The raw payload expression instructs to load <i>length</i> bits starting at <i>offset</i> bits. Bit 0 refers to the very first bit — in the C programming language, this corresponds to the topmost bit, i.e. 0x80 in case of an octet. They are useful to match headers that do not have a human-readable template expression yet. Note that nft will not add dependencies for Raw payload expressions. If you e.g. want to match protocol fields of a transport header with protocol number 5, you need to manually exclude packets that have a different transport header, for instance by using <b>meta l4proto 5</b> before the raw expression.</p>
<p><b>Table 56. Supported payload protocol bases</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Base</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">ll</td> <td style="vertical-align: top;">Link layer, for example the Ethernet header</td> </tr> <tr> <td style="vertical-align: top;">nh</td> <td style="vertical-align: top;">Network header, for example IPv4 or IPv6</td> </tr> <tr> <td style="vertical-align: top;">th</td> <td style="vertical-align: top;">Transport Header, for example TCP</td> </tr> <tr> <td style="vertical-align: top;">ih</td> <td style="vertical-align: top;">Inner Header / Payload, i.e. after the L4 transport level header</td> </tr>
</table>

<p><b>Matching destination port of both UDP and TCP</b>.</p>
 <pre>inet filter input meta l4proto {tcp, udp} @th,16,16 { 53, 80 }</pre> <p>The above can also be written as</p>
 <pre>inet filter input meta l4proto {tcp, udp} th dport { 53, 80 }</pre> <p>it is more convenient, but like the raw expression notation no dependencies are created or checked. It is the users responsibility to restrict matching to those header types that have a notion of ports. Otherwise, rules using raw expressions will errnously match unrelated packets, e.g. mis-interpreting ESP packets SPI field as a port.</p>
<p><b>Rewrite arp packet target hardware address if target protocol address matches a given address</b>.</p>
 <pre>input meta iifname enp2s0 arp ptype 0x0800 arp htype 1 arp hlen 6 arp plen 4 @nh,192,32 0xc0a88f10 @nh,144,48 set 0x112233445566 accept</pre>  <h3>EXTENSION HEADER EXPRESSIONS</h3>
<p>Extension header expressions refer to data from variable-sized protocol headers, such as IPv6 extension headers, TCP options and IPv4 options.</p>
<p>nftables currently supports matching (finding) a given ipv6 extension header, TCP option or IPv4 option.</p>
 <pre><b>hbh</b> {<b>nexthdr</b> | <b>hdrlength</b>}
<b>frag</b> {<b>nexthdr</b> | <b>frag-off</b> | <b>more-fragments</b> | <b>id</b>}
<b>rt</b> {<b>nexthdr</b> | <b>hdrlength</b> | <b>type</b> | <b>seg-left</b>}
<b>dst</b> {<b>nexthdr</b> | <b>hdrlength</b>}
<b>mh</b> {<b>nexthdr</b> | <b>hdrlength</b> | <b>checksum</b> | <b>type</b>}
<b>srh</b> {<b>flags</b> | <b>tag</b> | <b>sid</b> | <b>seg-left</b>}
<b>tcp option</b> {<b>eol</b> | <b>nop</b> | <b>maxseg</b> | <b>window</b> | <b>sack-perm</b> | <b>sack</b> | <b>sack0</b> | <b>sack1</b> | <b>sack2</b> | <b>sack3</b> | <b>timestamp</b> | <b>mptcp</b> } <i>tcp_option_field</i>
<b>ip option</b> { lsrr | ra | rr | ssrr } <i>ip_option_field</i></pre> <p>The following syntaxes are valid only in a relational expression with boolean type on right-hand side for checking header existence only:</p>
 <pre><b>exthdr</b> {<b>hbh</b> | <b>frag</b> | <b>rt</b> | <b>dst</b> | <b>mh</b>}
<b>tcp option</b> {<b>eol</b> | <b>nop</b> | <b>maxseg</b> | <b>window</b> | <b>sack-perm</b> | <b>sack</b> | <b>sack0</b> | <b>sack1</b> | <b>sack2</b> | <b>sack3</b> | <b>timestamp</b> | <b>mptcp</b> }
<b>ip option</b> { lsrr | ra | rr | ssrr }
<b>dccp option</b> <i>dccp_option_type</i></pre> <p><b>Table 57. IPv6 extension headers</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">hbh</td> <td style="vertical-align: top;">Hop by Hop</td> </tr> <tr> <td style="vertical-align: top;">rt</td> <td style="vertical-align: top;">Routing Header</td> </tr> <tr> <td style="vertical-align: top;">frag</td> <td style="vertical-align: top;">Fragmentation header</td> </tr> <tr> <td style="vertical-align: top;">dst</td> <td style="vertical-align: top;">dst options</td> </tr> <tr> <td style="vertical-align: top;">mh</td> <td style="vertical-align: top;">Mobility Header</td> </tr> <tr> <td style="vertical-align: top;">srh</td> <td style="vertical-align: top;">Segment Routing Header</td> </tr>
</table>

<p><b>Table 58. TCP Options</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>TCP option fields</b></td> </tr> <tr> <td style="vertical-align: top;">eol</td> <td style="vertical-align: top;">End if option list</td> <td style="vertical-align: top;">-</td> </tr> <tr> <td style="vertical-align: top;">nop</td> <td style="vertical-align: top;">1 Byte TCP Nop padding option</td> <td style="vertical-align: top;">-</td> </tr> <tr> <td style="vertical-align: top;">maxseg</td> <td style="vertical-align: top;">TCP Maximum Segment Size</td> <td style="vertical-align: top;">length, size</td> </tr> <tr> <td style="vertical-align: top;">window</td> <td style="vertical-align: top;">TCP Window Scaling</td> <td style="vertical-align: top;">length, count</td> </tr> <tr> <td style="vertical-align: top;">sack-perm</td> <td style="vertical-align: top;">TCP SACK permitted</td> <td style="vertical-align: top;">length</td> </tr> <tr> <td style="vertical-align: top;">sack</td> <td style="vertical-align: top;">TCP Selective Acknowledgement (alias of block 0)</td> <td style="vertical-align: top;">length, left, right</td> </tr> <tr> <td style="vertical-align: top;">sack0</td> <td style="vertical-align: top;">TCP Selective Acknowledgement (block 0)</td> <td style="vertical-align: top;">length, left, right</td> </tr> <tr> <td style="vertical-align: top;">sack1</td> <td style="vertical-align: top;">TCP Selective Acknowledgement (block 1)</td> <td style="vertical-align: top;">length, left, right</td> </tr> <tr> <td style="vertical-align: top;">sack2</td> <td style="vertical-align: top;">TCP Selective Acknowledgement (block 2)</td> <td style="vertical-align: top;">length, left, right</td> </tr> <tr> <td style="vertical-align: top;">sack3</td> <td style="vertical-align: top;">TCP Selective Acknowledgement (block 3)</td> <td style="vertical-align: top;">length, left, right</td> </tr> <tr> <td style="vertical-align: top;">timestamp</td> <td style="vertical-align: top;">TCP Timestamps</td> <td style="vertical-align: top;">length, tsval, tsecr</td> </tr> <tr> <td style="vertical-align: top;">mptcp</td> <td style="vertical-align: top;">Multipath TCP</td> <td style="vertical-align: top;">subtype</td> </tr>
</table>

<p>Data types can be queried with <i>nft describe tcp option </i><i></i><b>keyword</b><i> [ </i><i></i><b>fieldname</b><i> ]</i>.</p>
<p>TCP option matching also supports raw expression syntax to access arbitrary options:</p>
 <pre><b>tcp option</b></pre>  <pre><b>tcp option</b> <b>@</b><i>number</i><b>,</b><i>offset</i><b>,</b><i>length</i></pre> <p><b>Table 59. IP Options</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>IP option fields</b></td> </tr> <tr> <td style="vertical-align: top;">lsrr</td> <td style="vertical-align: top;">Loose Source Route</td> <td style="vertical-align: top;">length, ptr, addr</td> </tr> <tr> <td style="vertical-align: top;">ra</td> <td style="vertical-align: top;">Router Alert</td> <td style="vertical-align: top;">length, value</td> </tr> <tr> <td style="vertical-align: top;">rr</td> <td style="vertical-align: top;">Record Route</td> <td style="vertical-align: top;">length, ptr, addr</td> </tr> <tr> <td style="vertical-align: top;">ssrr</td> <td style="vertical-align: top;">Strict Source Route</td> <td style="vertical-align: top;">length, ptr, addr</td> </tr>
</table>

<p><b>finding TCP options</b>.</p>
 <pre>filter input tcp option sack-perm exists counter</pre> <p><b>matching TCP options</b>.</p>
 <pre>filter input tcp option maxseg size lt 536</pre> <p><b>matching IPv6 exthdr</b>.</p>
 <pre>ip6 filter input frag more-fragments 1 counter</pre> <p><b>finding IP option</b>.</p>
 <pre>filter input ip option lsrr exists counter</pre> <p><b>finding DCCP option</b>.</p>
 <pre>filter input dccp option 40 exists counter</pre>  <h3>CONNTRACK EXPRESSIONS</h3>
<p>Conntrack expressions refer to meta data of the connection tracking entry associated with a packet.</p>
<p>There are three types of conntrack expressions. Some conntrack expressions require the flow direction before the conntrack key, others must be used directly because they are direction agnostic. The <b>packets</b>, <b>bytes</b> and <b>avgpkt</b> keywords can be used with or without a direction. If the direction is omitted, the sum of the original and the reply direction is returned. The same is true for the <b>zone</b>, if a direction is given, the zone is only matched if the zone id is tied to the given direction.</p>
 <pre><b>ct</b> {<b>state</b> | <b>direction</b> | <b>status</b> | <b>mark</b> | <b>expiration</b> | <b>helper</b> | <b>label</b> | <b>count</b> | <b>id</b>}
<b>ct</b> [<b>original</b> | <b>reply</b>] {<b>l3proto</b> | <b>protocol</b> | <b>bytes</b> | <b>packets</b> | <b>avgpkt</b> | <b>zone</b>}
<b>ct</b> {<b>original</b> | <b>reply</b>} {<b>proto-src</b> | <b>proto-dst</b>}
<b>ct</b> {<b>original</b> | <b>reply</b>} {<b>ip</b> | <b>ip6</b>} {<b>saddr</b> | <b>daddr</b>}</pre> <p>The conntrack-specific types in this table are described in the sub-section CONNTRACK TYPES above.</p>
<p><b>Table 60. Conntrack expressions</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">state</td> <td style="vertical-align: top;">State of the connection</td> <td style="vertical-align: top;">ct_state</td> </tr> <tr> <td style="vertical-align: top;">direction</td> <td style="vertical-align: top;">Direction of the packet relative to the connection</td> <td style="vertical-align: top;">ct_dir</td> </tr> <tr> <td style="vertical-align: top;">status</td> <td style="vertical-align: top;">Status of the connection</td> <td style="vertical-align: top;">ct_status</td> </tr> <tr> <td style="vertical-align: top;">mark</td> <td style="vertical-align: top;">Connection mark</td> <td style="vertical-align: top;">mark</td> </tr> <tr> <td style="vertical-align: top;">expiration</td> <td style="vertical-align: top;">Connection expiration time</td> <td style="vertical-align: top;">time</td> </tr> <tr> <td style="vertical-align: top;">helper</td> <td style="vertical-align: top;">Helper associated with the connection</td> <td style="vertical-align: top;">string</td> </tr> <tr> <td style="vertical-align: top;">label</td> <td style="vertical-align: top;">Connection tracking label bit or symbolic name defined in connlabel.conf in the nftables include path</td> <td style="vertical-align: top;">ct_label</td> </tr> <tr> <td style="vertical-align: top;">l3proto</td> <td style="vertical-align: top;">Layer 3 protocol of the connection</td> <td style="vertical-align: top;">nf_proto</td> </tr> <tr> <td style="vertical-align: top;">saddr</td> <td style="vertical-align: top;">Source address of the connection for the given direction</td> <td style="vertical-align: top;">ipv4_addr/ipv6_addr</td> </tr> <tr> <td style="vertical-align: top;">daddr</td> <td style="vertical-align: top;">Destination address of the connection for the given direction</td> <td style="vertical-align: top;">ipv4_addr/ipv6_addr</td> </tr> <tr> <td style="vertical-align: top;">protocol</td> <td style="vertical-align: top;">Layer 4 protocol of the connection for the given direction</td> <td style="vertical-align: top;">inet_proto</td> </tr> <tr> <td style="vertical-align: top;">proto-src</td> <td style="vertical-align: top;">Layer 4 protocol source for the given direction</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">proto-dst</td> <td style="vertical-align: top;">Layer 4 protocol destination for the given direction</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">packets</td> <td style="vertical-align: top;">packet count seen in the given direction or sum of original and reply</td> <td style="vertical-align: top;">integer (64 bit)</td> </tr> <tr> <td style="vertical-align: top;">bytes</td> <td style="vertical-align: top;">byte count seen, see description for <b>packets</b> keyword</td> <td style="vertical-align: top;">integer (64 bit)</td> </tr> <tr> <td style="vertical-align: top;">avgpkt</td> <td style="vertical-align: top;">average bytes per packet, see description for <b>packets</b> keyword</td> <td style="vertical-align: top;">integer (64 bit)</td> </tr> <tr> <td style="vertical-align: top;">zone</td> <td style="vertical-align: top;">conntrack zone</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">count</td> <td style="vertical-align: top;">number of current connections</td> <td style="vertical-align: top;">integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">id</td> <td style="vertical-align: top;">Connection id</td> <td style="vertical-align: top;">ct_id</td> </tr>
</table>

<p><b>restrict the number of parallel connections to a server</b>.</p>
 <pre>nft add set filter ssh_flood '{ type ipv4_addr; flags dynamic; }'
nft add rule filter input tcp dport 22 add @ssh_flood '{ ip saddr ct count over 2 }' reject</pre>  <h2>STATEMENTS</h2>
<p>Statements represent actions to be performed. They can alter control flow (return, jump to a different chain, accept or drop the packet) or can perform actions, such as logging, rejecting a packet, etc.</p>
<p>Statements exist in two kinds. Terminal statements unconditionally terminate evaluation of the current rule, non-terminal statements either only conditionally or never terminate evaluation of the current rule, in other words, they are passive from the rule evaluation perspective. There can be an arbitrary amount of non-terminal statements in a rule, but only a single terminal statement as the final statement.</p> <h3>VERDICT STATEMENTS</h3>
<p>The verdict statements alter control flow in the ruleset and issue policy decisions for packets.</p>
 <pre>{<b>accept</b> | <b>drop</b> | <b>continue</b> | <b>return</b>}
{<b>jump</b> | <b>goto</b>} <i>CHAIN</i>
<i>CHAIN</i> := <i>chain_name</i> | <b>{</b> <i>statement</i> ... <b>}</b></pre> <p><b>accept</b> and <b>drop</b> are absolute verdicts — they terminate chain evaluation, as if the packet would have reached the end of the base chain with the equivalent policy decision set. See the section called “OVERALL EVALUATION OF THE RULESET” for more details.</p>
<table> <tr> <td style="vertical-align: top;"><b>accept</b></td> <td style="vertical-align: top;">Terminate evaluation early. Evaluation continues in the next base chain of higher or possibly equal priority from the same hook or in the first base chain of a later hook, if any. This means the packet can still be dropped in another base chain as well as any chain called from it. For example, an <b>accept</b> verdict in a chain of the <b>forward</b> hook still allows one to <b>drop</b> the packet in another <b>forward</b> hook base chain (or a chain called from it) that has a higher priority number or in a chain attached to the <b>postrouting</b> hook.</td> </tr> <tr> <td style="vertical-align: top;"><b>drop</b></td> <td style="vertical-align: top;">Immediately drop the packet and terminate ruleset evaluation. No further evaluation takes place. It is not possible to override a <b>drop</b> verdict.</td> </tr> <tr> <td style="vertical-align: top;"><b>jump</b> <i>CHAIN</i></td> <td style="vertical-align: top;">Store the current position in the call stack of chains and continue evaluation at the first rule of <i>CHAIN</i>. When the end of <i>CHAIN</i> is reached, an implicit <b>return</b> verdict is issued. When an absolute verdict is issued (respectively implied by a verdict-like statement) in <i>CHAIN</i>, evaluation terminates as described above.</td> </tr> <tr> <td style="vertical-align: top;"><b>goto</b> <i>CHAIN</i></td> <td style="vertical-align: top;">Equal to <b>jump</b> except that the current position is not stored in the call stack of chains.</td> </tr> <tr> <td style="vertical-align: top;"><b>return</b></td> <td style="vertical-align: top;">End evaluation of the current chain, pop the most recently added position from the call stack of chains and continue evaluation after that position. When there’s no position to pop (which is the case when the current chain is either the base chain or a regular chain that was reached solely via <b>goto</b> verdicts) end evaluation of the current base chain (and any regular chains called from it) using the base chain’s policy as implicit verdict.</td> </tr> <tr> <td style="vertical-align: top;"><b>continue</b></td> <td style="vertical-align: top;">Continue evaluation with the next rule. This is the default behaviour in case a rule issues no verdict.</td> </tr>
</table>

<p>An alternative to specifying the name of an existing, regular chain in <i>CHAIN</i> is to specify an anonymous chain ad-hoc. Like with anonymous sets, it can’t be referenced from another rule and will be removed along with the rule containing it.</p>
<p>All the above applies analogously to statements that imply a verdict: <b>redirect</b>, <b>dnat</b>, <b>snat</b> and <b>masquerade</b> internally issue an <b>accept</b> verdict at the end of their respective actions. <b>reject</b> and <b>synproxy</b> internally issue a <b>drop</b> verdict at the end of their respective actions. These statements thus behave like their implied verdicts, but with side effects.</p>
<p><b>Using verdict statements</b>.</p>
 <pre># process packets from eth0 and the internal network in from_lan
# chain, drop all packets from eth0 with different source addresses.
filter input iif eth0 ip saddr 192.168.0.0/24 jump from_lan
filter input iif eth0 drop
# jump and goto statements support anonymous chain creation
filter input iif eth0 jump { ip saddr 192.168.0.0/24 drop ; udp dport domain drop; }</pre>  <h3>PAYLOAD STATEMENT</h3> <pre><i>payload_expression</i> <b>set</b> <i>value</i></pre> <p>The payload statement alters packet content. It can be used for example to set ip DSCP (diffserv) header field or ipv6 flow labels.</p>
<p><b>route some packets instead of bridging</b>.</p>
 <pre># redirect tcp:http from 192.160.0.0/16 to local machine for routing instead of bridging
# assumes 00:11:22:33:44:55 is local MAC address.
bridge input meta iif eth0 ip saddr 192.168.0.0/16 tcp dport 80 meta pkttype set host ether daddr set 00:11:22:33:44:55</pre> <p><b>Set IPv4 DSCP header field</b>.</p>
 <pre>ip forward ip dscp set 42</pre>  <h3>EXTENSION HEADER STATEMENT</h3> <pre><i>extension_header_expression</i> <b>set</b> <i>value</i></pre> <p>The extension header statement alters packet content in variable-sized headers. This can currently be used to alter the TCP Maximum segment size of packets, similar to the TCPMSS target in iptables.</p>
<p><b>change tcp mss</b>.</p>
 <pre>tcp flags syn tcp option maxseg size set 1360
# set a size based on route information:
tcp flags syn tcp option maxseg size set rt mtu</pre> <p>You can also remove tcp options via reset keyword.</p>
<p><b>remove tcp option</b>.</p>
 <pre>tcp flags syn reset tcp option sack-perm</pre>  <h3>LOG STATEMENT</h3> <pre><b>log</b> [<b>prefix</b> <i>quoted_string</i>] [<b>level</b> <i>syslog-level</i>] [<b>flags</b> <i>log-flags</i>]
<b>log</b> <b>group</b> <i>nflog_group</i> [<b>prefix</b> <i>quoted_string</i>] [<b>queue-threshold</b> <i>value</i>] [<b>snaplen</b> <i>size</i>]
<b>log level audit</b></pre> <p>The log statement enables logging of matching packets. When this statement is used from a rule, the Linux kernel will print some information on all matching packets, such as header fields, via the kernel log (where it can be read with <a href="/docs/linux/man/1-dmesg/">dmesg</a>(1) or read in the syslog).</p>
<p>In the second form of invocation (if <i>nflog_group</i> is specified), the Linux kernel will pass the packet to nfnetlink_log which will send the log through a netlink socket to the specified group. One userspace process may subscribe to the group to receive the logs, see man(8) ulogd for the Netfilter userspace log daemon and libnetfilter_log documentation for details in case you would like to develop a custom program to digest your logs.</p>
<p>In the third form of invocation (if level audit is specified), the Linux kernel writes a message into the audit buffer suitably formatted for reading with auditd. Therefore no further formatting options (such as prefix or flags) are allowed in this mode.</p>
<p>This is a non-terminating statement, so the rule evaluation continues after the packet is logged.</p>
<p><b>Table 61. log statement options</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">prefix</td> <td style="vertical-align: top;">Log message prefix</td> <td style="vertical-align: top;">quoted string</td> </tr> <tr> <td style="vertical-align: top;">level</td> <td style="vertical-align: top;">Syslog level of logging</td> <td style="vertical-align: top;">string: emerg, alert, crit, err, warn [default], notice, info, debug, audit</td> </tr> <tr> <td style="vertical-align: top;">group</td> <td style="vertical-align: top;">NFLOG group to send messages to</td> <td style="vertical-align: top;">unsigned integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">snaplen</td> <td style="vertical-align: top;">Length of packet payload to include in netlink message</td> <td style="vertical-align: top;">unsigned integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">queue-threshold</td> <td style="vertical-align: top;">Number of packets to queue inside the kernel before sending them to userspace</td> <td style="vertical-align: top;">unsigned integer (32 bit)</td> </tr>
</table>

<p><b>Table 62. log-flags</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Flag</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">tcp sequence</td> <td style="vertical-align: top;">Log TCP sequence numbers.</td> </tr> <tr> <td style="vertical-align: top;">tcp options</td> <td style="vertical-align: top;">Log options from the TCP packet header.</td> </tr> <tr> <td style="vertical-align: top;">ip options</td> <td style="vertical-align: top;">Log options from the IP/IPv6 packet header.</td> </tr> <tr> <td style="vertical-align: top;">skuid</td> <td style="vertical-align: top;">Log the userid of the process which generated the packet.</td> </tr> <tr> <td style="vertical-align: top;">ether</td> <td style="vertical-align: top;">Decode MAC addresses and protocol.</td> </tr> <tr> <td style="vertical-align: top;">all</td> <td style="vertical-align: top;">Enable all log flags listed above.</td> </tr>
</table>

<p><b>Using log statement</b>.</p>
 <pre># log the UID which generated the packet and ip options
ip filter output log flags skuid flags ip options
# log the tcp sequence numbers and tcp options from the TCP packet
ip filter output log flags tcp sequence,options
# enable all supported log flags
ip6 filter output log flags all</pre>  <h3>REJECT STATEMENT</h3> <pre><b>reject</b> [ <b>with</b> <i>REJECT_WITH</i> ]
<i>REJECT_WITH</i> := <b>icmp</b> <i>icmp_reject_code</i> |
                 <b>icmpv6</b> <i>icmpv6_reject_code</i> |
                 <b>icmpx</b> <i>icmpx_reject_code</i> |
                 <b>tcp reset</b></pre> <p>A reject statement tries to send back an error packet in response to the matched packet and then internally issues a <b>drop</b> verdict. It’s thus a terminating statement with all consequences of the latter (see the section called “OVERALL EVALUATION OF THE RULESET” respectively the section called “VERDICT STATEMENTS”). This statement is only valid in base chains using the <b>prerouting</b>, <b>input</b>, <b>forward</b> or <b>output</b> hooks, and regular chains which are only called from those chains.</p>
<p><b>Table 63. Keywords may be used to reject when specifying the ICMP code</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Value</b></td> </tr> <tr> <td style="vertical-align: top;">net-unreachable</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">host-unreachable</td> <td style="vertical-align: top;">1</td> </tr> <tr> <td style="vertical-align: top;">prot-unreachable</td> <td style="vertical-align: top;">2</td> </tr> <tr> <td style="vertical-align: top;">port-unreachable</td> <td style="vertical-align: top;">3</td> </tr> <tr> <td style="vertical-align: top;">frag-needed</td> <td style="vertical-align: top;">4</td> </tr> <tr> <td style="vertical-align: top;">net-prohibited</td> <td style="vertical-align: top;">9</td> </tr> <tr> <td style="vertical-align: top;">host-prohibited</td> <td style="vertical-align: top;">10</td> </tr> <tr> <td style="vertical-align: top;">admin-prohibited</td> <td style="vertical-align: top;">13</td> </tr>
</table>

<p><b>Table 64. keywords may be used to reject when specifying the ICMPv6 code</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Value</b></td> </tr> <tr> <td style="vertical-align: top;">no-route</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">admin-prohibited</td> <td style="vertical-align: top;">1</td> </tr> <tr> <td style="vertical-align: top;">addr-unreachable</td> <td style="vertical-align: top;">3</td> </tr> <tr> <td style="vertical-align: top;">port-unreachable</td> <td style="vertical-align: top;">4</td> </tr> <tr> <td style="vertical-align: top;">policy-fail</td> <td style="vertical-align: top;">5</td> </tr> <tr> <td style="vertical-align: top;">reject-route</td> <td style="vertical-align: top;">6</td> </tr>
</table>

<p>The ICMPvX Code type abstraction is a set of values which overlap between ICMP and ICMPv6 Code types to be used from the inet family.</p>
<p><b>Table 65. keywords may be used when specifying the ICMPvX code</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Value</b></td> </tr> <tr> <td style="vertical-align: top;">no-route</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">port-unreachable</td> <td style="vertical-align: top;">1</td> </tr> <tr> <td style="vertical-align: top;">host-unreachable</td> <td style="vertical-align: top;">2</td> </tr> <tr> <td style="vertical-align: top;">admin-prohibited</td> <td style="vertical-align: top;">3</td> </tr>
</table>

<p>The common default ICMP code to reject is <b>port-unreachable</b>.</p>
<p>Note that in bridge family, reject statement is only allowed in base chains which hook into input or prerouting.</p> <h3>COUNTER STATEMENT</h3>
<p>A counter statement sets the hit count of packets along with the number of bytes.</p>
 <pre><b>counter</b> <b>packets</b> <i>number</i> <b>bytes</b> <i>number</i>
<b>counter</b> { <b>packets</b> <i>number</i> | <b>bytes</b> <i>number</i> }</pre> <h3>CONNTRACK STATEMENT</h3>
<p>The conntrack statement can be used to set the conntrack mark and conntrack labels.</p>
 <pre><b>ct</b> {<b>mark</b> | <b>event</b> | <b>label</b> | <b>zone</b>} <b>set</b> <i>value</i></pre> <p>The ct statement sets meta data associated with a connection. The zone id has to be assigned before a conntrack lookup takes place, i.e. this has to be done in prerouting and possibly output (if locally generated packets need to be placed in a distinct zone), with a hook priority of <b>raw</b> (-300).</p>
<p>Unlike iptables, where the helper assignment happens in the raw table, the helper needs to be assigned after a conntrack entry has been found, i.e. it will not work when used with hook priorities equal or before -200.</p>
<p><b>Table 66. Conntrack statement types</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Value</b></td> </tr> <tr> <td style="vertical-align: top;">event</td> <td style="vertical-align: top;">conntrack event bits</td> <td style="vertical-align: top;">bitmask, integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">helper</td> <td style="vertical-align: top;">name of ct helper object to assign to the connection</td> <td style="vertical-align: top;">quoted string</td> </tr> <tr> <td style="vertical-align: top;">mark</td> <td style="vertical-align: top;">Connection tracking mark</td> <td style="vertical-align: top;">mark</td> </tr> <tr> <td style="vertical-align: top;">label</td> <td style="vertical-align: top;">Connection tracking label</td> <td style="vertical-align: top;">label</td> </tr> <tr> <td style="vertical-align: top;">zone</td> <td style="vertical-align: top;">conntrack zone</td> <td style="vertical-align: top;">integer (16 bit)</td> </tr>
</table>

<p><b>save packet nfmark in conntrack</b>.</p>
 <pre>ct mark set meta mark</pre> <p><b>set zone mapped via interface</b>.</p>
 <pre>table inet raw {
  chain prerouting {
      type filter hook prerouting priority raw;
      ct zone set iif map { &quot;eth1&quot; : 1, &quot;veth1&quot; : 2 }
  }
  chain output {
      type filter hook output priority raw;
      ct zone set oif map { &quot;eth1&quot; : 1, &quot;veth1&quot; : 2 }
  }
}</pre> <p><b>restrict events reported by ctnetlink</b>.</p>
 <pre>ct event set new,related,destroy</pre>  <h3>NOTRACK STATEMENT</h3>
<p>The notrack statement allows one to disable connection tracking for certain packets.</p>
 <pre><b>notrack</b></pre> <p>Note that for this statement to be effective, it has to be applied to packets before a conntrack lookup happens. Therefore, it needs to sit in a chain with either prerouting or output hook and a hook priority of -300 (<b>raw</b>) or less.</p>
<p>See SYNPROXY STATEMENT for an example usage.</p> <h3>META STATEMENT</h3>
<p>A meta statement sets the value of a meta expression. The existing meta fields are: priority, mark, pkttype, nftrace.</p>
 <pre><b>meta</b> {<b>mark</b> | <b>priority</b> | <b>pkttype</b> | <b>nftrace</b> | <b>broute</b>} <b>set</b> <i>value</i></pre> <p>A meta statement sets meta data associated with a packet.</p>
<p><b>Table 67. Meta statement types</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Keyword</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Value</b></td> </tr> <tr> <td style="vertical-align: top;">priority</td> <td style="vertical-align: top;">TC packet priority</td> <td style="vertical-align: top;">tc_handle</td> </tr> <tr> <td style="vertical-align: top;">mark</td> <td style="vertical-align: top;">Packet mark</td> <td style="vertical-align: top;">mark</td> </tr> <tr> <td style="vertical-align: top;">pkttype</td> <td style="vertical-align: top;">packet type</td> <td style="vertical-align: top;">pkt_type</td> </tr> <tr> <td style="vertical-align: top;">nftrace</td> <td style="vertical-align: top;">ruleset packet tracing on/off. Use <b>monitor trace</b> command to watch traces</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">broute</td> <td style="vertical-align: top;">broute on/off. packets are routed instead of being bridged</td> <td style="vertical-align: top;">0, 1</td> </tr>
</table>
 <h3>LIMIT STATEMENT</h3> <pre><b>limit rate</b> [<b>over</b>] <i>packet_number</i> <b>/</b> <i>TIME_UNIT</i> [<b>burst</b> <i>packet_number</i> <b>packets</b>]
<b>limit rate</b> [<b>over</b>] <i>byte_number</i> <i>BYTE_UNIT</i> <b>/</b> <i>TIME_UNIT</i> [<b>burst</b> <i>byte_number</i> <i>BYTE_UNIT</i>]
<i>TIME_UNIT</i> := <b>second</b> | <b>minute</b> | <b>hour</b> | <b>day</b>
<i>BYTE_UNIT</i> := <b>bytes</b> | <b>kbytes</b> | <b>mbytes</b></pre> <p>A limit statement matches at a limited rate using a token bucket filter. A rule using this statement will match until this limit is reached. It can be used in combination with the log statement to give limited logging. The optional <b>over</b> keyword makes it match over the specified rate.</p>
<p>The <b>burst</b> value influences the bucket size, i.e. jitter tolerance. With packet-based <b>limit</b>, the bucket holds exactly <b>burst</b> packets, by default five. If you specify packet <b>burst</b>, it must be a non-zero value. With byte-based <b>limit</b>, the bucket’s minimum size is the given rate’s byte value and the <b>burst</b> value adds to that, by default zero bytes.</p>
<p><b>Table 68. limit statement values</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Value</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">packet_number</td> <td style="vertical-align: top;">Number of packets</td> <td style="vertical-align: top;">unsigned integer (32 bit)</td> </tr> <tr> <td style="vertical-align: top;">byte_number</td> <td style="vertical-align: top;">Number of bytes</td> <td style="vertical-align: top;">unsigned integer (32 bit)</td> </tr>
</table>
 <h3>NAT STATEMENTS</h3> <pre><b>snat</b> [[<b>ip</b> | <b>ip6</b>] [ <b>prefix</b> ] <b>to</b>] <i>TARGET_SPEC</i> [<i>FLAGS</i>]
<b>dnat</b> [[<b>ip</b> | <b>ip6</b>] [ <b>prefix</b> ] <b>to</b>] <i>TARGET_SPEC</i> [<i>FLAGS</i>]
<b>masquerade</b> [<b>to :</b><i>PORT_SPEC</i>] [<i>FLAGS</i>]
<b>redirect</b> [<b>to :</b><i>PORT_SPEC</i>] [<i>FLAGS</i>]
<i>TARGET_SPEC</i> := <i>ADDR_SPEC</i> | [<i>ADDR_SPEC</i>] <b>:</b><i>PORT_SPEC</i>
<i>ADDR_SPEC</i> := <i>address</i> | <i>address</i> <b>-</b> <i>address</i>
<i>PORT_SPEC</i> := <i>port</i> | <i>port</i> <b>-</b> <i>port</i>
<i>FLAGS</i>  := <i>FLAG</i> [<b>,</b> <i>FLAGS</i>]
<i>FLAG</i>  := <b>persistent</b> | <b>random</b> | <b>fully-random</b></pre> <p>The nat statements are only valid from nat chain types.</p>
<p>The <b>snat</b> and <b>masquerade</b> statements specify that the source address/port of the packet should be modified. While <b>snat</b> is only valid in the postrouting and input chains, <b>masquerade</b> makes sense only in postrouting. The dnat and redirect statements are only valid in the prerouting and output chains, they specify that the destination address/port of the packet should be modified. You can use non-base chains which are called from base chains of nat chain type too. All future packets in this connection will also be mangled, and rules should cease being examined.</p>
<p>The <b>masquerade</b> statement is a special form of snat which always uses the outgoing interface’s IP address to translate to. It is particularly useful on gateways with dynamic (public) IP addresses.</p>
<p>The <b>redirect</b> statement is a special form of dnat which always translates the destination address to the local host’s one. It comes in handy to intercept traffic passing a router and feeding it to a locally running daemon, e.g. when building a transparent proxy or application-layer gateway.</p>
<p>For <i>TARGET_SPEC</i>, one may specify addresses, ports, or both. If no address or no port is specified, the respective packet header field remains unchanged.</p>
<p>When used in the inet family (available with kernel 5.2), the dnat and snat statements require the use of the ip and ip6 keyword in case an address is provided, see the examples below.</p>
<p>Before kernel 4.18 nat statements require both prerouting and postrouting base chains to be present since otherwise packets on the return path won’t be seen by netfilter and therefore no reverse translation will take place.</p>
<p>The optional <b>prefix</b> keyword allows one to map <b>n</b> source addresses to <b>n</b> destination addresses. See <i>Advanced NAT examples</i> below.</p>
<p>If the <i>address</i> for <b>dnat</b> is an IPv4 loopback address (i.e. 127.0.0.0/8) the &quot;net.ipv4.conf.*.route_localnet&quot; sysctl for the input interface needs to be set to 1. Otherwise packets will be dropped by the routing code as &quot;martians&quot;.</p>
<p><b>Table 69. NAT statement values</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Expression</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">address</td> <td style="vertical-align: top;">Specifies that the source/destination address of the packet should be modified. You may specify a mapping to relate a list of tuples composed of arbitrary expression key with address value.</td> <td style="vertical-align: top;">ipv4_addr, ipv6_addr, e.g. abcd::1234, or you can use a mapping, e.g. meta mark map { 10 : 192.168.1.2, 20 : 192.168.1.3 }</td> </tr> <tr> <td style="vertical-align: top;">port</td> <td style="vertical-align: top;">Specifies that the source/destination port of the packet should be modified.</td> <td style="vertical-align: top;">port number (16 bit)</td> </tr>
</table>

<p><b>Table 70. NAT statement flags</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Flag</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">persistent</td> <td style="vertical-align: top;">Gives a client the same source-/destination-address for each connection.</td> </tr> <tr> <td style="vertical-align: top;">random</td> <td style="vertical-align: top;">In kernel 5.0 and newer this is the same as fully-random. In earlier kernels the port mapping will be randomized using a seeded MD5 hash mix using source and destination address and destination port.</td> </tr> <tr> <td style="vertical-align: top;">fully-random</td> <td style="vertical-align: top;">If used then port mapping is generated based on a 32-bit pseudo-random algorithm.</td> </tr>
</table>

<p><b>Using NAT statements</b>.</p>
 <pre># create a suitable table/chain setup for all further examples
add table nat
add chain nat prerouting { type nat hook prerouting priority dstnat; }
add chain nat postrouting { type nat hook postrouting priority srcnat; }
# translate source addresses of all packets leaving via eth0 to address 1.2.3.4
add rule nat postrouting oif eth0 snat to 1.2.3.4
# redirect all traffic entering via eth0 to destination address 192.168.1.120
add rule nat prerouting iif eth0 dnat to 192.168.1.120
# translate source addresses of all packets leaving via eth0 to whatever
# locally generated packets would use as source to reach the same destination
add rule nat postrouting oif eth0 masquerade
# redirect incoming TCP traffic for port 22 to port 2222
add rule nat prerouting tcp dport 22 redirect to :2222
# inet family:
# handle ip dnat:
add rule inet nat prerouting dnat ip to 10.0.2.99
# handle ip6 dnat:
add rule inet nat prerouting dnat ip6 to fe80::dead
# this masquerades both ipv4 and ipv6:
add rule inet nat postrouting meta oif ppp0 masquerade</pre> <p><b>Advanced NAT examples</b>.</p>
 <pre># map prefixes in one network to that of another, e.g. 10.141.11.4 is mangled to 192.168.2.4,
# 10.141.11.5 is mangled to 192.168.2.5 and so on.
add rule nat postrouting snat ip prefix to ip saddr map { 10.141.11.0/24 : 192.168.2.0/24 }
# map a source address, source port combination to a pool of destination addresses and ports:
add rule nat postrouting dnat to ip saddr . tcp dport map { 192.168.1.2 . 80 : 10.141.10.2-10.141.10.5 . 8888-8999 }
# The above example generates the following NAT expression:
#
# [ nat dnat ip addr_min reg 1 addr_max reg 10 proto_min reg 9 proto_max reg 11 ]
#
# which expects to obtain the following tuple:
# IP address (min), source port (min), IP address (max), source port (max)
# to be obtained from the map. The given addresses and ports are inclusive.
# This also works with named maps and in combination with both concatenations and ranges:
table ip nat {
        map ipportmap {
                typeof ip saddr : interval ip daddr . tcp dport
                flags interval
                elements = { 192.168.1.2 : 10.141.10.1-10.141.10.3 . 8888-8999, 192.168.2.0/24 : 10.141.11.5-10.141.11.20 . 8888-8999 }
        }
        chain prerouting {
                type nat hook prerouting priority dstnat; policy accept;
                ip protocol tcp dnat ip to ip saddr map @ipportmap
        }
}
@ipportmap maps network prefixes to a range of hosts and ports.
The new destination is taken from the range provided by the map element.
Same for the destination port.
Note the use of the &quot;interval&quot; keyword in the typeof description.
This is required so nftables knows that it has to ask for twice the
amount of storage for each key-value pair in the map.
&quot;: ipv4_addr . inet_service&quot; would allow associating one address and one port
with each key.  But for this case, for each key, two addresses and two ports
(The minimum and maximum values for both) have to be stored.</pre>  <h3>TPROXY STATEMENT</h3>
<p>Tproxy redirects the packet to a local socket without changing the packet header in any way. If any of the arguments is missing the data of the incoming packet is used as parameter. Tproxy matching requires another rule that ensures the presence of transport protocol header is specified.</p>
 <pre><b>tproxy to</b> <i>address</i><b>:</b><i>port</i>
<b>tproxy to</b> {<i>address</i> | <b>:</b><i>port</i>}</pre> <p>This syntax can be used in <b>ip/ip6</b> tables where network layer protocol is obvious. Either IP address or port can be specified, but at least one of them is necessary.</p>
 <pre><b>tproxy</b> {<b>ip</b> | <b>ip6</b>} <b>to</b> <i>address</i>[<b>:</b><i>port</i>]
<b>tproxy to :</b><i>port</i></pre> <p>This syntax can be used in <b>inet</b> tables. The <b>ip/ip6</b> parameter defines the family the rule will match. The <b>address</b> parameter must be of this family. When only <b>port</b> is defined, the address family should not be specified. In this case the rule will match for both families.</p>
<p><b>Table 71. tproxy attributes</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">address</td> <td style="vertical-align: top;">IP address the listening socket with IP_TRANSPARENT option is bound to.</td> </tr> <tr> <td style="vertical-align: top;">port</td> <td style="vertical-align: top;">Port the listening socket with IP_TRANSPARENT option is bound to.</td> </tr>
</table>

<p><b>Example ruleset for tproxy statement</b>.</p>
 <pre>table ip x {
    chain y {
        type filter hook prerouting priority mangle; policy accept;
        tcp dport ntp tproxy to 1.1.1.1 accept
        udp dport ssh tproxy to :2222 accept
    }
}
table ip6 x {
    chain y {
       type filter hook prerouting priority mangle; policy accept;
       tcp dport ntp tproxy to [dead::beef] accept
       udp dport ssh tproxy to :2222 accept
    }
}
table inet x {
    chain y {
        type filter hook prerouting priority mangle; policy accept;
        tcp dport 321 tproxy to :22 accept
        tcp dport 99 tproxy ip to 1.1.1.1:999 accept
        udp dport 155 tproxy ip6 to [dead::beef]:smux accept
    }
}</pre> <p>Note that the tproxy statement is non-terminal to allow post-processing of packets. This allows packets to be logged for debugging as well as updating the mark to ensure that packets are delivered locally through policy routing rules.</p>
<p><b>Example ruleset for tproxy statement with logging and meta mark</b>.</p>
 <pre>table inet x {
    chain y {
        type filter hook prerouting priority mangle; policy accept;
        udp dport 9999 goto {
            tproxy to :1234 log prefix &quot;packet tproxied: &quot; meta mark set 1 accept
            log prefix &quot;no socket on port 1234 or not transparent?: &quot; drop
        }
    }
}</pre> <p>As packet headers are unchanged, packets might be forwarded instead of delivered locally. As mentioned above, this can be avoided by adding policy routing rules and the packet mark.</p>
<p><b>Example policy routing rules for local redirection</b>.</p>
 <pre>ip rule add fwmark 1 lookup 100
ip route add local 0.0.0.0/0 dev lo table 100</pre> <p>This is a change in behavior compared to the legacy iptables TPROXY target which is terminal. To terminate the packet processing after the tproxy statement, remember to issue a verdict as in the example above.</p> <h3>SYNPROXY STATEMENT</h3>
<p>This statement will process TCP three-way-handshake parallel in netfilter context to protect either local or backend system. This statement requires connection tracking because sequence numbers need to be translated.</p>
 <pre><b>synproxy</b> [<b>mss</b> <i>mss_value</i>] [<b>wscale</b> <i>wscale_value</i>] [<i>SYNPROXY_FLAGS</i>]</pre> <p><b>Table 72. synproxy statement attributes</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Name</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">mss</td> <td style="vertical-align: top;">Maximum segment size announced to clients. This must match the backend.</td> </tr> <tr> <td style="vertical-align: top;">wscale</td> <td style="vertical-align: top;">Window scale announced to clients. This must match the backend.</td> </tr>
</table>

<p><b>Table 73. synproxy statement flags</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Flag</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">sack-perm</td> <td style="vertical-align: top;">Pass client selective acknowledgement option to backend (will be disabled if not present).</td> </tr> <tr> <td style="vertical-align: top;">timestamp</td> <td style="vertical-align: top;">Pass client timestamp option to backend (will be disabled if not present, also needed for selective acknowledgement and window scaling).</td> </tr>
</table>

<p><b>Example ruleset for synproxy statement</b>.</p>
 <pre>Determine tcp options used by backend, from an external system
              tcpdump -pni eth0 -c 1 'tcp[tcpflags] == (tcp-syn|tcp-ack) &amp;&amp; port 80' &amp;
              telnet 192.0.2.42 80
              18:57:24.693307 IP 192.0.2.42.80 &gt; 192.0.2.43.48757:
                  Flags [S.], seq 360414582, ack 788841994, win 14480,
                  options [mss 1460,sackOK,
                  TS val 1409056151 ecr 9690221,
                  nop,wscale 9],
                  length 0
Switch tcp_loose mode off, so conntrack will mark out-of-flow packets as state INVALID.
              echo 0 &gt; /proc/sys/net/netfilter/nf_conntrack_tcp_loose
Make SYN packets untracked.
        table ip x {
                chain y {
                        type filter hook prerouting priority raw; policy accept;
                        tcp flags syn notrack
                }
        }
Catch UNTRACKED (SYN  packets) and INVALID (3WHS ACK packets) states and send
them to SYNPROXY. This rule will respond to SYN packets with SYN+ACK
syncookies, create ESTABLISHED for valid client response (3WHS ACK packets) and
drop incorrect cookies. Flags combinations not expected during  3WHS will not
match and continue (e.g. SYN+FIN, SYN+ACK). Finally, drop invalid packets, this
will be out-of-flow packets that were not matched by SYNPROXY.
    table ip x {
            chain z {
                    type filter hook input priority filter; policy accept;
                    ct state invalid, untracked synproxy mss 1460 wscale 9 timestamp sack-perm
                    ct state invalid drop
            }
    }</pre>  <h3>FLOW STATEMENT</h3>
<p>A flow statement allows us to select what flows you want to accelerate forwarding through layer 3 network stack bypass. You have to specify the flowtable name where you want to offload this flow.</p>
<p><b>flow add @</b><i>flowtable</i></p> <h3>QUEUE STATEMENT</h3>
<p>This statement passes the packet to userspace using the nfnetlink_queue handler. The packet is put into the queue identified by its 16-bit queue number. Userspace can inspect and optionally modify the packet if desired. Userspace must provide a drop or accept verdict. In case of accept, processing resumes with the next base chain hook, not the rule following the queue verdict. See libnetfilter_queue documentation for details.</p>
 <pre><b>queue</b> [<b>flags</b> <i>QUEUE_FLAGS</i>] [<b>to</b> <i>queue_number</i>]
<b>queue</b> [<b>flags</b> <i>QUEUE_FLAGS</i>] [<b>to</b> <i>queue_number_from</i> - <i>queue_number_to</i>]
<b>queue</b> [<b>flags</b> <i>QUEUE_FLAGS</i>] [<b>to</b> <i>QUEUE_EXPRESSION</i> ]
<i>QUEUE_FLAGS</i> := <i>QUEUE_FLAG</i> [<b>,</b> <i>QUEUE_FLAGS</i>]
<i>QUEUE_FLAG</i>  := <b>bypass</b> | <b>fanout</b>
<i>QUEUE_EXPRESSION</i> := <b>numgen</b> | <b>hash</b> | <b>symhash</b> | <b>MAP STATEMENT</b></pre> <p>QUEUE_EXPRESSION can be used to compute a queue number at run-time with the hash or numgen expressions. It also allows one to use the map statement to assign fixed queue numbers based on external inputs such as the source ip address or interface names.</p>
<p><b>Table 74. queue statement values</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Value</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">queue_number</td> <td style="vertical-align: top;">Sets queue number, default is 0.</td> <td style="vertical-align: top;">unsigned integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">queue_number_from</td> <td style="vertical-align: top;">Sets initial queue in the range, if fanout is used.</td> <td style="vertical-align: top;">unsigned integer (16 bit)</td> </tr> <tr> <td style="vertical-align: top;">queue_number_to</td> <td style="vertical-align: top;">Sets closing queue in the range, if fanout is used.</td> <td style="vertical-align: top;">unsigned integer (16 bit)</td> </tr>
</table>

<p><b>Table 75. queue statement flags</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Flag</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">bypass</td> <td style="vertical-align: top;">Let packets go through if userspace application cannot back off. Before using this flag, read libnetfilter_queue documentation for performance tuning recommendations.</td> </tr> <tr> <td style="vertical-align: top;">fanout</td> <td style="vertical-align: top;">Distribute packets between several queues.</td> </tr>
</table>
 <h3>DUP STATEMENT</h3>
<p>The dup statement is used to duplicate a packet and send the copy to a different destination.</p>
 <pre><b>dup to</b> <i>device</i>
<b>dup to</b> <i>address</i> <b>device</b> <i>device</i></pre> <p><b>Table 76. Dup statement values</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Expression</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Type</b></td> </tr> <tr> <td style="vertical-align: top;">address</td> <td style="vertical-align: top;">Specifies that the copy of the packet should be sent to a new gateway.</td> <td style="vertical-align: top;">ipv4_addr, ipv6_addr, e.g. abcd::1234, or you can use a mapping, e.g. ip saddr map { 192.168.1.2 : 10.1.1.1 }</td> </tr> <tr> <td style="vertical-align: top;">device</td> <td style="vertical-align: top;">Specifies that the copy should be transmitted via device.</td> <td style="vertical-align: top;">string</td> </tr>
</table>

<p><b>Using the dup statement</b>.</p>
 <pre># send to machine with ip address 10.2.3.4 on eth0
ip filter forward dup to 10.2.3.4 device &quot;eth0&quot;
# copy raw frame to another interface
netdev ingress dup to &quot;eth0&quot;
dup to &quot;eth0&quot;
# combine with map dst addr to gateways
dup to ip daddr map { 192.168.7.1 : &quot;eth0&quot;, 192.168.7.2 : &quot;eth1&quot; }</pre>  <h3>FWD STATEMENT</h3>
<p>The fwd statement is used to redirect a raw packet to another interface. It is only available in the netdev family ingress and egress hooks. It is similar to the dup statement except that no copy is made.</p>
<p>You can also specify the address of the next hop and the device to forward the packet to. This updates the source and destination MAC address of the packet by transmitting it through the neighboring layer. This also decrements the ttl field of the IP packet. This provides a way to effectively bypass the classical forwarding path, thus skipping the fib (forwarding information base) lookup.</p>
 <pre><b>fwd to</b> <i>device</i>
<b>fwd</b> [<b>ip</b> | <b>ip6</b>] <b>to</b> <i>address</i> <b>device</b> <i>device</i></pre> <p><b>Using the fwd statement</b>.</p>
 <pre># redirect raw packet to device
netdev ingress fwd to &quot;eth0&quot;
# forward packet to next hop 192.168.200.1 via eth0 device
netdev ingress ether saddr set fwd ip to 192.168.200.1 device &quot;eth0&quot;</pre>  <h3>SET STATEMENT</h3>
<p>The set statement is used to dynamically add or update elements in a set from the packet path. The set setname must already exist in the given table and must have been created with one or both of the dynamic and the timeout flags. The dynamic flag is required if the set statement expression includes a stateful object. The timeout flag is implied if the set is created with a timeout, and is required if the set statement updates elements, rather than adding them. Furthermore, these sets should specify both a maximum set size (to prevent memory exhaustion), and their elements should have a timeout (so their number will not grow indefinitely) either from the set definition or from the statement that adds or updates them. The set statement can be used to e.g. create dynamic blacklists.</p>
<p>Dynamic updates are also supported with maps. In this case, the <b>add</b> or <b>update</b> rule needs to provide both the key and the data element (value), separated via <i>:</i>.</p>
 <pre>{<b>add</b> | <b>update</b>} <b>@</b><i>setname</i> <b>{</b> <i>expression</i> [<b>timeout</b> <i>timeout</i>] [<b>comment</b> <i>string</i>] <b>}</b></pre> <p><b>Example for simple blacklist</b>.</p>
 <pre># declare a set, bound to table &quot;filter&quot;, in family &quot;ip&quot;.
# Timeout and size are mandatory because we will add elements from packet path.
# Entries will timeout after one minute, after which they might be
# re-added if limit condition persists.
nft add set ip filter blackhole \
    &quot;{ type ipv4_addr; flags dynamic; timeout 1m; size 65536; }&quot;
# declare a set to store the limit per saddr.
# This must be separate from blackhole since the timeout is different
nft add set ip filter flood \
    &quot;{ type ipv4_addr; flags dynamic; timeout 10s; size 128000; }&quot;
# whitelist internal interface.
nft add rule ip filter input meta iifname &quot;internal&quot; accept
# drop packets coming from blacklisted ip addresses.
nft add rule ip filter input ip saddr @blackhole counter drop
# add source ip addresses to the blacklist if more than 10 tcp connection
# requests occurred per second and ip address.
nft add rule ip filter input tcp flags syn tcp dport ssh \
    add @flood { ip saddr limit rate over 10/second } \
    add @blackhole { ip saddr } \
    drop
# inspect state of the sets.
nft list set ip filter flood
nft list set ip filter blackhole
# manually add two addresses to the blackhole.
nft add element filter blackhole { 10.2.3.4, 10.23.1.42 }</pre>  <h3>MAP STATEMENT</h3>
<p>The map statement is used to lookup data based on some specific input key.</p>
 <pre><i>expression</i> <b>map</b> <b>{</b> <i>MAP_ELEMENTS</i> <b>}</b>
<i>MAP_ELEMENTS</i> := <i>MAP_ELEMENT</i> [<b>,</b> <i>MAP_ELEMENTS</i>]
<i>MAP_ELEMENT</i>  := <i>key</i> <b>:</b> <i>value</i></pre> <p>The <i>key</i> is a value returned by <i>expression</i>.</p>
<p><b>Using the map statement</b>.</p>
 <pre># select DNAT target based on TCP dport:
# connections to port 80 are redirected to 192.168.1.100,
# connections to port 8888 are redirected to 192.168.1.101
nft add rule ip nat prerouting dnat tcp dport map { 80 : 192.168.1.100, 8888 : 192.168.1.101 }
# source address based SNAT:
# packets from net 192.168.1.0/24 will appear as originating from 10.0.0.1,
# packets from net 192.168.2.0/24 will appear as originating from 10.0.0.2
nft add rule ip nat postrouting snat to ip saddr map { 192.168.1.0/24 : 10.0.0.1, 192.168.2.0/24 : 10.0.0.2 }</pre>  <h3>VMAP STATEMENT</h3>
<p>The verdict map (vmap) statement works analogous to the map statement, but contains verdicts as values.</p>
 <pre><i>expression</i> <b>vmap</b> <b>{</b> <i>VMAP_ELEMENTS</i> <b>}</b>
<i>VMAP_ELEMENTS</i> := <i>VMAP_ELEMENT</i> [<b>,</b> <i>VMAP_ELEMENTS</i>]
<i>VMAP_ELEMENT</i>  := <i>key</i> <b>:</b> <i>verdict</i></pre> <p><b>Using the vmap statement</b>.</p>
 <pre># jump to different chains depending on layer 4 protocol type:
nft add rule ip filter input ip protocol vmap { tcp : jump tcp-chain, udp : jump udp-chain , icmp : jump icmp-chain }</pre>  <h3>XT STATEMENT</h3>
<p>This represents an xt statement from xtables compat interface. It is a fallback if translation is not available or not complete.</p>
 <pre><b>xt</b> <i>TYPE</i> <i>NAME</i>
<i>TYPE</i> := <b>match</b> | <b>target</b> | <b>watcher</b></pre> <p>Seeing this means the ruleset (or parts of it) were created by <b>iptables-nft</b> and one should use that to manage it.</p>
<p><b>BEWARE:</b> nftables won’t restore these statements.</p> <h2>ADDITIONAL COMMANDS</h2>
<p>These are some additional commands included in nft.</p> <h3>LIST HOOKS</h3>
<p>This shows the list of functions that have been registered for the given protocol family, including functions that have been registered implicitly by kernel modules such as nf_conntrack.</p>
 <pre><b>list hooks</b> [<i>family</i>]
<b>list hooks netdev</b> [ <b>device</b> <i>DEVICE_NAME</i> ]</pre> <p><b>list hooks</b> is enough to display everything that is active on the system. Hooks in the netdev family are tied to a network device. If no device name is given, nft will query all network devices in the current network namespace. Example Usage:</p>
<p><b>List all active netfilter hooks in either the ip or ip6 stack</b>.</p>
 <pre>% nft list hooks inet
family ip {
        hook prerouting {
                -0000000400 ipv4_conntrack_defrag [nf_defrag_ipv4]
                -0000000200 ipv4_conntrack_in [nf_conntrack]
                -0000000100 nf_nat_ipv4_pre_routing [nf_nat]
        }
        hook input {
                 0000000000 chain inet filter input [nf_tables]
                +0000000100 nf_nat_ipv4_local_in [nf_nat]
[..]</pre> <p>The above shows a host that has nat, conntrack and ipv4 packet defragmentation enabled. For each hook location for the queried family a list of active hooks using the format</p>
<p><b>priority</b> <b>identifier</b> [<b>module_name</b>]</p>
<p>will be shown.</p>
<p>The <b>priority</b> value dictates the order in which the hooks are called. The list is sorted, the lowest number is run first.</p>
<p>The priority value of hooks registered by the kernel cannot be changed. For basechains registered by nftables, this value corresponds to the <b>priority</b> value specified in the base chain definition.</p>
<p>After the numerical value, information about the hook is shown. For basechains defined in nftables this includes the table family, the table name and the basechains name. For hooks coming from kernel modules, the function name is used instead.</p>
<p>If a <b>module name</b> is given, the hook was registered by the kernel module with this name. You can use <i>modinfo </i><i></i><b>module name</b> to obtain more information about the module.</p>
<p>This functionality requires a kernel built with the option CONFIG_NETFILTER_NETLINK_HOOK enabled, either as a module or builtin. The module is named <b>nfnetlink_hook</b>.</p> <h3>MONITOR</h3>
<p>The monitor command allows you to listen to Netlink events produced by the nf_tables subsystem. These are either related to creation and deletion of objects or to packets for which <b>meta nftrace</b> was enabled. When they occur, nft will print to stdout the monitored events in either JSON or native nft format.</p>
 <pre><b>monitor</b> [<b>new</b> | <b>destroy</b>] <i>MONITOR_OBJECT</i>
<b>monitor</b> <b>trace</b>
<i>MONITOR_OBJECT</i> := <b>tables</b> | <b>chains</b> | <b>sets</b> | <b>rules</b> | <b>elements</b> | <b>ruleset</b></pre> <p>To filter events related to a concrete object, use one of the keywords in <i>MONITOR_OBJECT</i>.</p>
<p>To filter events related to a concrete action, use keyword <b>new</b> or <b>destroy</b>.</p>
<p>The second form of invocation takes no further options and exclusively prints events generated for packets with <b>nftrace</b> enabled.</p>
<p>Hit ^C to finish the monitor operation.</p>
<p><b>Listen to all events, report in native nft format</b>.</p>
 <pre>% nft monitor</pre> <p><b>Listen to deleted rules, report in JSON format</b>.</p>
 <pre>% nft -j monitor destroy rules</pre> <p><b>Listen to both new and destroyed chains, in native nft format</b>.</p>
 <pre>% nft monitor chains</pre> <p><b>Listen to ruleset events such as table, chain, rule, set, counters and quotas, in native nft format</b>.</p>
 <pre>% nft monitor ruleset</pre> <p><b>Trace incoming packets from host 10.0.0.1</b>.</p>
 <pre>% nft add rule filter input ip saddr 10.0.0.1 meta nftrace set 1
% nft monitor trace</pre>  <h2>ERROR REPORTING</h2>
<p>When an error is detected, nft shows the line(s) containing the error, the position of the erroneous parts in the input stream and marks up the erroneous parts using carets (^). If the error results from the combination of two expressions or statements, the part imposing the constraints which are violated is marked using tildes (~).</p>
<p>For errors returned by the kernel, nft cannot detect which parts of the input caused the error and the entire command is marked.</p>
<p><b>Error caused by single incorrect expression</b>.</p>
 <pre>&lt;cmdline&gt;:1:19-22: Error: Interface does not exist
filter output oif eth0
                  ^^^^</pre> <p><b>Error caused by invalid combination of two expressions</b>.</p>
 <pre>&lt;cmdline&gt;:1:28-36: Error: Right hand side of relational expression (==) must be constant
filter output tcp dport == tcp dport
                        ~~ ^^^^^^^^^</pre> <p><b>Error returned by the kernel</b>.</p>
 <pre>&lt;cmdline&gt;:0:0-23: Error: Could not process rule: Operation not permitted
filter output oif wlan0
^^^^^^^^^^^^^^^^^^^^^^^</pre>  <h2>EXIT STATUS</h2>
<p>On success, nft exits with a status of 0. Unspecified errors cause it to exit with a status of 1, memory allocation errors with a status of 2, unable to open Netlink socket with 3.</p> <h2>SEE ALSO</h2> <pre>libnftables(3), libnftables-json(5), iptables(8), ip6tables(8), arptables(8), ebtables(8), ip(8), tc(8)</pre> <p>There is an official wiki at: https://wiki.nftables.org</p> <h2>AUTHORS</h2>
<p>nftables was written by Patrick McHardy and Pablo Neira Ayuso, among many other contributors from the Netfilter community.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008-2014 Patrick McHardy &lt;kaber@trash.net&gt; Copyright © 2013-2018 Pablo Neira Ayuso &lt;pablo@netfilter.org&gt;</p>
<p>nftables is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This documentation is licensed under the terms of the Creative Commons Attribution-ShareAlike 4.0 license, CC BY-SA 4.0 http://creativecommons.org/licenses/by-sa/4.0/.</p>
