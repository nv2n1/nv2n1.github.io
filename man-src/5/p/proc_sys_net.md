---
title: "proc_sys_net(5)"
name: "proc_sys_net"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_sys_net/"
description: "/proc/sys/net/ – networking"
---

<p>/proc/sys/net/ – networking</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/sys/net/</i></dt> 
<dd>This directory contains networking stuff. Explanations for some of the files under this directory can be found in <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7) and <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</dd> 
<dt><i>/proc/sys/net/core/bpf_jit_enable</i></dt> 
<dd>See <b><a href="/docs/linux/man/2-bpf/">bpf</a></b>(2).</dd> 
<dt><i>/proc/sys/net/core/somaxconn</i></dt> 
<dd>This file defines a ceiling value for the <i>backlog</i> argument of <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2); see the <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2) manual page for details.</dd> 
<dt><i>/proc/sys/net/ipv4/</i></dt> 
<dd>See <b>proc_sys_net_ipv4</b>(5).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/5-proc_net/">proc_net</a></b>(5)</p>
