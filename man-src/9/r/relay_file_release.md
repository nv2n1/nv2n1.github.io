---
title: "relay_file_release(9)"
name: "relay_file_release"
section: "9"
letter: "r"
url: "/docs/linux/man/9-relay_file_release/"
description: "relay_file_release - release file op for relay files"
---

relay_file_release - release file op for relay files

<h2>Synopsis</h2>

<pre><code>int relay_file_release(struct inode *inode, struct file *filp);</code></pre>

<h2>Arguments</h2>

<i>inode</i>
<dl><dd>the inode</dd></dl>
 

 <i>filp</i>
<dl><dd>the file</dd></dl>

<h2>Description</h2>

Decrements the channel refcount, as the filesystem is no longer using it.

<h2>Copyright</h2>


