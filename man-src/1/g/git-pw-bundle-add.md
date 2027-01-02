---
title: "git-pw-bundle-add(1)"
name: "git-pw-bundle-add"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pw-bundle-add/"
description: "git-pw-bundle-add – Add one or more patches to a bundle."
---

<p>git-pw-bundle-add – Add one or more patches to a bundle.</p> <h2>SYNOPSIS</h2>
<pre><code>git-pw bundle add [OPTIONS] BUNDLE_ID PATCH_IDS...</code></pre><h2>DESCRIPTION</h2>
<p>Add one or more patches to a bundle.</p>
<p> <br/> Append the provided PATCH_IDS to bundle BUNDLE_ID.</p>
<p> <br/> Requires API version 1.2 or greater.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f,</b> --format [simple|table|csv|yaml]</dt> 
<dd>Output format. Defaults to the value of 'git config pw.format' else 'table'.</dd>
</dl>
