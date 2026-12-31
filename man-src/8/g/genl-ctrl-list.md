---
title: "genl-ctrl-list(8)"
name: "genl-ctrl-list"
section: "8"
letter: "g"
url: "/docs/linux/man/8-genl-ctrl-list/"
description: "genl-ctrl-list – List available kernel-side Generic Netlink families"
---

<p>genl-ctrl-list – List available kernel-side Generic Netlink families</p> <h2>SYNOPSIS</h2>
<pre><code>genl-ctrl-list [-d]</code></pre><h2>DESCRIPTION</h2>
<p>Queries the Generic Netlink controller in kernel and prints a list of all registered Generic Netlink families including the version of the interface that has been registered.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Print help text to console and exit.</dd> 
<dt><b>-v</b> or <b>--version</b></dt> 
<dd>Print versioning information to console and exit.</dd> 
<dt><b>-d</b> or <b>--details</b></dt> 
<dd>Include additional detailed information for each Generic Netlink family that is printed. <p>The information includes:</p>  </dd>
</dl> <dl> 
<dt><b>hdrsize N</b></dt> 
<dd>The size of the user specific header.  </dd> 
<dt><b>maxattr N</b></dt> 
<dd>The maximum Netlink attribute identifier expected by the interface.  </dd> 
<dt><b>op NAME (ID) &lt;FLAGS&gt;</b></dt> 
<dd>A list of available operations including their name, numeric identifier and the flags indicating the capabilities of the opertion. <p>Available flags:</p> </dd>
</dl> <dl> 
<dt><i>admin-perm</i></dt> 
<dd>Requires administrative privileges  </dd> 
<dt><i>has-doit</i></dt> 
<dd>Command can handle request  </dd> 
<dt><i>has-dump</i></dt> 
<dd>Command can handle a dump request  </dd> 
<dt><i>has-policy</i></dt> 
<dd>Command enforces attribute validation policy</dd>
</dl> 
<dl> 
<dt><b>grp NAME (ID)</b></dt> 
<dd>A list of registered multicast groups including name (if available) and identifier.</dd>
</dl> 
<p><b>Example:</b></p><p>0x0010 nlctrl version 2</p><p><br/> hdrsize 0 maxattr 7</p><p><br/> op GETFAMILY (0x03) &lt;has-doit,has-dump,has-policy&gt;</p><p><br/> grp notify (0x10)</p>

 <h2>EXAMPLE</h2>
<p>$ genl-ctrl-list</p><p>0x0010 nlctrl version 2</p><p>0x0011 NLBL_MGMT version 3</p><p>0x0012 NLBL_CIPSOv4 version 3</p><p>0x0013 NLBL_UNLBL version 3</p><p>0x0014 acpi_event version 1</p><p>0x0015 thermal_event version 1</p><p>0x0016 VFS_DQUOT version 1</p><p>0x0017 TASKSTATS version 1</p><p>0x0018 NET_DM version 2</p> <h2>AUTHOR</h2>
<p>Thomas Graf is the original author and current maintainer of libnl and libnl tools. Many people have contributed to it since.</p>
