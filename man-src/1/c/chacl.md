---

title: "chacl(1)"
name: "chacl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chacl/"
description: "chacl – change the access control list of a file or directory"
---

<p>chacl – change the access control list of a file or directory</p> <h2>SYNOPSIS</h2>
<pre><code>chacl acl pathname...
  
  chacl -b acl dacl pathname...
  
  chacl -d dacl pathname...
  
  chacl -R pathname...
  
  chacl -D pathname...
  
  chacl -B pathname...
  
  chacl -l pathname...
  
  chacl -r pathname...</code></pre><h2>DESCRIPTION</h2>
<p><i>chacl</i> is an IRIX-compatibility command, and is maintained for those users who are familiar with its use from either XFS or IRIX. Refer to the <b>SEE ALSO</b> section below for a description of tools which conform more closely to the (withdrawn draft) POSIX 1003.1e standard which describes Access Control Lists (ACLs).</p>
<p><i>chacl</i> changes the ACL(s) for a file or directory. The ACL(s) specified are applied to each file in the <b><i>pathname</i></b> arguments.</p>
<p>Each ACL is a string which is interpreted using the <i><a href="/docs/linux/man/3-acl_from_text/">acl_from_text</a></i>(3) routine. These strings are made up of comma separated clauses each of which is of the form, tag:name:perm. Where <b><i>tag</i></b> can be:</p>
<dl> 
<dt>&quot;user&quot; (or &quot;u&quot;)</dt> 
<dd>indicating that the entry is a &quot;user&quot; ACL entry.</dd> 
<dt>&quot;group&quot; (or &quot;g&quot;)</dt> 
<dd>indicating that the entry is a &quot;group&quot; ACL entry.</dd> 
<dt>&quot;other&quot; (or &quot;o&quot;)</dt> 
<dd>indicating that the entry is an &quot;other&quot; ACL entry.</dd> 
<dt>&quot;mask&quot; (or &quot;m&quot;)</dt> 
<dd>indicating that the entry is a &quot;mask&quot; ACL entry.</dd>
</dl>
<p><b><i>name</i></b> is a string which is the user or group name for the ACL entry. A null <b><i>name</i></b> in a user or group ACL entry indicates the file's owner or file's group. <b><i>perm</i></b> is the string &quot;rwx&quot; where each of the entries may be replaced by a &quot;-&quot; indicating no access of that type, e.g. &quot;r-x&quot;, &quot;--x&quot;, &quot;---&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Indicates that there are two ACLs to change, the first is the file access ACL and the second the directory default ACL.</dd> 
<dt><b>-d</b></dt> 
<dd>Used to set only the default ACL of a directory.</dd> 
<dt><b>-R</b></dt> 
<dd>Removes the file access ACL only.</dd> 
<dt><b>-D</b></dt> 
<dd>Removes directory default ACL only.</dd> 
<dt><b>-B</b></dt> 
<dd>Remove all ACLs.</dd> 
<dt><b>-l</b></dt> 
<dd>Lists the access ACL and possibly the default ACL associated with the specified files or directories. This option was added during the Linux port of XFS, and is not IRIX compatible.</dd> 
<dt><b>-r</b></dt> 
<dd>Set the access ACL recursively for each subtree rooted at <b><i>pathname</i></b>(s). This option was also added during the Linux port of XFS, and is not compatible with IRIX.</dd>
</dl> <h2>EXAMPLES</h2>
<p>A minimum ACL:</p>

<pre>  <b>chacl u::rwx,g::r-x,o::r-- file</b></pre>
<p>The file ACL is set so that the file's owner has &quot;rwx&quot;, the file's group has read and execute, and others have read only access to the file.</p>
<p>An ACL that is not a minimum ACL, that is, one that specifies a user or group other than the file's owner or owner's group, must contain a mask entry:</p>

<pre>  <b><i>chacl u::rwx,g::r-x,o::r--,u:bob:r--,m::r-x file1 file2</i></b></pre>
<p>To set the default and access ACLs on <b><i>newdir</i></b> to be the same as on <b><i>olddir</i></b>, you could type:</p>

<pre>  <b><i>chacl -b `chacl -l olddir | \</i></b>
<b><i>      sed -e 's/.*\[//' -e 's#/# #' -e 's/]$//'` newdir</i></b>
<b><i></i></b></pre> <h2>CAUTIONS</h2>
<p><i>chacl</i> can replace the existing ACL. To add or delete entries, you must first do <b><i>chacl -l</i></b> to get the existing ACL, and use the output to form the arguments to <i>chacl</i>.</p>
<p>Changing the permission bits of a file will change the file access ACL settings (see <i><a href="/docs/linux/man/1-chmod/">chmod</a></i>(1)). However, file creation mode masks (see <i><a href="/docs/linux/man/1-umask/">umask</a></i>(1)) will not affect the access ACL settings of files created using directory default ACLs.</p>
<p>ACLs are filesystem extended attributes and hence are not typically archived or restored using the conventional archiving utilities. See <i><a href="/docs/linux/man/5-attr/">attr</a></i>(5) for more information about extended attributes and see <i><a href="/docs/linux/man/8-xfsdump/">xfsdump</a></i>(8) for a method of backing them up under XFS.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-getfacl/">getfacl</a></b>(1), <b><a href="/docs/linux/man/1-setfacl/">setfacl</a></b>(1), <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b><a href="/docs/linux/man/1-umask/">umask</a></b>(1), <b><a href="/docs/linux/man/3-acl_from_text/">acl_from_text</a></b>(3), <b><a href="/docs/linux/man/5-acl/">acl</a></b>(5), <b><a href="/docs/linux/man/8-xfsdump/">xfsdump</a></b>(8)</p>
