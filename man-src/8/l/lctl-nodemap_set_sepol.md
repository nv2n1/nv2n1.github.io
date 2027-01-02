---
title: "lctl-nodemap_set_sepol(8)"
name: "lctl-nodemap_set_sepol"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap_set_sepol/"
description: "lctl-nodemap_set_sepol – set SELinux policy info on a nodemap"
---

<p>lctl-nodemap_set_sepol – set SELinux policy info on a nodemap</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_set_sepol</code></td> <td>or</td> </tr>
</table><table> <tr> <td><code>lctl nodemap set_sepol</code></td> <td><b>--name</b><i> NODEMAP</i> <b>--sepol</b><i> POLICY</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_set_sepol</b> adds SELinux policy info as described by <i>POLICY</i> to the specified <i>NODEMAP</i>. The <i>POLICY</i> string describing the SELinux policy has the following syntax:</p>
<pre><i>MODE</i>:<i>NAME</i>:<i>VERSION</i>:<i>HASH</i>
where:</pre> <dl> 
<dt>-<i>MODE</i></dt> 
<dd> <pre>is a digit telling if SELinux is in Permissive mode (0) or Enforcing mode (1)</pre> </dd> 
<dt>-<i>NAME</i></dt> 
<dd> <pre>is the name of the SELinux policy</pre> </dd> 
<dt>-<i>VERSION</i></dt> 
<dd> <pre>is the version of the SELinux policy</pre> </dd> 
<dt>-<i>HASH</i></dt> 
<dd> <pre>is the computed hash of the binary representation of the policy, as exported in
/etc/selinux/<i>NAME</i>/policy/policy.<i>VERSION</i></pre> </dd>
</dl> 
<p>The reference <i>POLICY</i> string can be obtained on a client node known to enforce the right SELinux policy, by calling the l_getsepol command line utility.</p>
<p>Clients belonging to <i>NODEMAP</i> must enforce the SELinux policy described by <i>POLICY</i>, otherwise they are denied access to the Lustre file system.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name</b><i> NODEMAP</i></dt> 
<dd>The name of the nodemap that this SELinux policy info should be associated with.</dd> 
<dt><b>--sepol</b><i> POLICY</i></dt> 
<dd>is the string describing the SELinux policy that clients must enforce. It has to conform to the syntax described above.</dd>
</dl> <h2>EXAMPLES</h2>
<pre><b># lctl nodemap_set_sepol --name restricted --sepol '1:mls:31:40afb76d077c441b69af58cccaaa2ca63641ed6e21b0a887dc21a684f508b78f'</b>
<b># lctl nodemap_set_sepol --name admins --sepol ''</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_set_sepol</b> is part of the <b>lustre</b>(7) filesystem package since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-activate</b>(8), <b>lctl-nodemap-add-idmap</b>(8), <b>lctl-nodemap-add-range</b>(8), <b>lctl-nodemap-del</b>(8), <b>lctl-nodemap-del-idmap</b>(8), <b>lctl-nodemap-del-range</b>(8), <b>lctl-nodemap-modify</b>(8) <b>lctl-nodemap-new</b>(8),</p>
