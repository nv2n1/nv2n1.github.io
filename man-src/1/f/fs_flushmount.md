---
title: "fs_flushmount(1)"
name: "fs_flushmount"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_flushmount/"
description: "fs_flushmount – Forces the Cache Manager to discard a mount point"
---

<p>fs_flushmount – Forces the Cache Manager to discard a mount point</p> <h2>SYNOPSIS</h2>
<p>fs flushmount [-path &lt;dir/file path&gt;+] [-help]</p><p>fs flushm [-p &lt;dir/file path&gt;+] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs flushmount</b> command removes from the cache all information associated with each mount point named by the <b>-path</b> argument. The next time an application accesses the mount point, the Cache Manager fetches the most current version of it from the File Server. Data cached from the associated volume is not affected.</p>
<p>The command's intended use is to discard information about mount points that has become corrupted in the cache. (The Cache Manager periodically refreshes cached mount points, but the only other way to discard them immediately is to reinitialize the Cache Manager by rebooting the machine.) Symptoms of a corrupted mount point included garbled output from the <b>fs lsmount</b> command, and failed attempts to change directory to or list the contents of a mount point.</p>
<p>To flush cached data rather than a mount point, use the <b>fs flush</b> or <b>fs flushvolume</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-path</b> &lt;<i>dir/file path</i>&gt;+</dt> 
<dd>Names each mount point to flush from the cache. Partial pathnames are interpreted relative to the current working directory, which is also the default value if this argument is omitted.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command flushes from the cache the mount point for user &quot;pat&quot;'s home directory:</p>

<pre>   % fs flushm /afs/example.com/usr/pat
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have the &quot;l&quot; (lookup) permission on the ACL of the root directory of the volume that houses the file or directory named by the <b>-path</b> argument, and on the ACL of each directory that precedes it in the pathname.</p> <h2>SEE ALSO</h2>
<p><b>fs_flush</b>(1), <b>fs_flushvolume</b>(1), <b>fs_lsmount</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
