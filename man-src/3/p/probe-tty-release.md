---
title: "probe::tty.release(3)"
name: "probe-tty-release"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-tty-release/"
description: "probe::tty.release – Called when the tty is closed"
---

<p>probe::tty.release – Called when the tty is closed</p> <h2>SYNOPSIS</h2>
<pre><code>tty.release </code></pre><h2>VALUES</h2>
<p><i>inode_state</i></p>
<p>the inode state</p>
<p><i>inode_flags</i></p>
<p>the inode flags</p>
<p><i>file_flags</i></p>
<p>the file flags</p>
<p><i>file_mode</i></p>
<p>the file mode</p>
<p><i>file_name</i></p>
<p>the file name</p>
<p><i>inode_number</i></p>
<p>the inode number</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tty</i>(3stap)</p>
