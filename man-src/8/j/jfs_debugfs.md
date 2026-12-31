---
title: "jfs_debugfs(8)"
name: "jfs_debugfs"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jfs_debugfs/"
description: "jfs_debugfs – shell-type JFS file system editor"
---

<p><b>jfs_debugfs</b> - shell-type JFS file system editor</p>
 <h2>SYNOPSIS</h2>
<pre><code>jfs_debugfs device</code></pre><h2>DESCRIPTION</h2>
<p><b>jfs_debugfs</b> is a program which can be used to perform various low-level actions on a JFS formatted device.</p>
<p><i>device</i> is the special file name corresponding to the actual device to be edited (e.g.<b> /dev/hdb1</b>).</p>
<p><b>jfs_debugfs</b> must be run as root.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>a[lter]</b><i> &lt;block&gt; &lt;offset&gt; &lt;hex_string&gt;</i></dt> 
<dd>replaces the data located at the <i>&lt;offset&gt;</i> of <i>&lt;block&gt;</i> with <i>&lt;hex_string&gt;</i> <p><i>&lt;block&gt;</i> is the block number - given in decimal</p> <p><i>&lt;offset&gt;</i> is the offset within that block - given in hexadecimal</p> <p><i>&lt;hex_string&gt;</i> is an even-numbered string of hexadecimal digits to write to the disk</p>  </dd> 
<dt><b>b[tree]</b><i> &lt;block&gt; [&lt;offset&gt;]</i></dt> 
<dd><b>* not implemented yet *</b> <br/> displays one node of the btree located at <i>&lt;offset&gt;</i> of <i>&lt;block&gt;</i> and enters a subcommand mode to navigate the btree <p><b>SUBCOMMANDS:</b> <br/> l =&gt; visit left sibling <br/> m =&gt; modify current node <br/> p =&gt; visit parent node <br/> r =&gt; visit right sibling <br/> [0-9] =&gt; visit the n'th child node <br/> x =&gt; exit subcommand mode</p>  </dd> 
<dt><b>cb[blfsck]</b></dt> 
<dd>displays the area used by ClearBadBlockList for communication with fsck <p><b>SUBCOMMANDS:</b> <br/> m =&gt; modify entries <br/> x =&gt; exit subcommand mode</p>  </dd> 
<dt><b>dir[ectory]</b><i> &lt;inode_number&gt; [&lt;file_set&gt;]</i></dt> 
<dd>displays the directory entries at <i>&lt;inode_number&gt;</i> and enters subcommand mode <p><i>&lt;inode_number&gt;</i> is the directory's inode - given in decimal</p> <p><i>&lt;file_set&gt;</i> currently must be zero</p> <p><b>SUBCOMMANDS:</b> <br/> m =&gt; modify entries <br/> x =&gt; exit subcommand mode</p>  </dd> 
<dt><b>d[isplay]</b><i> [&lt;block&gt; [&lt;offset&gt; [&lt;format&gt; [&lt;count&gt;]]]]</i></dt> 
<dd>displays <i>&lt;count&gt;</i> objects located at the <i>&lt;offset&gt;</i> of <i>&lt;block&gt;</i> in <i>&lt;format&gt;</i> <p><i>&lt;block&gt;</i> is the block number - given in decimal</p> <p><i>&lt;offset&gt;</i> is the offset within <i>&lt;block&gt;</i> - given in hexadecimal</p> <p><i>&lt;format&gt;</i> is one of the following: <br/> a =&gt; ascii <br/> b =&gt; block allocation map <br/> d =&gt; decimal <br/> i =&gt; inode <br/> I =&gt; inode allocation map <br/> s =&gt; superblock <br/> x =&gt; hexadecimal <br/> X =&gt; extent allocation descriptor</p> <p><i>&lt;count&gt;</i> is the number of objects to display - given in decimal</p>  </dd> 
<dt><b>dm[ap]</b></dt> 
<dd>displays aggregate disk (block) map <p><b>SUBCOMMANDS</b> <br/> m =&gt; modify map fields <br/> f =&gt; display free count <br/> t =&gt; display tree levels <br/> x =&gt; exit subcommand mode</p>  </dd> 
<dt><b>dt[ree]</b><i> &lt;inode_number&gt; [&lt;file_set&gt;]</i></dt> 
<dd>displays root of the directory btree located at <i>&lt;inode_number&gt;</i> and enters a subcommand mode to navigate the btree <p><i>&lt;inode_number&gt;</i> is the directory's inode - given in decimal</p> <p><i>&lt;file_set&gt;</i> currently must be zero</p> <p><b>SUBCOMMANDS</b> <br/> l =&gt; visit left sibling <br/> m =&gt; modify current node <br/> p =&gt; visit parent node (not parent directory) <br/> r =&gt; visit right sibling <br/> [0-9] =&gt; visit the n'th child node <br/> x =&gt; exit subcommand mode</p>  </dd> 
<dt><b>fsckw[sphdr]</b></dt> 
<dd>displays the header of the fsck workspace in the aggregate <p><b>SUBCOMMANDS:</b> <br/> m =&gt; modify entries <br/> x =&gt; exit subcommand mode</p>  </dd> 
<dt><b>h[elp]</b><i> [&lt;command&gt;]</i></dt> 
<dd>displays help for <i>&lt;command&gt;</i> <br/> if no command is given, all possible commands are displayed  </dd> 
<dt><b>ia[g]</b><i> [&lt;IAG_number&gt;] [a | s | &lt;file_set&gt;]</i></dt> 
<dd>displays IAG information for <i>&lt;IAG_number&gt;</i> and enters subcommand mode <p><i>&lt;IAG_number&gt;</i> is given in decimal</p> <p><i>a</i> is to use the primary aggregate inode table</p> <p><i>s</i> is to use the secondary aggregate inode table</p> <p><i>&lt;file_set&gt;</i> currently must be zero</p> <p><b>SUBCOMMANDS</b> <br/> e =&gt; display/modify inode extents map <br/> m =&gt; modify IAG <br/> p =&gt; display/modify persistent map <br/> w =&gt; display/modify working map <br/> x =&gt; exit subcommand mode</p>  </dd> 
<dt><b>i[node]</b><i> [&lt;inode_number&gt;] [a | s | &lt;file_set&gt;]</i></dt> 
<dd>displays inode information for <i>&lt;inode_number&gt;</i> and enters subcommand mode <p><i>&lt;inode_number&gt;</i> is given in decimal</p> <p><i>a</i> is to use the primary aggregate inode table</p> <p><i>s</i> is to use the secondary aggregate inode table</p> <p><i>&lt;file_set&gt;</i> currently must be zero</p> <p><b>SUBCOMMANDS</b> <br/> a =&gt; display/modify inode's ACL <br/> m =&gt; modify inode <br/> x =&gt; exit subcommand mode</p>  </dd> 
<dt><b>logs[uper]</b></dt> 
<dd>displays the journal log superblock and enters subcommand mode <p><b>SUBCOMMANDS</b> <br/> m =&gt; modify journal log superblock <br/> x =&gt; exit subcommand mode</p>  </dd> 
<dt><b>q[uit]</b></dt> 
<dd>exits jfs_debugfs  </dd> 
<dt><b>se[t]</b><i> [&lt;variable&gt; &lt;value&gt;]</i></dt> 
<dd><b>* not implemented yet *</b> <br/> set user-defined <i>&lt;variable&gt;</i> to <i>&lt;value&gt;</i> <br/> if no arguments are given, displays all set variables <p><i>&lt;variable&gt;</i> must begin with an alphabetic character</p>  </dd> 
<dt><b>su[perblock]</b><i> [p | s]</i></dt> 
<dd>displays superblock data <p><i>p</i> displays the primary superblock</p> <p><i>s</i> displays the secondary superblock</p> <p><b>SUBCOMMANDS:</b> <br/> m =&gt; modify entries <br/> x =&gt; exit subcommand mode</p>  </dd> 
<dt><b>s2p[erblock]</b><i> [p | s]</i></dt> 
<dd>displays alternate superblock data <p><i>p</i> displays the primary superblock</p> <p><i>s</i> displays the secondary superblock</p> <p><b>SUBCOMMANDS:</b> <br/> m =&gt; modify entries <br/> x =&gt; exit subcommand mode</p>  </dd> 
<dt><b>u[nset]</b><i> &lt;variable&gt;</i></dt> 
<dd><b>* not implemented yet *</b> <br/> deletes user-defined <i>&lt;variable&gt;</i>  </dd> 
<dt><b>xt[ree]</b><i> &lt;inode_number&gt; [&lt;file_set&gt;]</i></dt> 
<dd>displays root of the non-directory btree located at <i>&lt;inode_number&gt;</i> and enters a subcommand mode to navigate the btree <p><i>&lt;inode_number&gt;</i> is the directory's inode - given in decimal</p> <p><i>&lt;file_set&gt;</i> currently must be zero</p> <p><b>SUBCOMMANDS</b> <br/> l =&gt; visit left sibling <br/> m =&gt; modify current node <br/> p =&gt; visit parent node (not parent directory) <br/> r =&gt; visit right sibling <br/> [0-9] =&gt; visit the n'th child node <br/> x =&gt; exit subcommand mode</p>  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>If you find a bug in <b>JFS</b> or <b>jfs_debugfs</b>, please report it via the bug tracking system (&quot;Report Bugs&quot; section) of the JFS project web site:</p>
<pre>http://jfs.sourceforge.net/</pre>
<p>Please send as much pertinent information as possible, including the complete output of running <b>jfs_fsck</b> with the <b>-v</b> and <b>-n</b> options on the JFS device.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-jfs_fsck/">jfs_fsck</a></b>(8), <b><a href="/docs/linux/man/8-jfs_mkfs/">jfs_mkfs</a></b>(8), <b><a href="/docs/linux/man/8-jfs_fscklog/">jfs_fscklog</a></b>(8), <b><a href="/docs/linux/man/8-jfs_logdump/">jfs_logdump</a></b>(8), <b><a href="/docs/linux/man/8-jfs_tune/">jfs_tune</a></b>(8),</p>
 <h2>AUTHORS</h2>
<pre>Barry Arndt  (barndt@us.ibm.com)
William Braswell, Jr.
</pre>
<p><b>jfs_debugfs</b> is maintained by IBM.</p>
<pre>See the JFS project web site for more details:
http://jfs.sourceforge.net/</pre>
