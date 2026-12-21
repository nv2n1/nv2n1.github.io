---
title: "tc-pedit(8)"
name: "tc-pedit"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-pedit/"
description: "pedit – generic packet editor action"
---

<p>pedit – generic packet editor action</p> <h2>SYNOPSIS</h2>
<p>tc ... action pedit [ex] munge { RAW_OP | LAYERED_OP | EXTENDED_LAYERED_OP } [ CONTROL ]</p><p>RAW_OP := offset OFFSET { u8 | u16 | u32 } [ AT_SPEC ] CMD_SPEC</p><p>AT_SPEC := at AT offmask MASK shift SHIFT</p><p>LAYERED_OP := { ip IPHDR_FIELD | ip BEYOND_IPHDR_FIELD } CMD_SPEC</p><p>EXTENDED_LAYERED_OP := { eth ETHHDR_FIELD | ip IPHDR_FIELD | ip EX_IPHDR_FIELD | ip6 IP6HDR_FIELD | tcp TCPHDR_FIELD | udp UDPHDR_FIELD } CMD_SPEC</p><p>ETHHDR_FIELD := { src | dst | type }</p><p>IPHDR_FIELD := { src | dst | tos | dsfield | ihl | protocol | precedence | nofrag | firstfrag | ce | df }</p><p>BEYOND_IPHDR_FIELD := { dport | sport | icmp_type | icmp_code }</p><p>EX_IPHDR_FIELD := { ttl }</p><p>IP6HDR_FIELD := { src | dst | traffic_class | flow_lbl | payload_len | nexthdr | hoplimit }</p><p>TCPHDR_FIELD := { sport | dport | flags }</p><p>UDPHDR_FIELD := { sport | dport }</p><p>CMD_SPEC := { clear | invert | set VAL | add VAL | decrement | preserve } [ retain RVAL ]</p><p>CONTROL := { reclassify | pipe | drop | shot | continue | pass | goto chain CHAIN_INDEX }</p><h2>DESCRIPTION</h2>
<p>The <b>pedit</b> action can be used to change arbitrary packet data. The location of data to change can either be specified by giving an offset and size as in <i>RAW_OP</i>, or for header values by naming the header and field to edit the size is then chosen automatically based on the header field size.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>ex</b></dt> 
<dd>Use extended pedit. <i>EXTENDED_LAYERED_OP</i> and the add/decrement <i>CMD_SPEC</i> are allowed only in this mode.</dd> 
<dt><b>offset</b><i> OFFSET </i><b>{ <b>u32 </b>| <b>u16 </b>| <b>u8 </b>}</b></dt> 
<dd>Specify the offset at which to change data. <i>OFFSET</i> is a signed integer, it's base is automatically chosen (e.g. hex if prefixed by <b>0x</b> or octal if prefixed by <b>0</b>). The second argument specifies the length of data to change, that is four bytes (<b>u32</b>), two bytes (<b>u16</b>) or a single byte (<b>u8</b>).</dd> 
<dt><b>at</b><i> AT </i><b>offmask</b><i> MASK </i><b>shift</b><i> SHIFT</i></dt> 
<dd>This is an optional part of <i>RAW_OP</i> which allows one to have a variable <i>OFFSET</i> depending on packet data at offset <i>AT</i>, which is binary ANDed with <i>MASK</i> and right-shifted by <i>SHIFT</i> before adding it to <i>OFFSET</i>.</dd> 
<dt><b>eth</b><i> ETHHDR_FIELD</i></dt> 
<dd>Change an ETH header field. The supported keywords for <i>ETHHDR_FIELD</i> are:</dd>
</dl> <dl> 
<dt><b>src</b></dt> 
 
<dt><b>dst</b></dt> 
<dd>Source or destination MAC address in the standard format: XX:XX:XX:XX:XX:XX</dd> 
<dt><b>type</b></dt> 
<dd>Ether-type in numeric value</dd>
</dl> <dl> 
<dt><b>ip</b><i> IPHDR_FIELD</i></dt> 
<dd>Change an IPv4 header field. The supported keywords for <i>IPHDR_FIELD</i> are:</dd>
</dl> <dl> 
<dt><b>src</b></dt> 
 
<dt><b>dst</b></dt> 
<dd>Source or destination IP address, a four-byte value.</dd> 
<dt><b>tos</b></dt> 
 
<dt><b>dsfield</b></dt> 
 
<dt><b>precedence</b></dt> 
<dd>Type Of Service field, an eight-bit value.</dd> 
<dt><b>ihl</b></dt> 
<dd>Change the IP Header Length field, a four-bit value.</dd> 
<dt><b>protocol</b></dt> 
<dd>Next-layer Protocol field, an eight-bit value.</dd> 
<dt><b>nofrag</b></dt> 
 
<dt><b>firstfrag</b></dt> 
 
<dt><b>ce</b></dt> 
 
<dt><b>df</b></dt> 
 
<dt><b>mf</b></dt> 
<dd>Change IP header flags. Note that the value to pass to the <b>set</b> command is not just a bit value, but the full byte including the flags field. Though only the relevant bits of that value are respected, the rest ignored.</dd>
</dl> <dl> 
<dt><b>ip</b><i> BEYOND_IPHDR_FIELD</i></dt> 
<dd>Supported only for non-extended layered op. It is passed to the kernel as offsets relative to the beginning of the IP header and assumes the IP header is of minimum size (20 bytes). The supported keywords for <i>BEYOND_IPHDR_FIELD</i> are:</dd>
</dl> <dl> 
<dt><b>dport</b></dt> 
 
<dt><b>sport</b></dt> 
<dd>Destination or source port numbers, a 16-bit value. Indeed, IPv4 headers don't contain this information. Instead, this will set an offset which suits at least TCP and UDP if the IP header is of minimum size (20 bytes). If not, this will do unexpected things.</dd> 
<dt><b>icmp_type</b></dt> 
 
<dt><b>icmp_code</b></dt> 
<dd>Again, this allows one to change data past the actual IP header itself. It assumes an ICMP header is present immediately following the (minimal sized) IP header. If it is not or the latter is bigger than the minimum of 20 bytes, this will do unexpected things. These fields are eight-bit values.</dd>
</dl> <dl> 
<dt><b>ip</b><i> EX_IPHDR_FIELD</i></dt> 
<dd>Supported only when <i>ex</i> is used. The supported keywords for <i>EX_IPHDR_FIELD</i> are:</dd>
</dl> <dl> 
<dt><b>ttl</b></dt> 

</dl> <dl> 
<dt><b>ip6</b><i> IP6HDR_FIELD</i></dt> 
<dd>The supported keywords for <i>IP6HDR_FIELD</i> are:</dd>
</dl> <dl> 
<dt><b>src</b></dt> 
 
<dt><b>dst</b></dt> 
 
<dt><b>traffic_class</b></dt> 
 
<dt><b>flow_lbl</b></dt> 
 
<dt><b>payload_len</b></dt> 
 
<dt><b>nexthdr</b></dt> 
 
<dt><b>hoplimit</b></dt> 

</dl> <dl> 
<dt><b>tcp</b><i> TCPHDR_FIELD</i></dt> 
<dd>The supported keywords for <i>TCPHDR_FIELD</i> are:</dd>
</dl> <dl> 
<dt><b>sport</b></dt> 
 
<dt><b>dport</b></dt> 
<dd>Source or destination TCP port number, a 16-bit value.</dd> 
<dt><b>flags</b></dt> 

</dl> <dl> 
<dt><b>udp</b><i> UDPHDR_FIELD</i></dt> 
<dd>The supported keywords for <i>UDPHDR_FIELD</i> are:</dd>
</dl> <dl> 
<dt><b>sport</b></dt> 
 
<dt><b>dport</b></dt> 
<dd>Source or destination TCP port number, a 16-bit value.</dd>
</dl> <dl> 
<dt><b>clear</b></dt> 
<dd>Clear the addressed data (i.e., set it to zero).</dd> 
<dt><b>invert</b></dt> 
<dd>Swap every bit in the addressed data.</dd> 
<dt><b>set</b><i> VAL</i></dt> 
<dd>Set the addressed data to a specific value. The size of <i>VAL</i> is defined by either one of the <b>u32</b>, <b>u16</b> or <b>u8</b> keywords in <i>RAW_OP</i>, or the size of the addressed header field in <i>LAYERED_OP</i>.</dd> 
<dt><b>add</b><i> VAL</i></dt> 
<dd>Add the addressed data by a specific value. The size of <i>VAL</i> is defined by the size of the addressed header field in <i>EXTENDED_LAYERED_OP</i>. This operation is supported only for extended layered op.</dd> 
<dt><b>decrement</b></dt> 
<dd>Decrease the addressed data by one. This operation is supported only for <b>ip</b> <b>ttl</b> and <b>ip6</b> <b>hoplimit</b>.</dd> 
<dt><b>preserve</b></dt> 
<dd>Keep the addressed data as is.</dd> 
<dt><b>retain</b><i> RVAL</i></dt> 
<dd>This optional extra part of <i>CMD_SPEC</i> allows one to exclude bits from being changed. Supported only for 32 bits fields or smaller.</dd> 
<dt><i>CONTROL</i></dt> 
<dd>The following keywords allow one to control how the tree of qdisc, classes, filters and actions is further traversed after this action.</dd>
</dl> <dl> 
<dt><b>reclassify</b></dt> 
<dd>Restart with the first filter in the current list.</dd> 
<dt><b>pipe</b></dt> 
<dd>Continue with the next action attached to the same filter.</dd> 
<dt><b>drop</b></dt> 
 
<dt><b>shot</b></dt> 
<dd>Drop the packet.</dd> 
<dt><b>continue</b></dt> 
<dd>Continue classification with the next filter in line.</dd> 
<dt><b>pass</b></dt> 
<dd>Finish classification process and return to calling qdisc for further packet processing. This is the default.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Being able to edit packet data, one could do all kinds of things, such as e.g. implementing port redirection. Certainly not the most useful application, but as an example it should do:</p>
<p>First, qdiscs need to be set up to attach filters to. For the receive path, a simple <b>ingress</b> qdisc will do, for transmit path a classful qdisc (<b>HTB</b> in this case) is necessary:</p>
 <pre>tc qdisc replace dev eth0 root handle 1: htb
tc qdisc add dev eth0 ingress handle ffff:
</pre> <p>Finally, a filter with <b>pedit</b> action can be added for each direction. In this case, <b>u32</b> is used matching on the port number to redirect from, while <b>pedit</b> then does the actual rewriting:</p>
 <pre>tc filter add dev eth0 parent 1: u32 \
	match ip dport 23 0xffff \
	action pedit pedit munge ip dport set 22
tc filter add dev eth0 parent ffff: u32 \
	match ip sport 22 0xffff \
	action pedit pedit munge ip sport set 23
tc filter add dev eth0 parent ffff: u32 \
	match ip sport 22 0xffff \
	action pedit ex munge ip dst set 192.168.1.199
tc filter add dev eth0 parent ffff: u32 \
	match ip sport 22 0xffff \
	action pedit ex munge ip6 dst set fe80::dacb:8aff:fec7:320e
tc filter add dev eth0 parent ffff: u32 \
	match ip sport 22 0xffff \
	action pedit ex munge eth dst set 11:22:33:44:55:66
tc filter add dev eth0 parent ffff: u32 \
	match ip dport 23 0xffff \
	action pedit ex munge tcp dport set 22
</pre> <p>To rewrite just part of a field, use the <b>retain</b> directive. E.g. to overwrite the DSCP part of a dsfield with $DSCP, without touching ECN:</p>
 <pre>tc filter add dev eth0 ingress flower ... \
	action pedit ex munge ip dsfield set $((DSCP &lt;&lt; 2)) retain 0xfc
</pre> <p>And vice versa, to set ECN to e.g. 1 without impacting DSCP:</p>
 <pre>tc filter add dev eth0 ingress flower ... \
	action pedit ex munge ip dsfield set 1 retain 0x3
</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-htb/">tc-htb</a></b>(8), <b><a href="/docs/linux/man/8-tc-u32/">tc-u32</a></b>(8)</p>
