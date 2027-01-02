---
title: "Rex::Commands::Mkfs(3)"
name: "rex-commands-mkfs"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-mkfs/"
description: "Rex::Commands::Mkfs – Create filesystems"
---

<p>Rex::Commands::Mkfs – Create filesystems</p> <h2>DESCRIPTION</h2>
<p>With this module you can create filesystems on existing partitions and logical volumes.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::Mkfs;</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>mkfs($devname, %option)</h3>
<p>Create a filesystem on device $devname.</p>

<pre> mkfs &quot;sda1&quot;,
   fstype =&gt; &quot;ext2&quot;,
   label  =&gt; &quot;mydisk&quot;;
 mkfs &quot;sda2&quot;,
   fstype =&gt; &quot;swap&quot;;
</pre>
