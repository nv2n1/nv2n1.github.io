---
title: "iw(8)"
name: "iw"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iw/"
description: "iw – show / manipulate wireless devices and their configuration"
---

<p>iw – show / manipulate wireless devices and their configuration</p> <h2>SYNOPSIS</h2>
<p>iw [ OPTIONS ] { help [ command ] | OBJECT COMMAND }</p><p>OBJECT := { dev | phy | reg }</p><p>OPTIONS := { --version | --debug }</p><h2>OPTIONS</h2>
<dl> 
<dt><b> --version</b></dt> 
<dd>print version information and exit.  </dd> 
<dt><b> --debug</b></dt> 
<dd>enable netlink message debugging.  </dd>
</dl> <h2>IW - COMMAND SYNTAX</h2> <h3><i>OBJECT</i></h3>
<dl> 
<dt><b>dev &lt;interface name&gt;</b></dt> 
<dd>- network interface.  </dd> 
<dt><b>phy &lt;phy name&gt;</b></dt> 
<dd>- wireless hardware device (by name).</dd> 
<dt><b>phy#&lt;phy index&gt;</b></dt> 
<dd>- wireless hardware device (by index).  </dd> 
<dt><b>reg</b></dt> 
<dd>- regulatory agent.  </dd>
</dl> <h3><i>COMMAND</i></h3>
<p>Specifies the action to perform on the object. The set of possible actions depends on the object type. <b>iw help</b> will print all supported commands, while <b>iw help command</b> will print the help for all matching commands.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), <b><a href="/docs/linux/man/8-crda/">crda</a></b>(8), <b><a href="/docs/linux/man/8-regdbdump/">regdbdump</a></b>(8), <b><a href="/docs/linux/man/5-regulatory-bin/">regulatory.bin</a></b>(5).</p>
<p><a href="https://wireless.wiki.kernel.org/en/users/Documentation/iw">Documentation at kernel wiki</a>.</p>
