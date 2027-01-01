---
title: "ng_tag(4)"
name: "ng_tag"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_tag/"
description: "ng_tag – mbuf tags manipulating netgraph node type"
---

<p><code>ng_tag</code> – mbuf tags manipulating netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_tag.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>tag</code> node type allows mbuf packet tags (see mbuf_tags(9)) to be examined, stripped or applied to data travelling through a Netgraph network. Mbuf tags are used in many parts of the FreeBSD kernel network subsystem, including the storage of VLAN tags as described in vlan(4), Mandatory Access Control (MAC) labels as described in mac(9), IPsec policy information as described in ipsec(4), and packet filter tags used by pf(4). One should also consider useful setting or checking ipfw(8) tags, which are implemented as mbuf tags, too.</p>
<p>Each node allows an arbitrary number of connections to arbitrarily named hooks. With each hook is associated a tag which will be searched in the list of all tags attached to a packet incoming to this hook, a destination hook for matching packets, a destination hook for non-matching packets, a tag which will be appended to data leaving node through this hook, and various statistics counters.</p>
<p>The list of incoming packet's tags is traversed to find a tag with specified <var>type</var> and <var>cookie</var> values. Upon match, if specified <var>tag_len</var> is non-zero, <var>tag_data</var> of tag is checked to be identical to that specified in the hook structure. Packets with matched tags are forwarded to “match” destination hook, or forwarded to “non-match” hook otherwise. Either or both destination hooks can be an empty string, or may not exist, in which case the packet is dropped.</p>
<p>Tag list of packets leaving the node is extended with a new tag specified in outgoing hook structure (it is possible to avoid appending a new tag to pass packet completely unchanged by specifying zero <var>type</var> and <var>cookie</var> values in the structure of the corresponding outgoing hook). Additionally, a tag can be stripped from incoming packet after match if <var>strip</var> flag is set. This can be used for simple tag removal or tag replacement, if combined with tag addition on outgoing matching hook. Note that new tag is appended unconditionally, without checking if such a tag is already present in the list (it is up to user to check if this is a concern).</p>
<p>New hooks are initially configured to drop all incoming packets (as all hook names are empty strings; zero values can be specified to forward all packets to non-matching hook), and to forward all outgoing packets without any tag appending.</p>
<p>Data payload of packets passing through the node is completely unchanged, all operations can affect tag list only.</p> <h2>HOOKS</h2>
<p>This node type supports any number of hooks having arbitrary names. In order to allow internal optimizations, user should never try to configure a hook with a structure pointing to hooks which do not exist yet. The safe way is to create all hooks first, then begin to configure them.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_TAG_SET_HOOKIN</code> (<code>sethookin</code>)</dt> 
<dd>This command sets tag values which will be searched in the tag list of incoming packets on a hook. The following structure must be supplied as an argument: <pre>struct ng_tag_hookin {
  char		  thisHook[NG_HOOKSIZ];     /* name of hook */
  char		  ifMatch[NG_HOOKSIZ];	    /* match dest hook */
  char		  ifNotMatch[NG_HOOKSIZ];   /* !match dest hook */
  uint8_t	  strip;		    /* strip tag if found */
  uint32_t	  tag_cookie;		    /* ABI/Module ID */
  uint16_t	  tag_id;		    /* tag ID */
  uint16_t	  tag_len;		    /* length of data */
  uint8_t	  tag_data[0];		    /* tag data */
};</pre> <p>The hook to be updated is specified in <var>thisHook</var>. Data bytes of tag corresponding to specified <var>tag_id</var> (type) and <var>tag_cookie</var> are placed in the <var>tag_data</var> array; there must be <var>tag_len</var> of them. Matching and non-matching incoming packets are delivered out the hooks named <var>ifMatch</var> and <var>ifNotMatch</var>, respectively. If <var>strip</var> flag is non-zero, then found tag is deleted from list of packet tags.</p> </dd> 
<dt><code>NGM_TAG_GET_HOOKIN</code> (<code>gethookin</code>)</dt> 
<dd>This command takes an ASCII string argument, the hook name, and returns the corresponding <var>struct ng_tag_hookin</var> as shown above.</dd> 
<dt><code>NGM_TAG_SET_HOOKOUT</code> (<code>sethookout</code>)</dt> 
<dd>This command sets tags values which will be applied to outgoing packets. The following structure must be supplied as an argument: <pre>struct ng_tag_hookout {
  char		  thisHook[NG_HOOKSIZ];     /* name of hook */
  uint32_t	  tag_cookie;		    /* ABI/Module ID */
  uint16_t	  tag_id;		    /* tag ID */
  uint16_t	  tag_len;		    /* length of data */
  uint8_t	  tag_data[0];		    /* tag data */
};</pre> <p>The hook to be updated is specified in <var>thisHook</var>. Other variables mean basically the same as in <var>struct ng_tag_hookin</var> shown above, except used for setting values in a new tag.</p> </dd> 
<dt><code>NGM_TAG_GET_HOOKOUT</code> (<code>gethookout</code>)</dt> 
<dd>This command takes an ASCII string argument, the hook name, and returns the corresponding <var>struct ng_tag_hookout</var> as shown above.</dd> 
<dt><code>NGM_TAG_GET_STATS</code> (<code>getstats</code>)</dt> 
<dd>This command takes an ASCII string argument, the hook name, and returns the statistics associated with the hook as a <var>struct ng_tag_hookstat</var>.</dd> 
<dt><code>NGM_TAG_CLR_STATS</code> (<code>clrstats</code>)</dt> 
<dd>This command takes an ASCII string argument, the hook name, and clears the statistics associated with the hook.</dd> 
<dt><code>NGM_TAG_GETCLR_STATS</code> (<code>getclrstats</code>)</dt> 
<dd>This command is identical to <code>NGM_TAG_GET_STATS</code>, except that the statistics are also atomically cleared.</dd>
</dl>
<p><i>Note:</i> statistics counters as well as three statistics messages above work only if code was compiled with the <code>NG_TAG_DEBUG</code> option. The reason for this is that statistics is rarely used in practice, but still consumes CPU cycles for every packet. Moreover, it is even not accurate on SMP systems due to lack of synchronization between threads, as this is very expensive.</p> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>EXAMPLES</h2>
<p>It is possible to do a simple L7 filtering by using ipfw(8) tags in conjunction with ng_bpf(4) traffic analyzer. Example below explains how to filter DirectConnect P2P network data traffic, which cannot be done by usual means as it uses random ports. It is known that such data connection always contains a TCP packet with 6-byte payload string &quot;$Send|&quot;. So ipfw's <code>netgraph</code> action will be used to divert all TCP packets to an ng_bpf(4) node which will check for the specified string and return non-matching packets to ipfw(8). Matching packets are passed to <code>ng_tag</code> node, which will set a tag and pass them back to ng_bpf(4) node on a hook programmed to accept all packets and pass them back to ipfw(8). A script provided in ng_bpf(4) manual page will be used for programming node. Note that packets diverted from ipfw(8) to Netgraph have no link-level header, so offsets in tcpdump(1) expressions must be altered accordingly. Thus, there will be expression “<code>ether[40:2]=0x244c &amp;&amp; ether[42:4]=0x6f636b20</code>” on incoming hook and empty expression to match all packets from <code>ng_tag</code>.</p>
<p>So, this is ngctl(8) script for nodes creating and naming for easier access:</p> <pre>/usr/sbin/ngctl -f- &lt;&lt;-SEQ
	mkpeer ipfw: bpf 41 ipfw
	name ipfw:41 dcbpf
	mkpeer dcbpf: tag matched th1
	name dcbpf:matched ngdc
SEQ</pre> <p>Now “<code>ngdc</code>” node (which is of type <code>ng_tag</code>) must be programmed to echo all packets received on the “<code>th1</code>” hook back, with the ipfw(8) tag 412 attached. <code>MTAG_IPFW</code> value for <var>tag_cookie</var> was taken from file <code>&lt;netinet/ip_fw.h&gt;</code> and value for <var>tag_id</var> is tag number (412), with zero tag length:</p> <pre>ngctl msg ngdc: sethookin { thisHook=\&quot;th1\&quot; ifNotMatch=\&quot;th1\&quot; }
ngctl msg ngdc: sethookout { thisHook=\&quot;th1\&quot; \
  tag_cookie=1148380143 \
  tag_id=412 }</pre> <p>Do not forget to program ng_bpf(4) “<code>ipfw</code>” hook with the above expression (see ng_bpf(4) for script doing this) and “<code>matched</code>” hook with an empty expression:</p> <pre>ngctl msg dcbpf: setprogram { thisHook=\&quot;matched\&quot; ifMatch=\&quot;ipfw\&quot; \
  bpf_prog_len=1 bpf_prog=[ { code=6 k=8192 } ] }</pre> <p>After finishing with netgraph(4) nodes, ipfw(8) rules must be added to enable packet flow:</p> <pre>ipfw add 100 netgraph 41 tcp from any to any iplen 46
ipfw add 110 reset tcp from any to any tagged 412</pre> <p>Note: one should ensure that packets are returned to ipfw after processing inside netgraph(4), by setting appropriate <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable:</p> <pre>sysctl net.inet.ip.fw.one_pass=0</pre> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_bpf(4), ng_ipfw(4), ipfw(8), ngctl(8), mbuf_tags(9)</p> <h2>HISTORY</h2>
<p>The <code>ng_tag</code> node type was implemented in FreeBSD 6.2.</p> <h2>AUTHORS</h2>
<p>Vadim Goncharov &lt;<a href="mailto:vadimnuclight@tpu.ru">vadimnuclight@tpu.ru</a>&gt;</p> <h2>BUGS</h2>
<p>For manipulating any tags with data payload (that is, all tags with non-zero <var>tag_len</var>) one should care about non-portable machine-dependent representation of tags on the low level as byte stream. Perhaps this should be done by another program rather than manually.</p>
