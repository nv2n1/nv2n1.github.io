---
title: "fs_rmmount(1)"
name: "fs_rmmount"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_rmmount/"
description: "fs_rmmount – Removes a mount point"
---

<p>fs_rmmount – Removes a mount point</p> <h2>SYNOPSIS</h2>
<p>fs rmmount -dir &lt;directory&gt;+ [-help]</p><p>fs rm -d &lt;directory&gt;+ [-h]</p><h2>DESCRIPTION</h2>
<p>The fs rmmount command removes the mount point named by the <b>-dir</b> argument from the file system. The corresponding volume remains on its host partition or partitions, but is inaccessible if there are no other mount points for it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-dir</b> &lt;<i>directory</i>&gt;+</dt> 
<dd>Names the mount point to delete from the file system. The last element in the pathname must be an actual name, not a shorthand notation such as &quot;dot&quot; (&quot;.&quot;) or &quot;dot dot&quot; (&quot;..&quot;). <p>Specify the read/write path to the directory, to avoid the failure that results from attempting to delete a mount point from a read-only volume. By convention, the read/write path is indicated by placing a period before the cell name at the pathname's second level (for example, <i>/afs/.example.com</i>). For further discussion of the concept of read/write and read-only paths through the filespace, see the <b>fs mkmount</b> reference page.</p> </dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command removes the mount points <i>jones</i> and <i>terry</i> from the current working directory (the <i>/afs/example.com/usr</i> directory).</p>

<pre>   % fs rmmount jones terry
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have the &quot;d&quot; (delete) permission on the ACL of the directory that houses each mount point.</p> <h2>SEE ALSO</h2>
<p><b>fs_lsmount</b>(1), <b>fs_mkmount</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
