---
title: "afs-up(1)"
name: "afs-up"
section: "1"
letter: "a"
url: "/docs/linux/man/1-afs-up/"
description: "up – Recursively copy directories, preserving AFS metadata"
---

<p>up – Recursively copy directories, preserving AFS metadata</p> <h2>SYNOPSIS</h2>
<pre><code>up [-v] [-1] [-f] [-r] [-x] [-m]
&lt;source directory&gt; &lt;destination directory&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>up</b> command recursively copies the files and subdirectories in a specified source directory to a specified destination directory. The command interpreter changes the destination directory and the files and subdirectories in it in the following ways:</p>
<ul> <li>It copies the source directory's access control list (ACL) to the destination directory and its subdirectories, overwriting any existing ACLs.</li> <li>If the issuer is logged on as the local superuser root and has AFS tokens as a member of the group system:administrators, then the source directory's owner (as reported by the &quot;ls -ld&quot; command) becomes the owner of the destination directory and all files and subdirectories in it. Otherwise, the issuer's user name is recorded as the owner.</li> <li>If a file or directory exists in both the source and destination directories, the source version overwrites the destination version. The overwrite operation fails if the first (user) &quot;w&quot; (write) mode bit is turned off on the version in the destination directory, unless the <b>-f</b> flag is provided.</li> <li>The modification timestamp on a file (as displayed by the &quot;ls -l&quot; command) in the source directory overwrites the timestamp on a file of the same name in the destination directory, but the timestamp on an existing subdirectory in the destination directory remains unchanged. If the command creates a new subdirectory in the destination directory, the new subdirectory's timestamp is set to the time of the copy operation, rather than to the timestamp that the subdirectory has in the source directory.</li>
</ul>
<p>The up command is idempotent, meaning that if its execution is interrupted by a network, server machine, or process outage, then a subsequent reissue of the same command continues from the interruption point, rather than starting over at the beginning. This saves time and reduces network traffic in comparison to the UNIX commands that provide similar functionality.</p>
<p>The <b>up</b> command returns a status code of 0 (zero) only if it succeeds. Otherwise, it returns a status code of 1 (one).</p>
<p>This command does not use the syntax conventions of the AFS command suites. Provide the command name and all option names in full.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Prints a detailed trace to the standard output stream as the command runs.</dd> 
<dt><b>-1</b></dt> 
<dd>Copies only the files in the top level source directory to the destination directory, rather than copying recursively through subdirectories. The source directory's ACL still overwrites the destination directory's. (This is the number one, not the letter &quot;l&quot;.)</dd> 
<dt><b>-f</b></dt> 
<dd>Overwrites existing directories, subdirectories, and files even if the first (user) &quot;w&quot; (write) mode bit is turned off on the version in the destination directory.</dd> 
<dt><b>-m</b></dt> 
<dd>Recognize and copy mount points rather than traversing the volumes they reference during the recursive copy operation. Without <b>-m</b>, <b>up</b>'s default behavior is to copy the contents of all volumes and subvolumes mounted under the source directory into the volume containing the destination directory.</dd> 
<dt><b>-r</b></dt> 
<dd>Creates a backup copy of all files overwritten in the destination directory and its subdirectories, by adding a &quot;.old&quot; extension to each filename.</dd> 
<dt><b>-x</b></dt> 
<dd>Sets the modification timestamp on each file to the time of the copying operation.</dd> 
<dt><i>source directory</i></dt> 
<dd>Names the directory to copy recursively.</dd> 
<dt><i>destination directory</i></dt> 
<dd>Names the directory to which to copy. It does not have to exist already.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command copies the contents of the directory <i>dir1</i> to directory <i>dir2</i>:</p>

<pre>   % up dir1 dir2
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have the &quot;a&quot; (administer) permission on the ACL of both the source and destination directories.</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
