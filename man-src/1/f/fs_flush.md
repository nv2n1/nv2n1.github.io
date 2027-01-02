---
title: "fs_flush(1)"
name: "fs_flush"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_flush/"
description: "fs_flush – Forces the Cache Manager to discard a cached file or directory"
---

<p>fs_flush – Forces the Cache Manager to discard a cached file or directory</p> <h2>SYNOPSIS</h2>
<p>fs flush [-path &lt;dir/file path&gt;+] [-help]</p><p>fs flush [-p &lt;dir/file path&gt;+] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs flush</b> command removes from the cache all data and status information associated with each specified file or directory. The next time an application requests data from the flushed directory or file, the Cache Manager fetches the most current version from a File Server, along with a new callback (if necessary) and associated status information. This command has no effect on two types of data:</p>
<ul> <li>Data in application program buffers.</li> <li>Data that has been changed locally and written to the cache but not yet written to the copy on the file server machine.</li>
</ul>
<p>To flush all data in the cache that was fetched from the same volume as a specified file or directory, use the <b>fs flushvolume</b> command. To flush a corrupted mount point, use the <b>fs flushmount</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-path</b> &lt;<i>dir/file path</i>&gt;+</dt> 
<dd>Names each file or directory to flush from the cache. If it is a directory, only the directory element itself is flushed, not data cached from files or subdirectories that reside in it. Partial pathnames are interpreted relative to the current working directory, which is also the default value if this argument is omitted.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command flushes from the cache the file &quot;projectnotes&quot; in the current working directory and all data from the subdirectory &quot;plans&quot;:</p>

<pre>   % fs flush -path projectnotes ./plans/*
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have the &quot;l&quot; (lookup) permission on the ACL of the root directory of the volume that houses the file or directory named by the <b>-path</b> argument, and on the ACL of each directory that precedes it in the pathname.</p> <h2>SEE ALSO</h2>
<p><b>fs_flushmount</b>(1), <b>fs_flushvolume</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
