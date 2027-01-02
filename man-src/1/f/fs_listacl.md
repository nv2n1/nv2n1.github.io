---
title: "fs_listacl(1)"
name: "fs_listacl"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_listacl/"
description: "fs_listacl – Displays ACLs"
---

<p>fs_listacl – Displays ACLs</p> <h2>SYNOPSIS</h2>
<p>fs listacl [-path &lt;dir/file path&gt;+] [-id] [-if] [-cmd] [-help]</p><p>fs la [-p &lt;dir/file path&gt;+] [-id] [-if] [-cmd] [-h]</p><p>fs lista [-p &lt;dir/file path&gt;+] [-id] [-if] [-cmd] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs listacl</b> command displays the access control list (ACL) associated with each specified file, directory, or symbolic link. The specified element can reside in the DFS filespace if the issuer is using the AFS/DFS Migration Toolkit Protocol Translator to access DFS data (and DFS does implement per-file ACLs). To display the ACL of the current working directory, omit the <b>-path</b> argument.</p>
<p>To alter an ACL, use the <b>fs setacl</b> command. To copy an ACL from one directory to another, use the <b>fs copyacl</b> command. To remove obsolete entries from an ACL, use the <b>fs cleanacl</b> command.</p> <h2>CAUTIONS</h2>
<p>Placing a user or group on the &quot;Negative rights&quot; section of the ACL does not guarantee denial of permissions, if the &quot;Normal rights&quot; section grants the permissions to members of the system:anyuser group. In that case, the user needs only to issue the <b>unlog</b> command to obtain the permissions granted to the system:anyuser group.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-path</b> &lt;<i>dir/file path</i>&gt;+</dt> 
<dd>Names each directory or file for which to display the ACL. For AFS files, the output displays the ACL from the file's parent directory; DFS files do have their own ACL. Incomplete pathnames are interpreted relative to the current working directory, which is also the default value if this argument is omitted.</dd> 
<dt><b>-id</b></dt> 
<dd>Displays the Initial Container ACL of each DFS directory. This argument is supported only on DFS directories accessed via the AFS/DFS Migration Toolkit Protocol Translator.</dd> 
<dt><b>-if</b></dt> 
<dd>Displays the Initial Object ACL of each DFS directory. This argument is supported only on DFS directories accessed via the AFS/DFS Migration Toolkit Protocol Translator.</dd> 
<dt><b>-cmd</b></dt> 
<dd>Outputs an <b>fs setacl</b> command string that can be used to recreate the ACL applied to the specified file, directory or symbolic link.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The first line of the output for each file, directory, or symbolic link reads as follows:</p>

<pre>   Access list for &lt;directory&gt; is
</pre>
<p>If the issuer used shorthand notation in the pathname, such as the period (&quot;.&quot;) to represent the current current directory, that notation sometimes appears instead of the full pathname of the directory.</p>
<p>Next, the &quot;Normal rights&quot; header precedes a list of users and groups who are granted the indicated permissions, with one pairing of user or group and permissions on each line. If negative permissions have been assigned to any user or group, those entries follow a &quot;Negative rights&quot; header. The format of negative entries is the same as those on the &quot;Normal rights&quot; section of the ACL, but the user or group is denied rather than granted the indicated permissions.</p>
<p>AFS does not implement per-file ACLs, so for a file the command displays the ACL on its directory. The output for a symbolic link displays the ACL that applies to its target file or directory, rather than the ACL on the directory that houses the symbolic link.</p>
<p>The permissions for AFS enable the possessor to perform the indicated action:</p>
<dl> 
<dt>a (administer)</dt> 
<dd>Change the entries on the ACL.</dd> 
<dt>d (delete)</dt> 
<dd>Remove files and subdirectories from the directory or move them to other directories.</dd> 
<dt>i (insert)</dt> 
<dd>Add files or subdirectories to the directory by copying, moving or creating.</dd> 
<dt>k (lock)</dt> 
<dd>Set read locks or write locks on the files in the directory.</dd> 
<dt>l (lookup)</dt> 
<dd>List the files and subdirectories in the directory, stat the directory itself, and issue the <b>fs listacl</b> command to examine the directory's ACL.</dd> 
<dt>r (read)</dt> 
<dd>Read the contents of files in the directory; issue the &quot;ls -l&quot; command to stat the elements in the directory.</dd> 
<dt>w (write)</dt> 
<dd>Modify the contents of files in the directory, and issue the UNIX <b>chmod</b> command to change their mode bits</dd> 
<dt>A, B, C, D, E, F, G, H</dt> 
<dd>Have no default meaning to the AFS server processes, but are made available for applications to use in controlling access to the directory's contents in additional ways. The letters must be uppercase.</dd>
</dl>
<p>For DFS files and directories, the permissions are similar, except that the DFS &quot;x&quot; (execute) permission replaces the AFS &quot;l&quot; (lookup) permission, DFS &quot;c&quot; (control) replaces AFS &quot;a&quot; (administer), and there is no DFS equivalent to the AFS &quot;k&quot; (lock) permission. The meanings of the various permissions also differ slightly, and DFS does not implement negative permissions. For a complete description of DFS permissions, see the DFS documentation.</p> <h2>EXAMPLES</h2>
<p>The following command displays the ACL on the home directory of the user &quot;pat&quot; (the current working directory), and on its &quot;private&quot; subdirectory.</p>

<pre>   % fs listacl -path . private
   Access list for . is
   Normal rights:
      system:authuser rl
      pat rlidwka
      pat:friends rlid
   Negative rights:
      smith rlidwka
   Access list for private is
   Normal rights:
      pat rlidwka
</pre>
<p>The following command generates the <b>fs setacl</b> command required to recreate the ACL on the home directory of the user &quot;pat&quot; (the current working directory), and on its &quot;private&quot; subdirectory.</p>

<pre>   % fs listacl -path . private -cmd
   fs setacl -dir . -acl system:authuser rl  pat rlidwka   pat:friends rlid
   fs setacl -dir . -acl smith rlidwka -negative
   fs setacl -dir private -acl pat rlidwka
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>If the <b>-path</b> argument names an AFS directory, the issuer must have the &quot;l&quot; (lookup) permission on its ACL and the ACL for every directory that precedes it in the pathname.</p>
<p>If the <b>-path</b> argument names an AFS file, the issuer must have the &quot;l&quot; (lookup) and &quot;r&quot; (read) permissions on the ACL of the file's directory, and the <b>l</b> permission on the ACL of each directory that precedes it in the pathname.</p>
<p>If the <b>-path</b> argument names a DFS directory or file, the issuer must have the &quot;x&quot; (execute) permission on its ACL and on the ACL of each directory that precedes it in the pathname.</p> <h2>SEE ALSO</h2>
<p><b>fs_cleanacl</b>(1), <b>fs_copyacl</b>(1), <b>fs_setacl</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
