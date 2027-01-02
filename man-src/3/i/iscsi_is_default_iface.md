---
title: "iscsi_is_default_iface(3)"
name: "iscsi_is_default_iface"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_is_default_iface/"
description: "iscsi_is_default_iface – Whether specified iSCSI interface is default interface."
---

<p>iscsi_is_default_iface – Whether specified iSCSI interface is default interface.</p> <h2>SYNOPSIS</h2>
<pre><code>bool iscsi_is_default_iface (struct iscsi_iface *iface);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>iface</dt> 
<dd>Pointer of 'struct iscsi_iface'.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Check whether specified iSCSI interface is one of the default interfaces. Currently, default interfaces are :</p>
<p>* Interface 'default' using 'iscsi_tcp' kernel module.</p>
<p>* Interface 'iser' is using 'ib_iser' kernel module.</p> <h2>RETURN</h2>
<p>bool.</p>
