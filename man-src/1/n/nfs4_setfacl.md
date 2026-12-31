---

title: "nfs4_setfacl(1)"
name: "nfs4_setfacl"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfs4_setfacl/"
description: "nfs4_setfacl, nfs4_editfacl – manipulate NFSv4 file/directory access control lists"
---

<p>nfs4_setfacl, nfs4_editfacl – manipulate NFSv4 file/directory access control lists</p> <h2>SYNOPSIS</h2>
<pre><code>nfs4_setfacl [OPTIONS] COMMAND file...
nfs4_editfacl [OPTIONS] file...</code></pre><h2>DESCRIPTION</h2>
<p><b>nfs4_setfacl</b> manipulates the NFSv4 Access Control List (ACL) of one or more <i>files</i> (or directories), provided they are on a mounted NFSv4 filesystem which supports ACLs.</p>
<p><b>nfs4_editfacl</b> is equivalent to <b>nfs4_setfacl -e</b>.</p>
<p>Refer to the <b><a href="/docs/linux/man/5-nfs4_acl/">nfs4_acl</a></b>(5) manpage for information about NFSv4 ACL terminology and syntax.</p> <h3>COMMANDS</h3>
<dl> 
<dt><b>-a </b><i>acl_spec</i></dt> 
<dd>add the ACEs from <i>acl_spec</i> to <i>file</i>'s ACL. ACEs are inserted starting at the default position 1 of <i>file</i>'s ACL.</dd> 
<dt><b>-A </b><i>acl_file</i> </dt> 
<dd>add the ACEs from the acl_spec in <i>acl_file</i> to <i>file</i>'s ACL. ACEs are inserted starting at the default position 1 of <i>file</i>'s ACL.</dd> 
<dt><b>-x </b><i>acl_spec </i></dt> 
<dd>delete ACEs matched from <i>acl_spec</i> from <i>file</i>'s ACL. Note that the ordering of the ACEs in <i>acl_spec</i> does not matter.</dd> 
<dt><b>-X </b><i>acl_file</i></dt> 
<dd>delete ACEs matched from the acl_spec in <i>acl_file</i> from <i>file</i>'s ACL. Note that the ordering of the ACEs in the acl_spec does not matter.</dd> 
<dt><b>-i </b><i><i>index</i></i></dt> 
<dd>ACEs are inserted or deleted starting at the <i>index</i>th position (DEFAULT: 1) of file's ACL. It can be used only with the add or delete action.</dd> 
<dt><b>-s </b><i>acl_spec</i></dt> 
<dd>set <i>file</i>'s ACL to <i>acl_spec</i>.</dd> 
<dt><b>-S </b><i>acl_file</i></dt> 
<dd>set <i>file</i>'s ACL to the acl_spec in <i>acl_file</i>.</dd> 
<dt><b>-e</b>,<b> --edit</b></dt> 
<dd>edit <i>file</i>'s ACL in the editor defined in the EDITOR environment variable (DEFAULT: <b><a href="/docs/linux/man/1-vi/">vi</a></b>(1)) and set the resulting ACL upon a clean exit, assuming changes made in the editor were saved. Note that if multiple <i>files</i> are specified, the editor will be serially invoked once per <i>file</i>.</dd> 
<dt><b>-m </b><i>from_ace to_ace</i></dt> 
<dd>modify <i>file</i>'s ACL in-place by replacing <i>from_ace</i> with <i>to_ace</i>.</dd> 
<dt><b>-?</b>, <b>-h</b>, <b>--help</b></dt> 
<dd>display help text and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>display this program's version and exit.</dd>
</dl>
<p>NOTE: if '-' is given as the <i>acl_file</i> with the <b>-A</b>/<b>-X</b>/<b>-S</b> flags, the acl_spec will be read from stdin.</p> <h3>OPTIONS</h3>
<dl> 
<dt><b>-R</b>,<b> --recursive</b></dt> 
<dd>recursively apply to a directory's files and subdirectories. Similar to <b><a href="/docs/linux/man/1-setfacl/">setfacl</a></b>(1), the default behavior is to follow symlinks given on the command line and to skip symlinks encountered while recursing through directories.</dd> 
<dt><b>-L</b>,<b> --logical</b></dt> 
<dd>in conjunction with <b>-R</b>/<b>--recursive</b>, a logical walk follows all symbolic links.</dd> 
<dt><b>-P</b>,<b> --physical</b></dt> 
<dd>in conjunction with <b>-R</b>/<b>--recursive</b>, a physical walk skips all symbolic links.</dd> 
<dt><b>--dacl</b>	</dt> 
<dd>acts on the dacl only. This functionality is only available if the server supports NFSv4 minor version 1 or newer.</dd> 
<dt><b>--sacl</b>	</dt> 
<dd>acts on the sacl only. This functionality is only available if the server supports NFSv4 minor version 1 or newer.</dd> 
<dt><b>--test	</b></dt> 
<dd>display results of <b>COMMAND</b>, but do not save changes.  </dd>
</dl> <h2>PERMISSIONS ALIASES</h2>
<p>With <b>nfs4_setfacl</b>, one can use simple abbreviations (&quot;aliases&quot;) to express generic &quot;read&quot; (<b>R</b>), generic &quot;write&quot; (<b>W</b>), and generic &quot;execute&quot; (<b>X</b>) <i>permissions</i>, familiar from the POSIX mode bits used by, e.g., <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1). To use these aliases, one can put them in the <i>permissions</i> field of an NFSv4 ACE and <b>nfs4_setfacl</b> will convert them: an <b>R</b> is expanded to <b>rntcy</b>, a <b>W</b> is expanded to <b>watTNcCy</b> (with <b>D</b> added to directory ACEs), and an <b>X</b> is expanded to <b>xtcy</b>. Please refer to the <b><a href="/docs/linux/man/5-nfs4_acl/">nfs4_acl</a></b>(5) manpage for information on specific NFSv4 ACE <i>permissions</i>.</p>
<p>For example, if one wanted to grant generic &quot;read&quot; and &quot;write&quot; access on a file, the NFSv4 <i>permissions</i> field would normally contain something like <b>rwatTnNcCy</b>. Instead, one might use aliases to accomplish the same goal with <b>RW</b>.</p>
<p>The two <i>permissions</i> not included in any of the aliases are <b>d</b> (delete) and <b>o</b> (write-owner). However, they can still be used: e.g., a <i>permissions</i> field consisting of <b>Wdo</b> expresses generic &quot;write&quot; access as well as the ability to delete and change ownership.</p> <h2>EXAMPLES</h2>
<p>Assume that the file `foo' has the following NFSv4 ACL for the following examples:</p> <pre>A::OWNER@:rwatTnNcCy
D::OWNER@:x
A:g:GROUP@:rtncy
D:g:GROUP@:waxTC
A::EVERYONE@:rtncy
D::EVERYONE@:waxTC</pre> <dl> 
<dt>-</dt> 
<dd>add ACE granting `alice@nfsdomain.org' generic &quot;read&quot; and &quot;execute&quot; access (defaults to prepending ACE to ACL): <br/> $ nfs4_setfacl -a A::alice@nfsdomain.org:rxtncy foo</dd> 
<dt>-</dt> 
<dd>add the same ACE as above, but using aliases: <br/> $ nfs4_setfacl -a A::alice@nfsdomain.org:RX foo</dd> 
<dt>-</dt> 
<dd>add the same ACE as above, at index 2: <br/> $ nfs4_setfacl -i 2 -a A::alice@nfsdomain.org:RX foo</dd> 
<dt>-</dt> 
<dd>edit existing ACL in a text editor and set modified ACL on clean save/exit: <br/> $ nfs4_setfacl -e foo</dd> 
<dt>-</dt> 
<dd>set ACL (overwrites original) to contents of a <i>spec_file</i> named `newacl.txt': <br/> $ nfs4_setfacl -S newacl.txt foo</dd> 
<dt>-</dt> 
<dd>recursively set the ACLs of all files and subdirectories in the current directory, skipping all symlinks encountered, to the ACL contained in the <i>spec_file</i> named `newacl.txt': <br/> $ nfs4_setfacl -R -P -S newacl.txt *</dd> 
<dt>-</dt> 
<dd>delete the first ACE, but only print the resulting ACL (does not save changes): <br/> $ nfs4_setfacl --test -x 1 foo</dd> 
<dt>-</dt> 
<dd>delete the last two ACEs above: <br/> $ nfs4_setfacl -x A::EVERYONE@rtncy,D::EVERYONE@:waxTC foo</dd> 
<dt>-</dt> 
<dd>modify (in-place) the second ACE above: <br/> $ nfs4_setfacl -m D::OWNER@:x D::OWNER@:xo foo</dd> 
<dt>-</dt> 
<dd>set ACLs of `bar' and `frobaz' to ACL of `foo': <br/> $ nfs4_getfacl foo | nfs4_setfacl -S - bar frobaz</dd>
</dl> <h2>AUTHORS</h2>
<p><b>nfs4_setfacl</b> was written by people at CITI, the Center for Information Technology Integration (<i>http://www.citi.umich.edu</i>). This manpage was written by David Richter.</p> <h2>CONTACT</h2>
<p>Please send bug reports, feature requests, and comments to &lt;<i>linux-nfs@vger.kernel.org</i>&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nfs4_getfacl/">nfs4_getfacl</a></b>(1), <b><a href="/docs/linux/man/5-nfs4_acl/">nfs4_acl</a></b>(5), <i>RFC3530</i> (NFSv4.0), NFSv4.1 Minor Version Draft.</p>
