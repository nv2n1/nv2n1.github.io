---
title: "git-pw-bundle(1)"
name: "git-pw-bundle"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pw-bundle/"
description: "git-pw-bundle – Interact with bundles."
---

<p>git-pw-bundle – Interact with bundles.</p> <h2>SYNOPSIS</h2>
<pre><code>git-pw bundle [OPTIONS] COMMAND [ARGS]...</code></pre><h2>DESCRIPTION</h2>
<p>Interact with bundles.</p>
<p> <br/> Bundles are custom, user-defined groups of patches. Bundles can be <br/> used to keep patch lists, preserving order, for future inclusion in <br/> a tree. There's no restriction of number of patches and they don't <br/> even need to be in the same project. A single patch also can be <br/> part of multiple bundles at the same time. An example of Bundle <br/> usage would be keeping track of the Patches that are ready for <br/> merge to the tree.</p>
 <h2>COMMANDS</h2>
<p><b>apply</b> <br/> Apply bundle. <br/> See <b>git-pw bundle-apply(1)</b> for full documentation on the <b>apply</b> command.</p>
<p><b>show</b> <br/> Show information about bundle. <br/> See <b>git-pw bundle-show(1)</b> for full documentation on the <b>show</b> command.</p>
<p><b>download</b> <br/> Download bundle in mbox format. <br/> See <b>git-pw bundle-download(1)</b> for full documentation on the <b>download</b> command.</p>
<p><b>list</b> <br/> List bundles. <br/> See <b>git-pw bundle-list(1)</b> for full documentation on the <b>list</b> command.</p>
<p><b>create</b> <br/> Create a bundle. <br/> See <b>git-pw bundle-create(1)</b> for full documentation on the <b>create</b> command.</p>
<p><b>update</b> <br/> Update a bundle. <br/> See <b>git-pw bundle-update(1)</b> for full documentation on the <b>update</b> command.</p>
<p><b>delete</b> <br/> Delete a bundle. <br/> See <b>git-pw bundle-delete(1)</b> for full documentation on the <b>delete</b> command.</p>
<p><b>add</b> <br/> Add one or more patches to a bundle. <br/> See <b>git-pw bundle-add(1)</b> for full documentation on the <b>add</b> command.</p>
<p><b>remove</b> <br/> Remove one or more patches from a bundle. <br/> See <b>git-pw bundle-remove(1)</b> for full documentation on the <b>remove</b> command.</p>
