---
title: "ostree-fsck(1)"
name: "ostree-fsck"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-fsck/"
description: "ostree-fsck – Check the repository for consistency"
---

<p>ostree-fsck – Check the repository for consistency</p> <h2>SYNOPSIS</h2>
<pre><code>ostree fsck [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>Checks the repository to verify the content integrity of commit objects. Looks for missing and corrupted objects and metadata, and validates directory structure and metadata.</p> <h2>OPTIONS</h2>
<p><b>--quiet</b>,<b>-q</b></p>
<p>Only print error messages.</p>
<p><b>--delete</b></p>
<p>Remove corrupted objects.</p>
<p><b>--add-tombstones</b></p>
<p>Add tombstone commit for referenced but missing commits.</p>
<p><b>--verify-bindings</b></p>
<p>Verify that the commits pointed to by each ref have that ref in the binding set. You should usually add this option; it only defaults to off for backwards compatibility.</p>
<p><b>--verify-back-refs</b></p>
<p>Verify that all the refs listed in a commit’s ref-bindings point to that commit. This cannot be used in repositories where the target of refs is changed over time as new commits are added, but can be used in repositories which are regenerated from scratch for each commit. Implies --verify-bindings as well.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree fsck</b></p>
 <pre>        Enumerating objects...
        Verifying content integrity of of 2 commit objects
        0/2572 objects
        2571/2572 objects</pre>
