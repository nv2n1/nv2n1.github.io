---
title: "fs_flushvolume(1)"
name: "fs_flushvolume"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_flushvolume/"
description: "fs_flushvolume – Forces the Cache Manager to discard cached data from a volume"
---

<p>fs_flushvolume – Forces the Cache Manager to discard cached data from a volume</p> <h2>SYNOPSIS</h2>
<p>fs flushvolume [-path &lt;dir/file path&gt;+] [-help]</p><p>fs flushv [-p &lt;dir/file path&gt;+] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs flushvolume</b> command removes from the cache all data that was fetched from the same volume as each specified directory or file. It does not discard cached status information. The next time an application requests data from a flushed directory or file, the Cache Manager fetches the most current version from a File Server, along with a new callback (if necessary) and associated status information. This command has no effect on two types of data:</p>
<ul> <li>Data in application program buffers.</li> <li>Data that has been changed locally and written to the cache but not yet written to the copy on the file server machine.</li>
</ul>
<p>To discard the data and status information associated with individual files and directories, use the <b>fs flush</b> command. To flush a corrupted mount point, use the <b>fs flushmount</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-path</b> &lt;<i>dir/file path</i>&gt;+</dt> 
<dd>Names a file or directory from each volume for which to discard all cached data. Partial pathnames are interpreted relative to the current working directory, which is also the default value if this argument is omitted.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command flushes from the cache all data fetched from the volume that contains the current working directory:</p>

<pre>   % fs flushvolume
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have the &quot;l&quot; (lookup) permission on the ACL of the root directory of the volume that houses the file or directory named by the <b>-path</b> argument, and on the ACL of each directory that precedes it in the pathname.</p> <h2>SEE ALSO</h2>
<p><b>fs_flush</b>(1), <b>fs_flushmount</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
