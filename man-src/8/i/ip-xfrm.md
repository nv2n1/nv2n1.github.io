---
title: "ip-xfrm(8)"
name: "ip-xfrm"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-xfrm/"
description: "ip-xfrm – transform configuration"
---

<p>ip-xfrm – transform configuration</p> <h2>SYNOPSIS</h2>
<p>ip [ OPTIONS ] xfrm { COMMAND | help }</p><p>ip xfrm XFRM-OBJECT { COMMAND | help }</p><p>XFRM-OBJECT := state | policy | monitor</p><p>ip xfrm state { add | update } ID [ ALGO-LIST ] [ mode MODE ] [ mark MARK [ mask MASK ] ] [ reqid REQID ] [ dir SA-DIR ] [ seq SEQ ] [ replay-window SIZE ] [ replay-seq SEQ ] [ replay-oseq SEQ ] [ replay-seq-hi SEQ ] [ replay-oseq-hi SEQ ] [ flag FLAG-LIST ] [ sel SELECTOR ] [ LIMIT-LIST ] [ encap ENCAP ] [ coa ADDR[/PLEN] ] [ ctx CTX ] [ extra-flag EXTRA-FLAG-LIST ] [ output-mark OUTPUT-MARK [ mask MASK ] ] [ if_id IF-ID ] [ offload [ crypto|packet ] dev DEV dir DIR ] [ tfcpad LENGTH ] [ pcpu-num CPUNUM ]</p><p>ip xfrm state allocspi ID [ mode MODE ] [ mark MARK [ mask MASK ] ] [ reqid REQID ] [ seq SEQ ] [ min SPI max SPI ] [ pcpu-num CPUNUM ]</p><p>ip xfrm state { delete | get } ID [ mark MARK [ mask MASK ] ]</p><p>ip [ -4 | -6 ] xfrm state deleteall [ ID ] [ mode MODE ] [ reqid REQID ] [ flag FLAG-LIST ]</p><p>ip [ -4 | -6 ] xfrm state list [ ID ] [ nokeys ] [ mode MODE ] [ reqid REQID ] [ flag FLAG-LIST ]</p><p>ip xfrm state flush [ proto XFRM-PROTO ]</p><p>ip xfrm state count</p><p>ID := [ src ADDR ] [ dst ADDR ] [ proto XFRM-PROTO ] [ spi SPI ]</p><p>XFRM-PROTO := esp | ah | comp | route2 | hao</p><p>ALGO-LIST := [ ALGO-LIST ] ALGO</p><p>ALGO := { enc | auth } ALGO-NAME ALGO-KEYMAT | auth-trunc ALGO-NAME ALGO-KEYMAT ALGO-TRUNC-LEN | aead ALGO-NAME ALGO-KEYMAT ALGO-ICV-LEN | comp ALGO-NAME</p><p>MODE := transport | tunnel | beet | ro | in_trigger</p><p>SA-DIR := in | out</p><p>FLAG-LIST := [ FLAG-LIST ] FLAG</p><p>FLAG := noecn | decap-dscp | nopmtudisc | wildrecv | icmp | af-unspec | align4 | esn</p><p>SELECTOR := [ src ADDR[/PLEN] ] [ dst ADDR[/PLEN] ] [ dev DEV ] [ UPSPEC ]</p><p>UPSPEC := proto { PROTO | { tcp | udp | sctp | dccp } [ sport PORT ] [ dport PORT ] | { icmp | ipv6-icmp | mobility-header } [ type NUMBER ] [ code NUMBER ] | gre [ key { DOTTED-QUAD | NUMBER } ] }</p><p>LIMIT-LIST := [ LIMIT-LIST ] limit LIMIT</p><p>LIMIT := { time-soft | time-hard | time-use-soft | time-use-hard } SECONDS | { byte-soft | byte-hard } SIZE | { packet-soft | packet-hard } COUNT</p><p>ENCAP := { espinudp | espinudp-nonike | espintcp } SPORT DPORT OADDR</p><p>EXTRA-FLAG-LIST := [ EXTRA-FLAG-LIST ] EXTRA-FLAG</p><p>EXTRA-FLAG := dont-encap-dscp | oseq-may-wrap</p><p>ip xfrm policy { add | update } SELECTOR dir DIR [ ctx CTX ] [ mark MARK [ mask MASK ] ] [ index INDEX ] [ ptype PTYPE ] [ action ACTION ] [ priority PRIORITY ] [ flag FLAG-LIST ] [ if_id IF-ID ] [ offload packet dev DEV ] [ LIMIT-LIST ] [ TMPL-LIST ]</p><p>ip xfrm policy { delete | get } { SELECTOR | index INDEX } dir DIR [ ctx CTX ] [ mark MARK [ mask MASK ] ] [ ptype PTYPE ] [ if_id IF-ID ]</p><p>ip [ -4 | -6 ] xfrm policy { deleteall | list } [ nosock ] [ SELECTOR ] [ dir DIR ] [ index INDEX ] [ ptype PTYPE ] [ action ACTION ] [ priority PRIORITY ] [ flag FLAG-LIST]</p><p>ip xfrm policy flush [ ptype PTYPE ]</p><p>ip xfrm policy count</p><p>ip xfrm policy set [ hthresh4 LBITS RBITS ] [ hthresh6 LBITS RBITS ]</p><p>ip xfrm policy setdefault DIR ACTION [ DIR ACTION ] [ DIR ACTION ]</p><p>ip xfrm policy getdefault</p><p>SELECTOR := [ src ADDR[/PLEN] ] [ dst ADDR[/PLEN] ] [ dev DEV ] [ UPSPEC ]</p><p>UPSPEC := proto { PROTO | { tcp | udp | sctp | dccp } [ sport PORT ] [ dport PORT ] | { icmp | ipv6-icmp | mobility-header } [ type NUMBER ] [ code NUMBER ] | gre [ key { DOTTED-QUAD | NUMBER } ] }</p><p>DIR := in | out | fwd</p><p>PTYPE := main | sub</p><p>ACTION := allow | block</p><p>FLAG-LIST := [ FLAG-LIST ] FLAG</p><p>FLAG := localok | icmp</p><p>LIMIT-LIST := [ LIMIT-LIST ] limit LIMIT</p><p>LIMIT := { time-soft | time-hard | time-use-soft | time-use-hard } SECONDS | { byte-soft | byte-hard } SIZE | { packet-soft | packet-hard } COUNT</p><p>TMPL-LIST := [ TMPL-LIST ] tmpl TMPL</p><p>TMPL := ID [ mode MODE ] [ reqid REQID ] [ level LEVEL ]</p><p>ID := [ src ADDR ] [ dst ADDR ] [ proto XFRM-PROTO ] [ spi SPI ]</p><p>XFRM-PROTO := esp | ah | comp | route2 | hao</p><p>MODE := transport | tunnel | beet | ro | in_trigger</p><p>LEVEL := required | use</p><p>ip xfrm monitor [ all-nsid ] [ nokeys ] [ all | LISTofXFRM-OBJECTS ]</p><p>LISTofXFRM-OBJECTS := [ LISTofXFRM-OBJECTS ] XFRM-OBJECT</p><p>XFRM-OBJECT := acquire | expire | SA | policy | aevent | report</p><h2>DESCRIPTION</h2>
<p>xfrm is an IP framework for transforming packets (such as encrypting their payloads). This framework is used to implement the IPsec protocol suite (with the <b>state</b> object operating on the Security Association Database, and the <b>policy</b> object operating on the Security Policy Database). It is also used for the IP Payload Compression Protocol and features of Mobile IPv6.</p>

<table> <tr> <td>ip xfrm state add</td> <td>add new state into xfrm</td> </tr> <tr> <td>ip xfrm state update</td> <td>update existing state in xfrm</td> </tr> <tr> <td>ip xfrm state allocspi</td> <td>allocate an SPI value</td> </tr> <tr> <td>ip xfrm state delete</td> <td>delete existing state in xfrm</td> </tr> <tr> <td>ip xfrm state get</td> <td>get existing state in xfrm</td> </tr> <tr> <td>ip xfrm state deleteall</td> <td>delete all existing state in xfrm</td> </tr> <tr> <td>ip xfrm state list</td> <td>print out the list of existing state in xfrm</td> </tr> <tr> <td>ip xfrm state flush</td> <td>flush all state in xfrm</td> </tr> <tr> <td>ip xfrm state count</td> <td>count all existing state in xfrm</td> </tr>
</table>

<dl> 
<dt><i>ID</i></dt> 
<dd>is specified by a source address, destination address, transform protocol <i>XFRM-PROTO</i>, and/or Security Parameter Index <i>SPI</i>. (For IP Payload Compression, the Compression Parameter Index or CPI is used for <i>SPI</i>.)  </dd> 
<dt><i>XFRM-PROTO</i></dt> 
<dd>specifies a transform protocol: IPsec Encapsulating Security Payload (<b>esp</b>), IPsec Authentication Header (<b>ah</b>), IP Payload Compression (<b>comp</b>), Mobile IPv6 Type 2 Routing Header (<b>route2</b>), or Mobile IPv6 Home Address Option (<b>hao</b>).  </dd> 
<dt><i>ALGO-LIST</i></dt> 
<dd>contains one or more algorithms to use. Each algorithm <i>ALGO</i> is specified by:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>the algorithm type: encryption (<b>enc</b>), authentication (<b>auth</b> or <b>auth-trunc</b>), authenticated encryption with associated data (<b>aead</b>), or compression (<b>comp</b>)</dd> 
<dt>•</dt> 
<dd>the algorithm name <i>ALGO-NAME</i> (see below)</dd> 
<dt>•</dt> 
<dd>(for all except <b>comp</b>) the keying material <i>ALGO-KEYMAT</i>, which may include both a key and a salt or nonce value; refer to the corresponding RFC</dd> 
<dt>•</dt> 
<dd>(for <b>auth-trunc</b> only) the truncation length <i>ALGO-TRUNC-LEN</i> in bits</dd> 
<dt>•</dt> 
<dd>(for <b>aead</b> only) the Integrity Check Value length <i>ALGO-ICV-LEN</i> in bits</dd>
</dl> 
<p>Encryption algorithms include <b>ecb(cipher_null)</b>, <b>cbc(des)</b>, <b>cbc(des3_ede)</b>, <b>cbc(cast5)</b>, <b>cbc(blowfish)</b>, <b>cbc(aes)</b>, <b>cbc(serpent)</b>, <b>cbc(camellia)</b>, <b>cbc(twofish)</b>, and <b>rfc3686(ctr(aes))</b>.</p><p>Authentication algorithms include <b>digest_null</b>, <b>hmac(md5)</b>, <b>hmac(sha1)</b>, <b>hmac(sha256)</b>, <b>hmac(sha384)</b>, <b>hmac(sha512)</b>, <b>hmac(rmd160)</b>, and <b>xcbc(aes)</b>.</p>
<p>Authenticated encryption with associated data (AEAD) algorithms include <b>rfc4106(gcm(aes))</b>, <b>rfc4309(ccm(aes))</b>, and <b>rfc4543(gcm(aes))</b>.</p>
<p>Compression algorithms include <b>deflate</b>, <b>lzs</b>, and <b>lzjh</b>.</p> 
<dl> 
<dt><i>MODE</i></dt> 
<dd>specifies a mode of operation for the transform protocol. IPsec and IP Payload Compression modes are <b>transport</b>, <b>tunnel</b>, and (for IPsec ESP only) Bound End-to-End Tunnel (<b>beet</b>). Mobile IPv6 modes are route optimization (<b>ro</b>) and inbound trigger (<b>in_trigger</b>).  </dd> 
<dt><i>FLAG-LIST</i></dt> 
<dd>contains one or more of the following optional flags: <b>noecn</b>, <b>decap-dscp</b>, <b>nopmtudisc</b>, <b>wildrecv</b>, <b>icmp</b>, <b>af-unspec</b>, <b>align4</b>, or <b>esn</b>.  </dd> 
<dt><i>SELECTOR</i></dt> 
<dd>selects the traffic that will be controlled by the policy, based on the source address, the destination address, the network device, and/or <i>UPSPEC</i>.  </dd> 
<dt><i>UPSPEC</i></dt> 
<dd>selects traffic by protocol. For the <b>tcp</b>, <b>udp</b>, <b>sctp</b>, or <b>dccp</b> protocols, the source and destination port can optionally be specified. For the <b>icmp</b>, <b>ipv6-icmp</b>, or <b>mobility-header</b> protocols, the type and code numbers can optionally be specified. For the <b>gre</b> protocol, the key can optionally be specified as a dotted-quad or number. Other protocols can be selected by name or number <i>PROTO</i>.  </dd> 
<dt><i>LIMIT-LIST</i></dt> 
<dd>sets limits in seconds, bytes, or numbers of packets.  </dd> 
<dt><i>ENCAP</i></dt> 
<dd>encapsulates packets with protocol <b>espinudp</b>, <b>espinudp-nonike</b>, or <b>espintcp</b>, using source port <i>SPORT</i>, destination port <i>DPORT</i> , and original address <i>OADDR</i>.  </dd> 
<dt><i>MARK</i></dt> 
<dd>used to match xfrm policies and states  </dd> 
<dt><i>OUTPUT-MARK</i></dt> 
<dd>used to set the output mark to influence the routing of the packets emitted by the state  </dd> 
<dt><i>IF-ID</i></dt> 
<dd>xfrm interface identifier used to in both xfrm policies and states  </dd> 
<dt><i>DEV</i></dt> 
<dd>Network interface name used to offload policies and states   </dd>
</dl>

<table> <tr> <td>ip xfrm policy add</td> <td>add a new policy</td> </tr> <tr> <td>ip xfrm policy update</td> <td>update an existing policy</td> </tr> <tr> <td>ip xfrm policy delete</td> <td>delete an existing policy</td> </tr> <tr> <td>ip xfrm policy get</td> <td>get an existing policy</td> </tr> <tr> <td>ip xfrm policy deleteall</td> <td>delete all existing xfrm policies</td> </tr> <tr> <td>ip xfrm policy list</td> <td>print out the list of xfrm policies</td> </tr> <tr> <td>ip xfrm policy flush</td> <td>flush policies</td> </tr>
</table>

<dl> 
<dt><b>nosock</b></dt> 
<dd>filter (remove) all socket policies from the output.  </dd> 
<dt><i>SELECTOR</i></dt> 
<dd>selects the traffic that will be controlled by the policy, based on the source address, the destination address, the network device, and/or <i>UPSPEC</i>.  </dd> 
<dt><i>UPSPEC</i></dt> 
<dd>selects traffic by protocol. For the <b>tcp</b>, <b>udp</b>, <b>sctp</b>, or <b>dccp</b> protocols, the source and destination port can optionally be specified. For the <b>icmp</b>, <b>ipv6-icmp</b>, or <b>mobility-header</b> protocols, the type and code numbers can optionally be specified. For the <b>gre</b> protocol, the key can optionally be specified as a dotted-quad or number. Other protocols can be selected by name or number <i>PROTO</i>.  </dd> 
<dt><i>DIR</i></dt> 
<dd>selects the policy direction as <b>in</b>, <b>out</b>, or <b>fwd</b>.  </dd> 
<dt><i>CTX</i></dt> 
<dd>sets the security context.  </dd> 
<dt><i>PTYPE</i></dt> 
<dd>can be <b>main</b> (default) or <b>sub</b>.  </dd> 
<dt><i>ACTION</i></dt> 
<dd>can be <b>allow</b> (default) or <b>block</b>.  </dd> 
<dt><i>PRIORITY</i></dt> 
<dd>is a number that defaults to zero.  </dd> 
<dt><i>FLAG-LIST</i></dt> 
<dd>contains one or both of the following optional flags: <b>local</b> or <b>icmp</b>.  </dd> 
<dt><i>LIMIT-LIST</i></dt> 
<dd>sets limits in seconds, bytes, or numbers of packets.  </dd> 
<dt><i>TMPL-LIST</i></dt> 
<dd>is a template list specified using <i>ID</i>, <i>MODE</i>, <i>REQID</i>, and/or <i>LEVEL</i>.  </dd> 
<dt><i>ID</i></dt> 
<dd>is specified by a source address, destination address, transform protocol <i>XFRM-PROTO</i>, and/or Security Parameter Index <i>SPI</i>. (For IP Payload Compression, the Compression Parameter Index or CPI is used for <i>SPI</i>.)  </dd> 
<dt><i>XFRM-PROTO</i></dt> 
<dd>specifies a transform protocol: IPsec Encapsulating Security Payload (<b>esp</b>), IPsec Authentication Header (<b>ah</b>), IP Payload Compression (<b>comp</b>), Mobile IPv6 Type 2 Routing Header (<b>route2</b>), or Mobile IPv6 Home Address Option (<b>hao</b>).  </dd> 
<dt><i>MODE</i></dt> 
<dd>specifies a mode of operation for the transform protocol. IPsec and IP Payload Compression modes are <b>transport</b>, <b>tunnel</b>, and (for IPsec ESP only) Bound End-to-End Tunnel (<b>beet</b>). Mobile IPv6 modes are route optimization (<b>ro</b>) and inbound trigger (<b>in_trigger</b>).  </dd> 
<dt><i>LEVEL</i></dt> 
<dd>can be <b>required</b> (default) or <b>use</b>.   </dd>
</dl>

<table> <tr> <td>ip xfrm policy count</td> <td>count existing policies</td> </tr>
</table>

<p>Use one or more -s options to display more details, including policy hash table information.</p>

<table> <tr> <td>ip xfrm policy set</td> <td>configure the policy hash table</td> </tr>
</table>

<p>Security policies whose address prefix lengths are greater than or equal policy hash table thresholds are hashed. Others are stored in the policy_inexact chained list.</p>

<dl> 
<dt><i>LBITS</i></dt> 
<dd>specifies the minimum local address prefix length of policies that are stored in the Security Policy Database hash table.  </dd> 
<dt><i>RBITS</i></dt> 
<dd>specifies the minimum remote address prefix length of policies that are stored in the Security Policy Database hash table.   </dd>
</dl>

<table> <tr> <td>ip xfrm monitor </td> <td>state monitoring for xfrm objects</td> </tr>
</table>

<p>The xfrm objects to monitor can be optionally specified.</p>

<p>If the <b>all-nsid</b> option is set, the program listens to all network namespaces that have a nsid assigned into the network namespace were the program is running. A prefix is displayed to show the network namespace where the message originates. Example:</p>
<p> <br/> [nsid 1]Flushed state proto 0 <br/>
</p>

 <h2>AUTHOR</h2>
<p>Manpage revised by David Ward &lt;david.ward@ll.mit.edu&gt; <br/> Manpage revised by Christophe Gouault &lt;christophe.gouault@6wind.com&gt; <br/> Manpage revised by Nicolas Dichtel &lt;nicolas.dichtel@6wind.com&gt;</p>
