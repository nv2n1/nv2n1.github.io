---
title: "ostree-prune(1)"
name: "ostree-prune"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-prune/"
description: "ostree-prune – Search for unreachable objects"
---

<p>ostree-prune – Search for unreachable objects</p> <h2>SYNOPSIS</h2>
<pre><code>ostree prune [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>This searches for unreachable objects in the current repository. If unreachable objects are found, the command delete them to free space. If the <b>--no-prune</b> option is invoked, the command will just print unreachable objects and recommend deleting them.</p> <h2>OPTIONS</h2>
<p><b>--no-prune</b></p>
<p>Only display unreachable objects; don't delete.</p>
<p><b>--refs-only</b></p>
<p>Only compute reachability via refs.</p>
<p><b>--delete-commit</b>=COMMIT</p>
<p>Specify a COMMIT to delete.</p>
<p><b>--keep-younger-than</b>=DATE</p>
<p>All commits older than DATE will be pruned. The format of DATE is the same as that accepted by GNU date utility - for more information see info date.</p>
<p><b>--depth</b>=DEPTH</p>
<p>Only traverse DEPTH (integer) parents for each commit (default: -1=infinite).</p>
<p><b>--static-deltas-only</b>=DEPTH</p>
<p>This option may currently <i>only</i> be used in combination with <b>--delete-commit</b>. Previous versions of ostree silently accepted the option without that, and ignored it. However, there are desired use cases for pruning just static deltas (while retaining the commits), and it's likely at some point this option will be supported for use cases outside of just <b>--delete-commit</b>.</p>
<p><b>--commit-only</b></p>
<p>Only traverse and delete commit objects. This leaves orphaned meta and content objects, which can be cleaned up with another prune invocation. One may want to use this option to cheaply delete multiple commits, and then clean up with a more expensive prune at the end.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree prune</b></p>
 <pre>        Total objects: 25627
        No unreachable objects</pre>
