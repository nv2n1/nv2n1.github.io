---
title: "rofiles-fuse(1)"
name: "rofiles-fuse"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rofiles-fuse/"
description: "rofiles-fuse – Use FUSE to create a view where directories are writable, files are immutable"
---

<p>rofiles-fuse – Use FUSE to create a view where directories are writable, files are immutable</p> <h2>SYNOPSIS</h2>
<pre><code>rofiles-fuse SRCDIR MNTPOINT</code></pre><h2>DESCRIPTION</h2>
<p>Creating a checkout from an OSTree repository by default uses hard links, which means an in-place mutation to any file corrupts the repository and all checkouts. This can be problematic if one wishes to run arbitrary programs against such a checkout. For example, RPM %post scripts or equivalent.</p>
<p>In the case where one wants to create a tree commit derived from other content, using <b>rofiles-fuse</b> in concert with <b>ostree commit --link-checkout-speedup</b> (or the underlying API) can ensure that only new files are checksummed.</p> <h2>EXAMPLE: UPDATE AN OSTREE COMMIT</h2> <pre># Initialize a checkout and mount
$ ostree --repo=repo checkout somebranch branch-checkout
$ mkdir mnt
$ rofiles-fuse branch-checkout mnt
# Now, arbitrary changes to mnt/ are reflected in branch-checkout
$ echo somenewcontent &gt; mnt/anewfile
$ mkdir mnt/anewdir
$ rm mnt/someoriginalcontent -rf
# Commit and cleanup
$ fusermount -u mnt
$ ostree --repo=repo commit --link-checkout-speedup -b somebranch -s 'Commit new content' --tree=dir=branch-checkout
$ rm mnt branch-checkout -rf
	</pre> <h2>SEE ALSO</h2>
<p><b>ostree</b>(1)</p>
