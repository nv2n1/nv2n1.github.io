---
title: "ip-addrlabel(8)"
name: "ip-addrlabel"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-addrlabel/"
description: "ip-addrlabel – protocol address label management"
---

<p>ip-addrlabel – protocol address label management</p> <h2>SYNOPSIS</h2>
<p>ip addrlabel { COMMAND | help }</p><p>ip addrlabel { add | del } prefix PREFIX [ dev DEV ] [ label NUMBER ]</p><p>ip addrlabel { list | flush }</p><h2>DESCRIPTION</h2>
<p>IPv6 address labels are used for address selection; they are described in RFC 3484. Precedence is managed by userspace, and only the label itself is stored in the kernel.</p>
 <h3>ip addrlabel add - add an address label</h3>
<p>add an address label entry to the kernel.</p>
<dl> 
<dt><b>prefix</b><i> PREFIX</i></dt> 
 
<dt><b>dev</b><i> DEV</i></dt> 
<dd>the outgoing interface.</dd> 
<dt><b>label</b><i> NUMBER</i></dt> 
<dd>the label for the prefix. 0xffffffff is reserved.</dd>
</dl> <h3>ip addrlabel del - delete an address label</h3>
<p>delete an address label entry from the kernel. <b>Arguments:</b> coincide with the arguments of <b>ip addrlabel add</b> but the label is not required.</p> <h3>ip addrlabel list - list address labels</h3>
<p>list the current address label entries in the kernel.</p> <h3>ip addrlabel flush - flush address labels</h3>
<p>flush all address labels in the kernel. This does not restore any default settings.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Manpage by Yoshifuji Hideaki / 吉藤英明</p>
