---
title: "ip-token(8)"
name: "ip-token"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-token/"
description: "ip-token – tokenized interface identifier support"
---

<p>ip-token – tokenized interface identifier support</p> <h2>SYNOPSIS</h2>
<p>ip token { COMMAND | help }</p><p>ip token set TOKEN dev DEV</p><p>ip token del dev DEV</p><p>ip token get [ dev DEV ]</p><p>ip token [ list ]</p><h2>DESCRIPTION</h2>
<p>IPv6 tokenized interface identifier support is used for assigning well-known host-part addresses to nodes whilst still obtaining a global network prefix from Router advertisements. The primary target for tokenized identifiers are server platforms where addresses are usually manually configured, rather than using DHCPv6 or SLAAC. By using tokenized identifiers, hosts can still determine their network prefix by use of SLAAC, but more readily be automatically renumbered should their network prefix change [1]. Tokenized IPv6 Identifiers are described in the draft [1]: &lt;draft-chown-6man-tokenised-ipv6-identifiers-02&gt;.</p>
 <h3>ip token set - set an interface token</h3>
<p>set the interface token to the kernel.</p>
<dl> 
<dt><i>TOKEN</i></dt> 
<dd>the interface identifier token address.</dd> 
<dt><b>dev</b><i> DEV</i></dt> 
<dd>the networking interface.  </dd>
</dl> <h3>ip token del - delete an interface token</h3>
<p>delete the interface token from the kernel.</p>
<dl> 
<dt><b>dev</b><i> DEV</i></dt> 
<dd>the networking interface.  </dd>
</dl> <h3>ip token get - get the interface token from the kernel</h3>
<p>show a tokenized interface identifier of a particular networking device. <b>Arguments:</b> coincide with the arguments of <b>ip token set</b> but the <i>TOKEN</i> must be left out.</p> <h3>ip token list - list all interface tokens</h3>
<p>list all tokenized interface identifiers for the networking interfaces from the kernel.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Manpage by Daniel Borkmann</p>
