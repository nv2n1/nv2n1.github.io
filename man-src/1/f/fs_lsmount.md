---
title: "fs_lsmount(1)"
name: "fs_lsmount"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_lsmount/"
description: "fs_lsmount – Reports the volume for which a directory is the mount point."
---

<p>fs_lsmount – Reports the volume for which a directory is the mount point.</p> <h2>SYNOPSIS</h2>
<p>fs lsmount -dir &lt;directory&gt;+ [-help]</p><p>fs ls -d &lt;directory&gt;+ [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs lsmount</b> command reports the volume for which each specified directory is a mount point, or indicates with an error message that a directory is not a mount point or is not in AFS.</p>
<p>To create a mount point, use the <b>fs mkmount</b> command. To remove one, use the <b>fs rmmount</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-dir</b> &lt;<i>directory</i>&gt;+</dt> 
<dd>Names the directory that serves as a mount point for a volume. The last element in the pathname provided must be an actual name, not a shorthand notation such as one or two periods (&quot;.&quot; or &quot;..&quot;).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>If the specified directory is a mount point, the output is of the following form:</p>

<pre>   '&lt;directory&gt;' is a mount point for volume '&lt;volume name&gt;'
</pre>
<p>where</p>
<ul> <li>A number sign (&quot;#&quot;) precedes the &lt;volume name&gt; string for a regular mount point.</li> <li>A percent sign (&quot;%&quot;) precedes the &lt;volume name&gt; string for a read/write mount point.</li> <li>A cell name and colon (&quot;:&quot;) follow the number or percent sign and precede the &lt;volume name&gt; string for a cellular mount point.</li>
</ul>
<p>The <b>fs mkmount</b> reference page explains how the Cache Manager interprets each of the three types of mount points.</p>
<p>If the directory is a symbolic link to a mount point, the output is of the form:</p>

<pre>   '&lt;directory&gt;' is a symbolic link, leading to a mount point for volume
   '&lt;volume name&gt;'
</pre>
<p>If the directory is not a mount point or is not in AFS, the output reads:</p>

<pre>   '&lt;directory&gt;' is not a mount point.
</pre>
<p>If the output is garbled, it is possible that the mount point has become corrupted in the local AFS client cache. Use the <b>fs flushmount</b> command to discard it, which forces the Cache Manager to refetch the mount point.</p> <h2>EXAMPLES</h2>
<p>The following example shows the mount point for the home directory of user &quot;smith&quot;:</p>

<pre>   % fs lsmount /afs/example.com/usr/smith
   '/afs/example.com/usr/smith' is a mount point for volume '#user.smith'
</pre>
<p>The following example shows both the regular and read/write mount points for the Example Corporation cell's &quot;root.cell&quot; volume.</p>

<pre>   % fs lsmount /afs/example.com
   '/afs/example.com' is a mount point for volume '#root.cell'
   % fs lsmount /afs/.example.com
   '/afs/.example.com' is a mount point for volume '%root.cell'
</pre>
<p>The following example shows a cellular mount point: the Example Organization cell's &quot;root.cell&quot; volume as mounted in the Example Corporation cell's tree.</p>

<pre>   % fs lsmount /afs/example.org
   '/afs/example.org' is a mount point for volume '#example.org:root.cell'
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have the &quot;l&quot; (lookup) permission on the ACL of the root directory of the volume that houses the file or directory named by the <b>-dir</b> argument, and on the ACL of each directory that precedes it in the pathname.</p> <h2>SEE ALSO</h2>
<p><b>fs_flushmount</b>(1), <b>fs_mkmount</b>(1), <b>fs_rmmount</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
