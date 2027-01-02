---
title: "git-pw-bundle-update(1)"
name: "git-pw-bundle-update"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pw-bundle-update/"
description: "git-pw-bundle-update – Update a bundle."
---

<p>git-pw-bundle-update – Update a bundle.</p> <h2>SYNOPSIS</h2>
<pre><code>git-pw bundle update [OPTIONS] BUNDLE_ID</code></pre><h2>DESCRIPTION</h2>
<p>Update a bundle.</p>
<p> <br/> Update bundle BUNDLE_ID. If PATCH_IDs are specified, this will overwrite <br/> all patches in the bundle. Use 'bundle add' and 'bundle remove' to add or <br/> remove patches.</p>
<p> <br/> Requires API version 1.2 or greater.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--name</b> TEXT</dt> 
 
<dt><b>--patch</b> INTEGER</dt> 
<dd>Add the specified patch(es) to the bundle.</dd> 
<dt><b>--public</b> / --private</dt> 
<dd>Allow other users to view this bundle. If private, only you will be able to see this bundle.</dd> 
<dt><b>-f,</b> --format [simple|table|csv|yaml]</dt> 
<dd>Output format. Defaults to the value of 'git config pw.format' else 'table'.</dd>
</dl>
