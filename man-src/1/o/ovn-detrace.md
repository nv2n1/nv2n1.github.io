---
title: "ovn-detrace(1)"
name: "ovn-detrace"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ovn-detrace/"
description: "ovn-detrace – convert ``ovs-appctl ofproto/trace'' output to combine OVN logical flow information."
---

<p>ovn-detrace – convert ``ovs-appctl ofproto/trace'' output to combine OVN logical flow information.</p> <h2>SYNOPSIS</h2>
<p>ovn-detrace &lt; file</p><dl> 
<dt>Common options:</dt> 
<dd>[<b>-h</b> | <b>--help</b>] [<b>-V</b> | <b>--version</b>]  </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>ovn-detrace</b> program reads <b>ovs-appctl ofproto/trace</b> output on stdin, looking for flow cookies, and displays for each cookie the OVN south-bound records that contributed to its creation. It further displays the related north-bound information when applicable, e.g., the ACL that generated the logical flow that gets translated to an OpenFlow rule with a given cookie.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd></dd> 
<dt><b>--help</b></dt> 
<dd>Prints a brief help message to the console.</dd> 
<dt><b>-V</b></dt> 
<dd></dd> 
<dt><b>--version</b></dt> 
<dd>Prints version information to the console.</dd> 
<dt><b>--ovnsb=</b><i>server</i></dt> 
<dd>The OVN Southbound DB remote to contact. If the <b>OVN_SB_DB</b> environment variable is set, its value is used as the default. Otherwise, the default is <b>unix:@RUNDIR@/ovnsb_db.sock</b>, but this default is unlikely to be useful outside of single-machine OVN test environments.</dd> 
<dt><b>--ovnnb=</b><i>server</i></dt> 
<dd>The OVN Northbound DB remote to contact. If the <b>OVN_NB_DB</b> environment variable is set, its value is used as the default. Otherwise, the default is <b>unix:@RUNDIR@/ovnnb_db.sock</b>, but this default is unlikely to be useful outside of single-machine OVN test environments.</dd> 
<dt><b>--ovs=</b></dt> 
<dd>Also decode flow information (like OVS ofport) from the flows by connecting to the OVS DB.</dd> 
<dt><b>--no-leader-only</b></dt> 
<dd>Connect to any cluster member, not just the leader. The option works for OVN Southbound DB and OVN Northbound DB.</dd> 
<dt><b>--ovsdb=</b><i>server</i></dt> 
<dd>The OVS DB remote to contact if <b>--ovs</b> is present. If the <b>OVS_RUNDIR</b> environment variable is set, its value is used as the default. Otherwise, the default is <b>unix:@RUNDIR@/db.sock</b>, but this default is unlikely to be useful outside of single-machine OVN test environments.</dd> 
<dt><b>-p</b> <i>privkey.pem</i></dt> 
<dd></dd> 
<dt><b>--private-key=</b><i>privkey.pem</i></dt> 
<dd>Specifies a PEM file containing the private key used as <b>ovn-detrace</b>'s identity for outgoing SSL/TLS connections.</dd> 
<dt><b>-c</b> <i>cert.pem</i></dt> 
<dd></dd> 
<dt><b>--certificate=</b><i>cert.pem</i></dt> 
<dd>Specifies a PEM file containing a certificate that certifies the private key specified on <b>-p</b> or <b>--private-key</b> to be trustworthy. The certificate must be signed by the certificate authority (CA) that the peer in SSL/TLS connections will use to verify it.</dd> 
<dt><b>-C</b> <i>cacert.pem</i></dt> 
<dd></dd> 
<dt><b>--ca-cert=</b><i>cacert.pem</i></dt> 
<dd>Specifies a PEM file containing the CA certificate that <b>ovn-detrace</b> should use to verify certificates presented to it by SSL/TLS peers. (This may be the same certificate that SSL/TLS peers use to verify the certificate specified on <b>-c</b> or <b>--certificate</b>, or it may be a different one, depending on the PKI design in use.)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a></b>(8),<b>ovn-sbctl</b>(8),<b>ovn-nbctl</b>(8),<b>ovn-trace</b>(8)</p>
