---
title: "ng_nat(4)"
name: "ng_nat"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_nat/"
description: "ng_nat – NAT netgraph node type"
---

<p><code>ng_nat</code> – NAT netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_nat.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>An <code>ng_nat</code> node performs network address translation (NAT) of IPv4 packets passing through it. A <code>nat</code> node uses libalias(3) engine for packet aliasing.</p> <h2>HOOKS</h2>
<p>This node type has two hooks:</p>
<dl> 
<dt><var>out</var></dt> 
<dd>Packets received on this hook are considered outgoing and will be masqueraded to a configured address.</dd> 
<dt><var>in</var></dt> 
<dd>Packets coming on this hook are considered incoming and will be dealiased.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_NAT_SET_IPADDR</code> (<code>setaliasaddr</code>)</dt> 
<dd>Configure aliasing address for a node. After both hooks have been connected and aliasing address was configured, a node is ready for aliasing operation.</dd> 
<dt><code>NGM_NAT_SET_MODE</code> (<code>setmode</code>)</dt> 
<dd>Set node's operation mode using supplied <var>struct ng_nat_mode</var>. <pre>struct ng_nat_mode {
	uint32_t	flags;
	uint32_t	mask;
};
/* Supported flags: */
#define NG_NAT_LOG			0x01
#define NG_NAT_DENY_INCOMING		0x02
#define NG_NAT_SAME_PORTS		0x04
#define NG_NAT_UNREGISTERED_ONLY	0x10
#define NG_NAT_RESET_ON_ADDR_CHANGE	0x20
#define NG_NAT_PROXY_ONLY		0x40
#define NG_NAT_REVERSE			0x80</pre> </dd> 
<dt><code>NGM_NAT_SET_TARGET</code> (<code>settarget</code>)</dt> 
<dd>Configure target address for a node. When an incoming packet not associated with any pre-existing aliasing link arrives at the host machine, it will be sent to the specified address.</dd> 
<dt><code>NGM_NAT_REDIRECT_PORT</code> (<code>redirectport</code>)</dt> 
<dd>Redirect incoming connections arriving to given port(s) to another host and port(s). The following <var>struct ng_nat_redirect_port</var> must be supplied as argument. <pre>#define NG_NAT_DESC_LENGTH	64
struct ng_nat_redirect_port {
	struct in_addr	local_addr;
	struct in_addr	alias_addr;
	struct in_addr	remote_addr;
	uint16_t	local_port;
	uint16_t	alias_port;
	uint16_t	remote_port;
	uint8_t		proto;
	char		description[NG_NAT_DESC_LENGTH];
};</pre> <p>Redirection is assigned an unique ID which is returned as response to this message, and information about redirection added to list of static redirects which later can be retrieved by <code>NGM_NAT_LIST_REDIRECTS</code> message.</p> </dd> 
<dt><code>NGM_NAT_REDIRECT_ADDR</code> (<code>redirectaddr</code>)</dt> 
<dd>Redirect traffic for public IP address to a machine on the local network. This function is known as <i>static NAT</i>. The following <var>struct ng_nat_redirect_addr</var> must be supplied as argument. <pre>struct ng_nat_redirect_addr {
	struct in_addr	local_addr;
	struct in_addr	alias_addr;
	char		description[NG_NAT_DESC_LENGTH];
};</pre> <p>Unique ID for this redirection is returned as response to this message.</p> </dd> 
<dt><code>NGM_NAT_REDIRECT_PROTO</code> (<code>redirectproto</code>)</dt> 
<dd>Redirect incoming IP packets of protocol <var>proto</var> (see <a href="/docs/linux/man/5-protocols/">protocols</a>(5)) to a machine on the local network. The following <var>struct ng_nat_redirect_proto</var> must be supplied as argument. <pre>struct ng_nat_redirect_proto {
	struct in_addr	local_addr;
	struct in_addr	alias_addr;
	struct in_addr	remote_addr;
	uint8_t		proto;
	char		description[NG_NAT_DESC_LENGTH];
};</pre> <p>Unique ID for this redirection is returned as response to this message.</p> </dd> 
<dt><code>NGM_NAT_REDIRECT_DYNAMIC</code> (<code>redirectdynamic</code>)</dt> 
<dd>Mark redirection with specified ID as dynamic, i.e., it will serve for exactly one next connection and then will be automatically deleted from internal links table. Only fully specified links can be made dynamic. The redirection with this ID is also immediately deleted from user-visible list of static redirects (available through <code>NGM_NAT_LIST_REDIRECTS</code> message).</dd> 
<dt><code>NGM_NAT_REDIRECT_DELETE</code> (<code>redirectdelete</code>)</dt> 
<dd>Delete redirection with specified ID (currently active connections are not affected).</dd> 
<dt><code>NGM_NAT_ADD_SERVER</code> (<code>addserver</code>)</dt> 
<dd>Add another server to a pool. This is used to transparently offload network load on a single server and distribute the load across a pool of servers, also known as <i>LSNAT</i> (RFC 2391). The following <var>struct ng_nat_add_server</var> must be supplied as argument. <pre>struct ng_nat_add_server {
	uint32_t	id;
	struct in_addr	addr;
	uint16_t	port;
};</pre> <p>First, the redirection is set up by <code>NGM_NAT_REDIRECT_PORT</code> or <code>NGM_NAT_REDIRECT_ADDR</code>. Then, ID of that redirection is used in multiple <code>NGM_NAT_ADD_SERVER</code> messages to add necessary number of servers. For redirections created by <code>NGM_NAT_REDIRECT_ADDR</code>, the <var>port</var> is ignored and could have any value. Original redirection's parameters <var>local_addr</var> and <var>local_port</var> are also ignored after <code>NGM_NAT_ADD_SERVER</code> was used (they are effectively replaced by server pool).</p> </dd> 
<dt><code>NGM_NAT_LIST_REDIRECTS</code> (<code>listredirects</code>)</dt> 
<dd>Return list of configured static redirects as <var>struct ng_nat_list_redirects</var>. <pre>struct ng_nat_listrdrs_entry {
	uint32_t	id;		/* Anything except zero */
	struct in_addr	local_addr;
	struct in_addr	alias_addr;
	struct in_addr	remote_addr;
	uint16_t	local_port;
	uint16_t	alias_port;
	uint16_t	remote_port;
	uint16_t	proto;		/* Valid proto or NG_NAT_REDIRPROTO_ADDR */
	uint16_t	lsnat;		/* LSNAT servers count */
	char		description[NG_NAT_DESC_LENGTH];
};
struct ng_nat_list_redirects {
	uint32_t		total_count;
	struct ng_nat_listrdrs_entry redirects[];
};
#define NG_NAT_REDIRPROTO_ADDR	(IPPROTO_MAX + 3)</pre> <p>Entries of the <var>redirects</var> array returned in the unified format for all redirect types. Ports are meaningful only if protocol is either TCP or UDP and <i>static NAT</i> redirection (created by <code>NGM_NAT_REDIRECT_ADDR</code>) is indicated by <var>proto</var> set to <code>NG_NAT_REDIRPROTO_ADDR</code>. If <var>lsnat</var> servers counter is greater than zero, then <var>local_addr</var> and <var>local_port</var> are also meaningless.</p> </dd> 
<dt><code>NGM_NAT_PROXY_RULE</code> (<code>proxyrule</code>)</dt> 
<dd>Specify a transparent proxying rule (string must be supplied as argument). See libalias(3) for details.</dd> 
<dt><code>NGM_NAT_LIBALIAS_INFO</code> (<code>libaliasinfo</code>)</dt> 
<dd>Return internal statistics of libalias(3) instance as <var>struct ng_nat_libalias_info</var>. <pre>struct ng_nat_libalias_info {
	uint32_t	icmpLinkCount;
	uint32_t	udpLinkCount;
	uint32_t	tcpLinkCount;
	uint32_t	sctpLinkCount;
	uint32_t	pptpLinkCount;
	uint32_t	protoLinkCount;
	uint32_t	fragmentIdLinkCount;
	uint32_t	fragmentPtrLinkCount;
	uint32_t	sockCount;
};</pre> In case of <code>ng_nat</code> failed to retrieve a certain counter from its libalias instance, the corresponding field is returned as <var>UINT32_MAX</var>.</dd> 
<dt><code>NGM_NAT_SET_DLT</code> (<code>setdlt</code>)</dt> 
<dd>Sets the data link type on the <var>in</var> and <var>out</var> hooks. Currently, supported types are <code>DLT_RAW</code> (raw IP datagrams , no offset applied, the default) and <code>DLT_EN10MB</code> (Ethernet). DLT_ definitions can be found in <code>&lt;net/bpf.h&gt;</code>. If you want to work on the ipfw(8) level you must use no additional offset by specifying <code>DLT_RAW</code>. If, however, you attach <code>ng_nat</code> to a network interface directly and <code>EN10MB</code> is specified, then the extra offset will be applied to take into account link-level header. In this mode the <code>ng_nat</code> would also inspect appropriate type field in the Ethernet header and pass-through any datagrams that are not IP packets.</dd> 
<dt><code>NGM_NAT_GET_DLT</code> (<code>getdlt</code>)</dt> 
<dd>This control message returns the current data link type of the <var>in</var> and <var>out</var> hooks.</dd>
</dl>
<p>In all redirection messages <var>local_addr</var> and <var>local_port</var> mean address and port of target machine in the internal network, respectively. If <var>alias_addr</var> is zero, then default aliasing address (set by <code>NGM_NAT_SET_IPADDR</code>) is used. Connections can also be restricted to be accepted only from specific external machines by using non-zero <var>remote_addr</var> and/or <var>remote_port</var>. Each redirection assigned an ID which can be later used for redirection manipulation on individual basis (e.g., removal). This ID guaranteed to be unique until the node shuts down (it will not be reused after deletion), and is returned to user after making each new redirection or can be found in the stored list of all redirections. The <var>description</var> passed to and from node unchanged, together with ID providing a way for several entities to concurrently manipulate redirections in automated way.</p> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when both hooks are disconnected.</p> <h2>EXAMPLES</h2>
<p>In the following example, the packets are injected into a <code>nat</code> node using the ng_ipfw(4) node.</p> <pre># Create NAT node
ngctl mkpeer ipfw: nat 60 out
ngctl name ipfw:60 nat
ngctl connect ipfw: nat: 61 in
ngctl msg nat: setaliasaddr x.y.35.8

# Divert traffic into NAT node
ipfw add 300 netgraph 61 all from any to any in via fxp0
ipfw add 400 netgraph 60 all from any to any out via fxp0

# Let packets continue with after being (de)aliased
sysctl net.inet.ip.fw.one_pass=0</pre> <p>The <code>ng_nat</code> node can be inserted right after the ng_iface(4) node in the graph. In the following example, we perform masquerading on a serial line with HDLC encapsulation.</p> <pre>/usr/sbin/ngctl -f- &lt;&lt;-SEQ
	mkpeer cp0: cisco rawdata downstream
	name cp0:rawdata hdlc
	mkpeer hdlc: nat inet in
	name hdlc:inet nat
	mkpeer nat: iface out inet
	msg nat: setaliasaddr x.y.8.35
SEQ
ifconfig ng0 x.y.8.35 x.y.8.1</pre> <p>The <code>ng_nat</code> node can also be attached directly to the physical interface via ng_ether(4) node in the graph. In the following example, we perform masquerading on a Ethernet interface connected to a public network.</p> <pre>ifconfig igb0 inet x.y.8.35 netmask 0xfffff000
route add default x.y.0.1
/usr/sbin/ngctl -f- &lt;&lt;-SEQ
        mkpeer igb0: nat lower in
        name igb0:lower igb0_NAT
        connect igb0: igb0_NAT: upper out
        msg igb0_NAT: setdlt 1
        msg igb0_NAT: setaliasaddr x.y.8.35
SEQ</pre> <h2>SEE ALSO</h2>
<p>libalias(3), ng_ipfw(4), natd(8), ngctl(8), ng_ether(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_nat</code> node type was implemented in FreeBSD 6.0.</p> <h2>AUTHORS</h2>
<p>Gleb Smirnoff &lt;<a href="mailto:glebius@FreeBSD.org">glebius@FreeBSD.org</a>&gt;</p>
