---
title: "lfs-flushctx(1)"
name: "lfs-flushctx"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-flushctx/"
description: "lfs-flushctx – flush security context of current user."
---

<p>lfs-flushctx – flush security context of current user.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs flushctx</code></td> <td>[<b>--help</b>|<b>-h</b>] [<b>-k</b>] [<b>-r</b>] [<i>rootpath</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Flush security context of current user, for Lustre file system as specified by <b>rootpath</b>, or for all mounted Lustre file systems.</p>
<p>If <b>-k</b> is specified, proceed to Kerberos credentials cache destroy as well, by calling kdestroy.</p>
<p>If <b>-r</b> is specified, reap revoked keys from the session keyring.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-k</b></dt> 
<dd>Destroy the Kerberos credentials cache.</dd> 
<dt><b>-r</b></dt> 
<dd>Remove revoked keys from the session keyring.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage message.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Flush security context of current user for Lustre file system mounted under /mnt/lustre, as well as destroys its Kerberos credentials cache and reaps revoked keys from its session keyring. This is the recommended way of using the command:</p> <pre><b># lfs flushctx -k -r /mnt/lustre</b>
</pre> <p>This simply flushes security context of current user for all mounted Lustre file systems:</p> <pre><b># lfs flushctx</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lfs flushctx</b> is part of the <b>lustre</b>(7) filesystem package since release 2.0.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1),</p>
