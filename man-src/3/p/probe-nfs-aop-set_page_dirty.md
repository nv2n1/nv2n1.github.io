---
title: "probe::nfs.aop.set_page_dirty(3)"
name: "probe-nfs-aop-set_page_dirty"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-aop-set_page_dirty/"
description: "probe::nfs.aop.set_page_dirty – NFS client marking page as dirty"
---

<p>probe::nfs.aop.set_page_dirty – NFS client marking page as dirty</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.aop.set_page_dirty </code></pre><h2>VALUES</h2>
<p><i>page_flag</i></p>
<p>page flags</p>
<p><i>__page</i></p>
<p>the address of page</p> <h2>DESCRIPTION</h2>
<p>This probe attaches to the generic __set_page_dirty_nobuffers function. Thus, this probe is going to fire on many other file systems in addition to the NFS client.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs</i>(3stap)</p>
