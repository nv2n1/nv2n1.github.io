---
title: "splice_from_pipe(9)"
name: "splice_from_pipe"
section: "9"
letter: "s"
url: "/docs/linux/man/9-splice_from_pipe/"
description: "splice_from_pipe – splice data from a pipe to a file"
---

<p>splice_from_pipe &#8211; splice data from a pipe to a file</p>
<h2>Synopsis</h2>
<dl>
<dt> <code>ssize_t splice_from_pipe(struct pipe_inode_info&nbsp;*&nbsp;</code><i>pipe</i><code>, struct file&nbsp;*&nbsp;</code><i>out</i><code>, loff_t&nbsp;*&nbsp;</code><i>ppos</i><code>, size_t&nbsp;</code><i>len</i><code>, unsigned int&nbsp;</code><i>flags</i><code>, splice_actor&nbsp;*&nbsp;</code><i>actor</i><code>);</code></dt></dl>
<h2>Arguments</h2>
<p><i>pipe</i></p>
<dl>
<dd>pipe to splice from</dd></dl>
<p> <i>out</i></p>
<dl>
<dd>file to splice to</dd></dl>
<p> <i>ppos</i></p>
<dl>
<dd>position in <i>out</i></dd></dl>
<p> <i>len</i></p>
<dl>
<dd>how many bytes to splice</dd></dl>
<p> <i>flags</i></p>
<dl>
<dd>splice modifier flags</dd></dl>
<p> <i>actor</i></p>
<dl>
<dd>handler that splices the data</dd></dl>
<h2>Description</h2>
<p>See __splice_from_pipe. This function locks the pipe inode, otherwise it&#8217;s identical to <code>__splice_from_pipe</code>.</p>
<h2>Copyright</h2>
