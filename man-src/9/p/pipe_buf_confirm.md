---
title: "pipe_buf_confirm(9)"
name: "pipe_buf_confirm"
section: "9"
letter: "p"
url: "/docs/linux/man/9-pipe_buf_confirm/"
description: "pipe_buf_confirm - verify contents of the pipe buffer"
---

pipe_buf_confirm - verify contents of the pipe buffer

<h2>Synopsis</h2>

<pre><code>int pipe_buf_confirm(struct pipe_inode_info *pipe, struct pipe_buffer *buf);</code></pre>

<h2>Arguments</h2>

<i>pipe</i>
<dl><dd>the pipe that the buffer belongs to</dd></dl>
 

 <i>buf</i>
<dl><dd>the buffer to confirm</dd></dl>

<h2>Copyright</h2>


