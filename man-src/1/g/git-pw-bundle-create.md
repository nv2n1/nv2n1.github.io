---
title: "git-pw-bundle-create(1)"
name: "git-pw-bundle-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pw-bundle-create/"
description: "git-pw-bundle-create – Create a bundle."
---

<p>git-pw-bundle-create – Create a bundle.</p> <h2>SYNOPSIS</h2>
<pre><code>git-pw bundle create [OPTIONS] NAME PATCH_IDS...</code></pre><h2>DESCRIPTION</h2>
<p>Create a bundle.</p>
<p> <br/> Create a bundle with the given NAME and patches from PATCH_ID.</p>
<p> <br/> Requires API version 1.2 or greater.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--public</b> / --private</dt> 
<dd>Allow other users to view this bundle. If private, only you will be able to see this bundle.</dd> 
<dt><b>-f,</b> --format [simple|table|csv|yaml]</dt> 
<dd>Output format. Defaults to the value of 'git config pw.format' else 'table'.</dd>
</dl>
