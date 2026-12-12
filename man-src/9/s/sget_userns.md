---
title: "sget_userns(9)"
name: "sget_userns"
section: "9"
letter: "s"
url: "/docs/linux/man/9-sget_userns/"
description: "sget_userns - find or create a superblock"
---

sget_userns - find or create a superblock

<h2>Synopsis</h2>

<pre><code>struct super_block *sget_userns(struct file_system_type *type, int (*test)(struct super_block *, void *), int (*set)(struct super_block *, void *), int flags, struct user_namespace *user_ns, void *data);</code></pre>

<h2>Arguments</h2>

<i>type</i>
<dl><dd>filesystem type superblock should belong to</dd></dl>
 

 <i>test</i>
<dl><dd>comparison callback</dd></dl>
 

 <i>set</i>
<dl><dd>setup callback</dd></dl>
 

 <i>flags</i>
<dl><dd>mount flags</dd></dl>
 

 <i>user_ns</i>
<dl><dd>User namespace for the super_block</dd></dl>
 

 <i>data</i>
<dl><dd>argument to each of them</dd></dl>

<h2>Copyright</h2>


