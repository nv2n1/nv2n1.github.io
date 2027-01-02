---
title: "fs_copyacl(1)"
name: "fs_copyacl"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_copyacl/"
description: "fs_copyacl – Copies an ACL from a directory to one or more other directories"
---

<p>fs_copyacl – Copies an ACL from a directory to one or more other directories</p> <h2>SYNOPSIS</h2>
<p>fs copyacl -fromdir &lt;source directory (or DFS file)&gt; -todir &lt;destination directory (or DFS file)&gt;+ [-clear] [-id] [-if] [-help]</p><p>fs co -f &lt;source directory (or DFS file)&gt; -t &lt;destination directory (or DFS file)&gt;+ [-c] [-id] [-if] [-h]</p><h2>DESCRIPTION</h2>
<p>The fs copyacl command copies the access control list (ACL) from a source directory to each specified destination directory. The source directory's ACL is unchanged, and changes to the destination directory's ACL obey the following rules:</p>
<ul> <li>If an entry on the source ACL does not already exist on the destination ACL, it is added.</li> <li>If an entry exists on both the source and destination ACLs, the permissions from the source ACL entry replace the current permissions on the destination ACL entry.</li> <li>If an entry on the destination ACL has no corresponding entry on the source ACL, it is removed if the <b>-clear</b> flag is included and is unchanged otherwise. In other words, if the <b>-clear</b> flag is provided, the source ACL completely replaces the destination ACL.</li>
</ul>
<p>When using this command to copy ACLs between objects in DFS filespace accessed via the AFS/DFS Migration Toolkit Protocol Translator, it is possible to specify files, as well as directories, with the <b>-fromdir</b> and <b>-todir</b> arguments.</p> <h2>CAUTIONS</h2>
<p>Do not copy ACLs between AFS and DFS files or directories. The ACL formats are incompatible.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-fromdir</b> &lt;<i>source directory</i>&gt;</dt> 
<dd>Specifies the source directory from which to copy the ACL. (Specifying an AFS file copies its directory's ACL, but specifying a DFS file copies its own ACL.) A partial pathname is interpreted relative to the current working directory.</dd> 
<dt><b>-todir</b> &lt;<i>destination directory</i>&gt;</dt> 
<dd>Specifies each directory for which to alter the ACL to match the source ACL. (Specifying an AFS file halts the command with an error, but specifying a DFS file alters the file's ACL). A partial pathname is interpreted relative to the current working directory. <p>Specify the read/write path to each directory (or DFS file), to avoid the failure that results from attempting to change a read-only volume. By convention, the read/write path is indicated by placing a period before the cell name at the pathname's second level (for example, &quot;/afs/.example.com&quot;). For further discussion of the concept of read/write and read-only paths through the filespace, see the <b>fs mkmount</b> reference page.</p> </dd> 
<dt><b>-clear</b></dt> 
<dd>Replaces the ACL of each destination directory with the source ACL.</dd> 
<dt><b>-id</b></dt> 
<dd>Modifies the Initial Container ACL of each DFS directory named by the <b>-todir</b> argument, rather than the regular Object ACL. This argument is supported only when both the source and each destination directory reside in DFS and are accessed via the AFS/DFS Migration Toolkit Protocol Translator.</dd> 
<dt><b>-if</b></dt> 
<dd>Modifies the Initial Object ACL of each DFS directory named by the <b>-todir</b> argument, rather than the regular Object ACL. This argument is supported only when both the source and each destination directory reside in DFS and are accessed via the AFS/DFS Migration Toolkit Protocol Translator.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example command copies the current working directory's ACL to its subdirectory called <i>reports</i>. Note that the source directory's ACL is unaffected. Entries on the <i>reports</i> directory's that are not on the source ACL of the current directory remain unaffected as well, because the <b>-clear</b> flag is not used.</p>

<pre>   % fs listacl . reports
   Access list for . is
   Normal rights:
      pat rlidwka
      smith rlidwk
   Access list for reports is
   Normal rights:
      pat rl
      pat:friends rl
   Negative rights
      jones rlidwka
   % fs copyacl -fromdir . -todir reports
   % fs listacl . reports
   Access list for . is
   Normal rights:
      pat rlidwka
      smith rlidwk
   Access list for reports is
   Normal rights:
      pat rlidwka
      pat:friends rl
      smith rlidwk
   Negative rights
      jones rlidwka
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>To copy an ACL between AFS objects, the issuer must have the &quot;l&quot; (lookup) permission on the source directory's ACL and the &quot;a&quot; (administer) permission on each destination directory's ACL. If the <b>-fromdir</b> argument names a file rather than a directory, the issuer must have both the &quot;l&quot; and &quot;r&quot; (read) permissions on the ACL of the file's directory.</p>
<p>To copy an ACL between DFS objects, the issuer must have the r permission on the source directory or file's ACL and the &quot;c&quot; (control) permission on each destination directory or file's ACL.</p> <h2>SEE ALSO</h2>
<p><b>fs_listacl</b>(1), <b>fs_mkmount</b>(1), <b>fs_setacl</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
