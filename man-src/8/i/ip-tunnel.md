---
title: "ip-tunnel(8)"
name: "ip-tunnel"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-tunnel/"
description: "ip-tunnel – tunnel configuration"
---

<p>ip-tunnel – tunnel configuration</p> <h2>SYNOPSIS</h2>
<p>ip tunnel help</p><p>ip [ OPTIONS ] tunnel { add | change | del | show | prl | 6rd } [ NAME ] [ mode MODE ] [ remote ADDR ] [ local ADDR ] [ [i|o]seq ] [ [i|o]key KEY ] [ [i|o]csum ] ] [ encaplimit ELIM ] [ ttl|hoplimit TTL ] [ tos TOS ] [ flowlabel FLOWLABEL ] [ prl-default ADDR ] [ prl-nodefault ADDR ] [ prl-delete ADDR ] [ 6rd-prefix ADDR ] [ 6rd-relay_prefix ADDR ] [ 6rd-reset ] [ [no]pmtudisc ] [ [no]ignore-df ] [ [no]allow-localremote ] [ dev PHYS_DEV ]</p><p>MODE := { ipip | gre | sit | isatap | vti | ip6ip6 | ipip6 | ip6gre | vti6 | any }</p><p>ADDR := { IP_ADDRESS | any }</p><p>TOS := { STRING | 00..ff | inherit | inherit/STRING | inherit/00..ff }</p><p>ELIM := { none | 0..255 }</p><p>TTL := { 1..255 | inherit }</p><p>KEY := { DOTTED_QUAD | NUMBER }</p><h2>DESCRIPTION</h2>
<p><b>tunnel</b> objects are tunnels, encapsulating packets in IP packets and then sending them over the IP infrastructure. The encapsulating (or outer) address family is specified by the <b>-f</b> option. The default is IPv4.</p>

<dl> 
<dt><b>ip tunnel add</b></dt> 
<dd>add a new tunnel</dd> 
<dt><b>ip tunnel change</b></dt> 
<dd>change an existing tunnel</dd> 
<dt><b>ip tunnel delete</b></dt> 
<dd>destroy a tunnel</dd>
</dl> <dl> 
<dt><b>name</b><i> NAME </i><b>(default)</b></dt> 
<dd>select the tunnel device name.  </dd> 
<dt><b>mode</b><i> MODE</i></dt> 
<dd>set the tunnel mode. Available modes depend on the encapsulating address family. <br/> Modes for IPv4 encapsulation available: <b>ipip</b>, <b>sit</b>, <b>isatap</b>, <b>vti</b>, and <b>gre</b>. <br/> Modes for IPv6 encapsulation available: <b>ip6ip6</b>, <b>ipip6</b>, <b>ip6gre</b>, <b>vti6</b>, and <b>any</b>.  </dd> 
<dt><b>remote</b><i> ADDRESS</i></dt> 
<dd>set the remote endpoint of the tunnel.  </dd> 
<dt><b>local</b><i> ADDRESS</i></dt> 
<dd>set the fixed local address for tunneled packets. It must be an address on another interface of this host.  </dd> 
<dt><b>ttl</b><i> N</i></dt> 
 
<dt><b>hoplimit</b><i> N</i></dt> 
<dd>set a fixed TTL (IPv4) or hoplimit (IPv6) <i>N</i> on tunneled packets. <i>N</i> is a number in the range 1--255. 0 is a special value meaning that packets inherit the TTL value. The default value for IPv4 tunnels is: <b>inherit</b>. The default value for IPv6 tunnels is: <b>64</b>.   </dd> 
<dt><b>tos</b><i> T</i></dt> 
 
<dt><b>dsfield</b><i> T</i></dt> 
 
<dt><b>tclass</b><i> T</i></dt> 
<dd>set the type of service (IPv4) or traffic class (IPv6) field on tunneled packets, which can be specified as either a two-digit hex value (e.g. c0) or a predefined string (e.g. internet). The value <b>inherit</b> causes the field to be copied from the original IP header. The values <b>inherit/</b><i>STRING</i> or <b>inherit/</b><i>00</i><b>..</b><i>ff</i> will set the field to <i>STRING</i> or <i>00</i>..<i>ff</i> when tunneling non-IP packets. The default value is 00.  </dd> 
<dt><b>dev</b><i> NAME</i></dt> 
<dd>bind the tunnel to the device <i>NAME</i> so that tunneled packets will only be routed via this device and will not be able to escape to another device when the route to endpoint changes.  </dd> 
<dt><b>nopmtudisc</b></dt> 
<dd>disable Path MTU Discovery on this tunnel. It is enabled by default. Note that a fixed ttl is incompatible with this option: tunneling with a fixed ttl always makes pmtu discovery.  </dd> 
<dt><b>ignore-df</b></dt> 
<dd>enable IPv4 DF suppression on this tunnel. Normally datagrams that exceed the MTU will be fragmented; the presence of the DF flag inhibits this, resulting instead in an ICMP Unreachable (Fragmentation Required) message. Enabling this attribute causes the DF flag to be ignored.  </dd> 
<dt><b>key</b><i> K</i></dt> 
 
<dt><b>ikey</b><i> K</i></dt> 
 
<dt><b>okey</b><i> K</i></dt> 
<dd>(<b> only GRE tunnels </b>) use keyed GRE with key <i>K</i>. <i>K</i> is either a number or an IP address-like dotted quad. The <b>key</b> parameter sets the key to use in both directions. The <b>ikey</b> and <b>okey</b> parameters set different keys for input and output.  </dd> 
<dt><b>csum</b>, <b>icsum</b>, <b>ocsum</b></dt> 
<dd>(<b> only GRE tunnels </b>) generate/require checksums for tunneled packets. The <b>ocsum</b> flag calculates checksums for outgoing packets. The <b>icsum</b> flag requires that all input packets have the correct checksum. The <b>csum</b> flag is equivalent to the combination <b>icsum ocsum</b>.  </dd> 
<dt><b>seq</b>, <b>iseq</b>, <b>oseq</b></dt> 
<dd>(<b> only GRE tunnels </b>) serialize packets. The <b>oseq</b> flag enables sequencing of outgoing packets. The <b>iseq</b> flag requires that all input packets are serialized. The <b>seq</b> flag is equivalent to the combination <b>iseq oseq</b>. <b>It doesn't work. Don't use it.</b>  </dd> 
<dt><b>encaplimit</b><i> ELIM</i></dt> 
<dd>(<b> only IPv6 tunnels </b>) set a fixed encapsulation limit. Default is 4.  </dd> 
<dt><b>flowlabel</b><i> FLOWLABEL</i></dt> 
<dd>(<b> only IPv6 tunnels </b>) set a fixed flowlabel.  </dd> 
<dt><b>allow-localremote</b></dt> 
<dd>(<b> only IPv6 tunnels </b>) allow remote endpoint on the local host.</dd>
</dl> 
<dl> 
<dt><b>ip tunnel prl</b></dt> 
<dd>potential router list (ISATAP only)</dd>
</dl> <dl> 
<dt><b>dev</b><i> NAME</i></dt> 
<dd>mandatory device name.  </dd> 
<dt><b>prl-default</b><i> ADDR</i></dt> 
 
<dt><b>prl-nodefault</b><i> ADDR</i></dt> 
 
<dt><b>prl-delete</b><i> ADDR</i></dt> 
<dd>Add or delete <b>ADDR</b> as a potential router or default router.</dd>
</dl> 
<dl> 
<dt><b>ip tunnel show</b></dt> 
<dd>list tunnels This command has no arguments.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Original Manpage by Michail Litvak &lt;mci@owl.openwall.com&gt;</p>
