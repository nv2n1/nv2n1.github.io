---
title: "jfs_debugfs(8)"
name: "jfs_debugfs"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jfs_debugfs/"
description: "jfs_debugfs – shell-type JFS file system editor"
---

<p><code>jfs_debugfs</code> &#8211; shell-type JFS file system editor</p>
<h2>Synopsis</h2>
<p><code>jfs_debugfs</code> <i>device</i> </p>
<h2>Description</h2>
<p><code>jfs_debugfs</code> is a program which can be used to perform various low-level actions on a JFS formatted device. <i>device</i> is the special file name corresponding to the actual device to be edited (e.g.<code> /dev/hdb1</code>). <code>jfs_debugfs</code> must be run as root. </p>
<h2>Commands</h2>
<dl>
<dt><code>a[lter]</code><i> &lt;block&gt; &lt;offset&gt; &lt;hex_string&gt;</i></dt>
<dd>&nbsp;replaces the data located at the <i>&lt;offset&gt;</i> of <i>&lt;block&gt;</i> with <i>&lt;hex_string&gt;</i> </dd>
<p> <i>&lt;block&gt;</i> is the block number &#8211; given in decimal </p>
<p> <i>&lt;offset&gt;</i> is the offset within that block &#8211; given in hexadecimal </p>
<p> <i>&lt;hex_string&gt;</i> is an even-numbered string of hexadecimal digits to write to the disk </p>
<dt><code>b[tree]</code><i> &lt;block&gt; [&lt;offset&gt;]</i></dt>
<dd><code>* not implemented yet *</code><br/>
&nbsp;displays one node of the btree located at <i>&lt;offset&gt;</i> of <i>&lt;block&gt;</i> and enters a subcommand mode to navigate the btree </dd>
<p> <code>SUBCOMMANDS:</code><br/>
&nbsp;l&nbsp;=&gt;&nbsp;visit left sibling<br/>
&nbsp;m&nbsp;=&gt;&nbsp;modify current node<br/>
&nbsp;p&nbsp;=&gt;&nbsp;visit parent node<br/>
&nbsp;r&nbsp;=&gt;&nbsp;visit right sibling<br/>
&nbsp;[0-9]&nbsp;=&gt;&nbsp;visit the n&#8217;th child node<br/>
&nbsp;x&nbsp;=&gt;&nbsp;exit subcommand mode </p>
<dt><code>cb[blfsck]</code></dt>
<dd>&nbsp;displays the area used by ClearBadBlockList for communication with fsck </dd>
<p> <code>SUBCOMMANDS:</code><br/>
&nbsp;m&nbsp;=&gt;&nbsp;modify entries<br/>
&nbsp;x&nbsp;=&gt;&nbsp;exit subcommand mode </p>
<dt><code>dir[ectory]</code><i> &lt;inode_number&gt; [&lt;file_set&gt;]</i></dt>
<dd>&nbsp;displays the directory entries at <i>&lt;inode_number&gt;</i> and enters subcommand mode </dd>
<p> <i>&lt;inode_number&gt;</i> is the directory&#8217;s inode &#8211; given in decimal </p>
<p> <i>&lt;file_set&gt;</i> currently must be zero </p>
<p> <code>SUBCOMMANDS:</code><br/>
&nbsp;m&nbsp;=&gt;&nbsp;modify entries<br/>
&nbsp;x&nbsp;=&gt;&nbsp;exit subcommand mode </p>
<dt><code>d[isplay]</code><i> [&lt;block&gt; [&lt;offset&gt; [&lt;format&gt; [&lt;count&gt;]]]]</i></dt>
<dd>displays <i>&lt;count&gt;</i> objects located at the <i>&lt;offset&gt;</i> of <i>&lt;block&gt;</i> in <i>&lt;format&gt;</i> </dd>
<p> <i>&lt;block&gt;</i> is the block number &#8211; given in decimal </p>
<p> <i>&lt;offset&gt;</i> is the offset within <i>&lt;block&gt;</i> &#8211; given in hexadecimal </p>
<p> <i>&lt;format&gt;</i> is one of the following:<br/>
&nbsp;a&nbsp;=&gt;&nbsp;ascii<br/>
&nbsp;b&nbsp;=&gt;&nbsp;block allocation map<br/>
&nbsp;d&nbsp;=&gt;&nbsp;decimal<br/>
&nbsp;i&nbsp;=&gt;&nbsp;inode<br/>
&nbsp;I&nbsp;=&gt;&nbsp;inode allocation map<br/>
&nbsp;s&nbsp;=&gt;&nbsp;superblock<br/>
&nbsp;x&nbsp;=&gt;&nbsp;hexadecimal<br/>
&nbsp;X&nbsp;=&gt;&nbsp;extent allocation descriptor </p>
<p> <i>&lt;count&gt;</i> is the number of objects to display &#8211; given in decimal </p>
<dt><code>dm[ap]</code></dt>
<dd>&nbsp;displays aggregate disk&nbsp;(block)&nbsp;map </dd>
<p> <code>SUBCOMMANDS</code><br/>
&nbsp;m&nbsp;=&gt;&nbsp;modify map fields<br/>
&nbsp;f&nbsp;=&gt;&nbsp;display free count<br/>
&nbsp;t&nbsp;=&gt;&nbsp;display tree levels<br/>
&nbsp;x&nbsp;=&gt;&nbsp;exit subcommand mode </p>
<dt><code>dt[ree]</code><i> &lt;inode_number&gt; [&lt;file_set&gt;]</i></dt>
<dd>&nbsp;displays root of the directory btree located at <i>&lt;inode_number&gt;</i> and enters a subcommand mode to navigate the btree </dd>
<p> <i>&lt;inode_number&gt;</i> is the directory&#8217;s inode &#8211; given in decimal </p>
<p> <i>&lt;file_set&gt;</i> currently must be zero </p>
<p> <code>SUBCOMMANDS</code><br/>
&nbsp;l&nbsp;=&gt;&nbsp;visit left sibling<br/>
&nbsp;m&nbsp;=&gt;&nbsp;modify current node<br/>
&nbsp;p&nbsp;=&gt;&nbsp;visit parent node&nbsp;(not parent directory)<br/>
&nbsp;r&nbsp;=&gt;&nbsp;visit right sibling<br/>
&nbsp;[0-9]&nbsp;=&gt;&nbsp;visit the n&#8217;th child node<br/>
&nbsp;x&nbsp;=&gt;&nbsp;exit subcommand mode </p>
<dt><code>fsckw[sphdr]</code></dt>
<dd>&nbsp;displays the header of the fsck workspace in the aggregate </dd>
<p> <code>SUBCOMMANDS:</code><br/>
&nbsp;m&nbsp;=&gt;&nbsp;modify entries<br/>
&nbsp;x&nbsp;=&gt;&nbsp;exit subcommand mode </p>
<dt><code>h[elp]</code><i> [&lt;command&gt;]</i></dt>
<dd>&nbsp;displays help for <i>&lt;command&gt;</i><br/>
&nbsp;if no command is given, all possible commands are displayed </dd>
<dt><code>ia[g]</code><i> [&lt;IAG_number&gt;] [a | s | &lt;file_set&gt;]</i></dt>
<dd>&nbsp;displays IAG information for <i>&lt;IAG_number&gt;</i> and enters subcommand mode </dd>
<p> <i>&lt;IAG_number&gt;</i> is given in decimal </p>
<p> <i>a</i> is to use the primary aggregate inode table </p>
<p> <i>s</i> is to use the secondary aggregate inode table </p>
<p> <i>&lt;file_set&gt;</i> currently must be zero </p>
<p> <code>SUBCOMMANDS</code><br/>
&nbsp;e&nbsp;=&gt;&nbsp;display/modify inode extents map<br/>
&nbsp;m&nbsp;=&gt;&nbsp;modify IAG<br/>
&nbsp;p&nbsp;=&gt;&nbsp;display/modify persistent map<br/>
&nbsp;w&nbsp;=&gt;&nbsp;display/modify working map<br/>
&nbsp;x&nbsp;=&gt;&nbsp;exit subcommand mode </p>
<dt><code>i[node]</code><i> [&lt;inode_number&gt;] [a | s | &lt;file_set&gt;]</i></dt>
<dd>&nbsp;displays inode information for <i>&lt;inode_number&gt;</i> and enters subcommand mode </dd>
<p> <i>&lt;inode_number&gt;</i> is given in decimal </p>
<p> <i>a</i> is to use the primary aggregate inode table </p>
<p> <i>s</i> is to use the secondary aggregate inode table </p>
<p> <i>&lt;file_set&gt;</i> currently must be zero </p>
<p> <code>SUBCOMMANDS</code><br/>
&nbsp;a&nbsp;=&gt;&nbsp;display/modify inode&#8217;s ACL<br/>
&nbsp;m&nbsp;=&gt;&nbsp;modify inode<br/>
&nbsp;x&nbsp;=&gt;&nbsp;exit subcommand mode </p>
<dt><code>logs[uper]</code></dt>
<dd>&nbsp;displays the journal log superblock and enters subcommand mode </dd>
<p> <code>SUBCOMMANDS</code><br/>
&nbsp;m&nbsp;=&gt;&nbsp;modify journal log superblock<br/>
&nbsp;x&nbsp;=&gt;&nbsp;exit subcommand mode </p>
<dt><code>q[uit]</code></dt>
<dd>&nbsp;exits jfs_debugfs </dd>
<dt><code>se[t]</code><i> [&lt;variable&gt; &lt;value&gt;]</i></dt>
<dd><code>* not implemented yet *</code><br/>
&nbsp;set user-defined <i>&lt;variable&gt;</i> to <i>&lt;value&gt;</i><br/>
&nbsp;if no arguments are given, displays all set variables </dd>
<p> <i>&lt;variable&gt;</i> must begin with an alphabetic character </p>
<dt><code>su[perblock]</code><i> [p | s]</i></dt>
<dd>&nbsp;displays superblock data </dd>
<p> <i>p</i> displays the primary superblock </p>
<p> <i>s</i> displays the secondary superblock </p>
<p> <code>SUBCOMMANDS:</code><br/>
&nbsp;m&nbsp;=&gt;&nbsp;modify entries<br/>
&nbsp;x&nbsp;=&gt;&nbsp;exit subcommand mode </p>
<dt><code>s2p[erblock]</code><i> [p | s]</i></dt>
<dd>&nbsp;displays alternate superblock data </dd>
<p> <i>p</i> displays the primary superblock </p>
<p> <i>s</i> displays the secondary superblock </p>
<p> <code>SUBCOMMANDS:</code><br/>
&nbsp;m&nbsp;=&gt;&nbsp;modify entries<br/>
&nbsp;x&nbsp;=&gt;&nbsp;exit subcommand mode </p>
<dt><code>u[nset]</code><i> &lt;variable&gt;</i></dt>
<dd><code>* not implemented yet *</code><br/>
&nbsp;deletes user-defined <i>&lt;variable&gt;</i> </dd>
<dt><code>xt[ree]</code><i> &lt;inode_number&gt; [&lt;file_set&gt;]</i></dt>
<dd>&nbsp;displays root of the non-directory btree located at <i>&lt;inode_number&gt;</i> and enters a subcommand mode to navigate the btree </dd>
<p> <i>&lt;inode_number&gt;</i> is the directory&#8217;s inode &#8211; given in decimal </p>
<p> <i>&lt;file_set&gt;</i> currently must be zero </p>
<p> <code>SUBCOMMANDS</code><br/>
&nbsp;l&nbsp;=&gt;&nbsp;visit left sibling<br/>
&nbsp;m&nbsp;=&gt;&nbsp;modify current node<br/>
&nbsp;p&nbsp;=&gt;&nbsp;visit parent node&nbsp;(not parent directory)<br/>
&nbsp;r&nbsp;=&gt;&nbsp;visit right sibling<br/>
&nbsp;[0-9]&nbsp;=&gt;&nbsp;visit the n&#8217;th child node<br/>
&nbsp;x&nbsp;=&gt;&nbsp;exit subcommand mode </p>
</dl>
<h2>Reporting Bugs</h2>
<p>If you find a bug in <code>JFS</code> or <code>jfs_debugfs</code>, please report it via the bug tracking system (&quot;Report Bugs&quot; section) of the JFS project web site: </p>
<pre><a rel="nofollow" href="http://jfs.sourceforge.net/">http://jfs.sourceforge.net/</a></pre>
<p>Please send as much pertinent information as possible, including the complete output of running <code>jfs_fsck</code> with the <code>-v</code> and <code>-n</code> options on the JFS device.</p>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/8-jfs_fsck/">jfs_fsck</a></code>(8), <code><a href="/docs/linux/man/8-jfs_mkfs/">jfs_mkfs</a></code>(8), <code><a href="/docs/linux/man/8-jfs_fscklog/">jfs_fscklog</a></code>(8), <code><a href="/docs/linux/man/8-jfs_logdump/">jfs_logdump</a></code>(8), <code><a href="/docs/linux/man/8-jfs_tune/">jfs_tune</a></code>(8), </p>
<h2>Authors</h2>
<pre>Barry Arndt (barndt [at] us.ibm.com)
William Braswell, Jr.</pre>
<p><code>jfs_debugfs</code> is maintained by IBM. </p>
<pre>See the JFS project web site for more details:
<a rel="nofollow" href="http://jfs.sourceforge.net/">http://jfs.sourceforge.net/</a></pre>
