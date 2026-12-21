---
title: "tc-flow(8)"
name: "tc-flow"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-flow/"
description: "flow – flow based traffic control filter"
---

<p>flow – flow based traffic control filter</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>Mapping mode:</dt> 

</dl><p>tc filter ... flow map key KEY [ OPS ] [ OPTIONS ]</p><dl> 
<dt>Hashing mode:</dt> 

</dl><p>tc filter ... flow hash keys KEY_LIST [ perturb secs ] [ OPTIONS ]</p><p>OPS := [ OPS ] OP</p><p>OPTIONS := [ divisor NUM ] [ baseclass ID ] [ match EMATCH_TREE ] [ action ACTION_SPEC ]</p><p>KEY_LIST := [ KEY_LIST ] KEY</p><p>OP := { or | and | xor | rshift | addend } NUM</p><p>ID := X:Y</p><p>KEY := { src | dst | proto | proto-src | proto-dst | iif | priority | mark | nfct | nfct-src | nfct-dst | nfct-proto-src | nfct-proto-dst | rt-classid | sk-uid | sk-gid | vlan-tag | rxhash }</p><h2>DESCRIPTION</h2>
<p>The <b>flow</b> classifier is meant to extend the <b>SFQ</b> hashing capabilities without hard-coding new hash functions. It also allows deterministic mappings of keys to classes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>action</b><i> ACTION_SPEC</i></dt> 
<dd>Apply an action from the generic actions framework on matching packets.</dd> 
<dt><b>baseclass</b><i> ID</i></dt> 
<dd>An offset for the resulting class ID. <i>ID</i> may be <b>root</b>, <b>none</b> or a hexadecimal class ID in the form [<i>X</i><b>:</b>]<i>Y</i>. <i>X</i> must match qdisc's/class's major handle (if omitted, the correct value is chosen automatically). If the whole <b>baseclass</b> is omitted, <i>Y</i> defaults to 1.</dd> 
<dt><b>divisor</b><i> NUM</i></dt> 
<dd>Number of buckets to use for sorting into. Keys are calculated modulo <i>NUM</i>.</dd> 
<dt><b>hash keys </b><i>KEY-LIST</i></dt> 
<dd>Perform a <b>jhash2</b> operation over the keys in <i>KEY-LIST</i>, the result (modulo the <b>divisor</b> if given) is taken as class ID, optionally offset by the value of <b>baseclass</b>. It is possible to specify an interval (in seconds) after which <b>jhash2</b>'s entropy source is recreated using the <b>perturb</b> parameter.</dd> 
<dt><b>map key </b><i>KEY</i></dt> 
<dd>Packet data identified by <i>KEY</i> is translated into class IDs to push the packet into. The value may be mangled by <i>OPS</i> before using it for the mapping. They are applied in the order listed here:</dd>
</dl> <dl> 
<dt><b>and</b><i> NUM</i></dt> 
<dd>Perform bitwise <b>AND</b> operation with numeric value <i>NUM</i>.</dd> 
<dt><b>or</b><i> NUM</i></dt> 
<dd>Perform bitwise <b>OR</b> operation with numeric value <i>NUM</i>.</dd> 
<dt><b>xor</b><i> NUM</i></dt> 
<dd>Perform bitwise <b>XOR</b> operation with numeric value <i>NUM</i>.</dd> 
<dt><b>rshift</b><i> NUM</i></dt> 
<dd>Shift the value of <i>KEY</i> to the right by <i>NUM</i> bits.</dd> 
<dt><b>addend</b><i> NUM</i></dt> 
<dd>Add <i>NUM</i> to the value of <i>KEY</i>.  </dd>
</dl> <p>For the <b>or</b>, <b>and</b>, <b>xor</b> and <b>rshift</b> operations, <i>NUM</i> is assumed to be an unsigned, 32bit integer value. For the <b>addend</b> operation, <i>NUM</i> may be much more complex: It may be prefixed by a minus ('-') sign to cause subtraction instead of addition and for keys of <b>src</b>, <b>dst</b>, <b>nfct-src</b> and <b>nfct-dst</b> it may be given in IP address notation. See below for an illustrating example.</p>
<dl> 
<dt><b>match</b><i> EMATCH_TREE</i></dt> 
<dd>Match packets using the extended match infrastructure. See <b><a href="/docs/linux/man/8-tc-ematch/">tc-ematch</a></b>(8) for a detailed description of the allowed syntax in <i>EMATCH_TREE</i>.</dd>
</dl> <h2>KEYS</h2>
<p>In mapping mode, a single key is used (after optional permutation) to build a class ID. The resulting ID is deducible in most cases. In hashing more, a number of keys may be specified which are then hashed and the output used as class ID. This ID is not deducible in beforehand, and may even change over time for a given flow if a <b>perturb</b> interval has been given.</p>
<p>The range of class IDs can be limited by the <b>divisor</b> option, which is used for a modulus.</p>
<dl> 
<dt><b>src</b>, <b>dst</b></dt> 
<dd>Use source or destination address as key. In case of IPv4 and TIPC, this is the actual address value. For IPv6, the 128bit address is folded into a 32bit value by XOR'ing the four 32bit words. In all other cases, the kernel-internal socket address is used (after folding into 32bits on 64bit systems).</dd> 
<dt><b>proto</b></dt> 
<dd>Use the layer four protocol number as key.</dd> 
<dt><b>proto-src</b></dt> 
<dd>Use the layer four source port as key. If not available, the kernel-internal socket address is used instead.</dd> 
<dt><b>proto-dst</b></dt> 
<dd>Use the layer four destination port as key. If not available, the associated kernel-internal dst_entry address is used after XOR'ing with the packet's layer three protocol number.</dd> 
<dt><b>iif</b></dt> 
<dd>Use the incoming interface index as key.</dd> 
<dt><b>priority</b></dt> 
<dd>Use the packet's priority as key. Usually this is the IP header's DSCP/ECN value.</dd> 
<dt><b>mark</b></dt> 
<dd>Use the netfilter <b>fwmark</b> as key.</dd> 
<dt><b>nfct</b></dt> 
<dd>Use the associated conntrack entry address as key.</dd> 
<dt><b>nfct-src</b>, <b>nfct-dst</b>, <b>nfct-proto-src</b>, <b>nfct-proto-dst</b></dt> 
<dd>These are conntrack-aware variants of <b>src</b>, <b>dst</b>, <b>proto-src</b> and <b>proto-dst</b>. In case of NAT, these are basically the packet header's values before NAT was applied.</dd> 
<dt><b>rt-classid</b></dt> 
<dd>Use the packet's destination routing table entry's realm as key.</dd> 
<dt><b>sk-uid</b></dt> 
 
<dt><b>sk-gid</b></dt> 
<dd>For locally generated packets, use the user or group ID the originating socket belongs to as key.</dd> 
<dt><b>vlan-tag</b></dt> 
<dd>Use the packet's vlan ID as key.</dd> 
<dt><b>rxhash</b></dt> 
<dd>Use the flow hash as key.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Classic SFQ hash:</dt> 
<dd>  <pre>tc filter add ... flow hash \
	keys src,dst,proto,proto-src,proto-dst divisor 1024
    </pre> </dd> 
<dt>Classic SFQ hash, but using information from conntrack to work properly in combination with NAT:</dt> 
<dd>  <pre>tc filter add ... flow hash \
	keys nfct-src,nfct-dst,proto,nfct-proto-src,nfct-proto-dst \
	divisor 1024
    </pre> </dd> 
<dt>Map destination IPs of 192.168.0.0/24 to classids 1-256:</dt> 
<dd>  <pre>tc filter add ... flow map \
	key dst addend -192.168.0.0 divisor 256
    </pre> </dd> 
<dt>Alternative to the above:</dt> 
<dd>  <pre>tc filter add ... flow map \
	key dst and 0xff
    </pre> </dd> 
<dt>The same, but in reverse order:</dt> 
<dd>  <pre>tc filter add ... flow map \
	key dst and 0xff xor 0xff
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-ematch/">tc-ematch</a></b>(8), <b><a href="/docs/linux/man/8-tc-sfq/">tc-sfq</a></b>(8)</p>
