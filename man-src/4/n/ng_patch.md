---
title: "ng_patch(4)"
name: "ng_patch"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_patch/"
description: "ng_patch – trivial mbuf data modifying netgraph node type"
---

<p><code>ng_patch</code> – trivial mbuf data modifying netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_patch.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>patch</code> node performs data modification of packets passing through it. Modifications are restricted to a subset of C language operations on unsigned integers of 8, 16, 32 or 64 bit size. These are: set to new value (=), addition (+=), subtraction (-=), multiplication (*=), division (/=), negation (= -), bitwise AND (&amp;=), bitwise OR (|=), bitwise eXclusive OR (^=), shift left (&lt;&lt;=), shift right (&gt;&gt;=). A negation operation is the one exception: integer is treated as signed and second operand (the <var>value</var>) is not used. If there is more than one modification operation, they are applied to packets sequentially in the order they were specified by the user. The data payload of a packet is viewed as an array of bytes, with a zero offset corresponding to the very first byte of packet headers, and the <var>length</var> bytes beginning from <var>offset</var> as a single integer in network byte order. An additional offset can be optionally requested at configuration time to account for packet type.</p> <h2>HOOKS</h2>
<p>This node type has two hooks:</p>
<dl> 
<dt><var>in</var></dt> 
<dd>Packets received on this hook are modified according to rules specified in the configuration and then forwarded to the <var>out</var> hook, if it exists. Otherwise they are reflected back to the <var>in</var> hook.</dd> 
<dt><var>out</var></dt> 
<dd>Packets received on this hook are forwarded to the <var>in</var> hook without any changes.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_PATCH_SETDLT</code> (<code>setdlt</code>)</dt> 
<dd>Sets the data link type on the <var>in</var> hook (to help calculate relative offset). Currently, supported types are <code>DLT_RAW</code> (raw IP datagrams , no offset applied, the default) and <code>DLT_EN10MB</code> (Ethernet). DLT_ definitions can be found in <code>&lt;net/bpf.h&gt;</code>. If you want to work on the link layer header you must use no additional offset by specifying <code>DLT_RAW</code>. If <code>EN10MB</code> is specified, then the optional additional offset will take into account the Ethernet header and a QinQ header if present.</dd> 
<dt><code>NGM_PATCH_GETDLT</code> (<code>getdlt</code>)</dt> 
<dd>This control message returns the data link type of the <var>in</var> hook.</dd> 
<dt><code>NGM_PATCH_SETCONFIG</code> (<code>setconfig</code>)</dt> 
<dd>This command sets the sequence of modify operations that will be applied to incoming data on a hook. The following <var>struct ng_patch_config</var> must be supplied as an argument: <pre>struct ng_patch_op {
	uint32_t	offset;
	uint16_t	length; /* 1,2,4 or 8 bytes */
	uint16_t	mode;
	uint64_t	value;
};
/* Patching modes */
#define NG_PATCH_MODE_SET	1
#define NG_PATCH_MODE_ADD	2
#define NG_PATCH_MODE_SUB	3
#define NG_PATCH_MODE_MUL	4
#define NG_PATCH_MODE_DIV	5
#define NG_PATCH_MODE_NEG	6
#define NG_PATCH_MODE_AND	7
#define NG_PATCH_MODE_OR	8
#define NG_PATCH_MODE_XOR	9
#define NG_PATCH_MODE_SHL	10
#define NG_PATCH_MODE_SHR	11

struct ng_patch_config {
	uint32_t	count;
	uint32_t	csum_flags;
	uint32_t	relative_offset;
	struct ng_patch_op ops[];
};</pre> <p>The <var>csum_flags</var> can be set to any combination of CSUM_IP, CSUM_TCP, CSUM_SCTP and CSUM_UDP (other values are ignored) for instructing the IP stack to recalculate the corresponding checksum before transmitting packet on output interface. The <code>ng_patch</code> node does not do any checksum correction by itself.</p> </dd> 
<dt><code>NGM_PATCH_GETCONFIG</code> (<code>getconfig</code>)</dt> 
<dd>This control message returns the current set of modify operations, in the form of a <var>struct ng_patch_config</var>.</dd> 
<dt><code>NGM_PATCH_GET_STATS</code> (<code>getstats</code>)</dt> 
<dd>Returns the node's statistics as a <var>struct ng_patch_stats</var>.</dd> 
<dt><code>NGM_PATCH_CLR_STATS</code> (<code>clrstats</code>)</dt> 
<dd>Clears the node's statistics.</dd> 
<dt><code>NGM_PATCH_GETCLR_STATS</code> (<code>getclrstats</code>)</dt> 
<dd>This command is identical to <code>NGM_PATCH_GET_STATS</code>, except that the statistics are also atomically cleared.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>EXAMPLES</h2>
<p>This <code>ng_patch</code> node was designed to modify TTL and TOS/DSCP fields in IP packets. As an example, suppose you have two adjacent simplex links to a remote network (e.g. satellite), so that the packets expiring in between will generate unwanted ICMP-replies which have to go forth, not back. Thus you need to raise TTL of every packet entering link by 2 to ensure the TTL will not reach zero there. To achieve this you can set an ipfw(8) rule to use the <code>netgraph</code> action to inject packets which are going to the simplex link into the patch node, by using the following ngctl(8) script:</p> <pre>/usr/sbin/ngctl -f- &lt;&lt;-SEQ
	mkpeer ipfw: patch 200 in
	name ipfw:200 ttl_add
	msg ttl_add: setconfig { count=1 csum_flags=1 ops=[	\
		{ mode=2 value=3 length=1 offset=8 } ] }
SEQ
/sbin/ipfw add 150 netgraph 200 ip from any to simplex.remote.net</pre> <p>Here the “<code>ttl_add</code>” node of type <code>ng_patch</code> is configured to add (mode <code>NG_PATCH_MODE_ADD</code>) a <var>value</var> of 3 to a one-byte TTL field, which is 9th byte of IP packet header.</p>
<p>Another example would be two consecutive modifications of packet TOS field: say, you need to clear the <code>IPTOS_THROUGHPUT</code> bit and set the <code>IPTOS_MINCOST</code> bit. So you do:</p> <pre>/usr/sbin/ngctl -f- &lt;&lt;-SEQ
	mkpeer ipfw: patch 300 in
	name ipfw:300 tos_chg
	msg tos_chg: setconfig { count=2 csum_flags=1 ops=[	\
		{ mode=7 value=0xf7 length=1 offset=1 }		\
		{ mode=8 value=0x02 length=1 offset=1 } ] }
SEQ
/sbin/ipfw add 160 netgraph 300 ip from any to any not dst-port 80</pre> <p>This first does <code>NG_PATCH_MODE_AND</code> clearing the fourth bit and then <code>NG_PATCH_MODE_OR</code> setting the third bit.</p>
<p>In both examples the <var>csum_flags</var> field indicates that IP checksum (but not TCP or UDP checksum) should be recalculated before transmit.</p>
<p>Note: one should ensure that packets are returned to ipfw after processing inside netgraph(4), by setting appropriate <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable:</p> <pre>sysctl net.inet.ip.fw.one_pass=0</pre> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_ipfw(4), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_patch</code> node type was implemented in FreeBSD 8.1.</p> <h2>AUTHORS</h2>
<p>Maxim Ignatenko ⟨gelraen.ua@gmail.com⟩.</p>
<p>Relative offset code by <br/> DMitry Vagin</p>
<p>This manual page was written by <br/> Vadim Goncharov ⟨vadimnuclight@tpu.ru⟩.</p> <h2>BUGS</h2>
<p>The node blindly tries to apply every patching operation to each packet (except those which offset if greater than length of the packet), so be sure that you supply only the right packets to it (e.g. changing bytes in the ARP packets meant to be in IP header could corrupt them and make your machine unreachable from the network).</p>
<p><i>!!! WARNING !!!</i></p>
<p>The output path of the IP stack assumes correct fields and lengths in the packets - changing them by to incorrect values can cause unpredictable results including kernel panics.</p>
