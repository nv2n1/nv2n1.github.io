---
title: "l_getsepol(8)"
name: "l_getsepol"
section: "8"
letter: "l"
url: "/docs/linux/man/8-l_getsepol/"
description: "l_getsepol – Lustre SELinux policy info"
---

<p>l_getsepol – Lustre SELinux policy info</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>l_getsepol</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>l_getsepol</b> generates the Lustre SELinux policy info to set as reference on a nodemap with <b>lctl-nodemap_set_sepol</b>(8). The info string describing the SELinux policy has the following syntax:</p>
<pre><i>MODE</i><b>:</b><i>NAME</i><b>:</b><i>VERSION</i><b>:</b><i>HASH</i>
</pre>
<p>where:</p>
<dl> 
<dt><b>MODE</b></dt> 
<dd>is a digit telling if SELinux is in Permissive mode (0) or Enforcing mode (1)</dd> 
<dt><b>NAME</b></dt> 
<dd>is the name of the SELinux policy</dd> 
<dt><b>VERSION</b></dt> 
<dd>is the version of the SELinux policy</dd> 
<dt><b>HASH</b></dt> 
<dd>is the computed hash of the binary representation of the policy, as exported in /etc/selinux/&lt;name&gt;/policy/policy.&lt;version&gt;</dd>
</dl>
<p><b>l_getsepol</b> should be run on a client node known to enforce the right SELinux policy.</p> <h2>EXAMPLES</h2>
<pre><b># l_getsepol</b>
SELinux status info: 1:mls:31:c79984bb42c0151cb0d8cc34a196a6ca95c2791190c403804efb3e9d81b6109c
</pre> <h2>AVAILABILITY</h2>
<p><b>l_getsepol</b> is part of the <b>lustre</b>(7) filesystem package since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-set-sepol</b>(8)</p>
