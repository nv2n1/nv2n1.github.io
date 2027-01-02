---
title: "git-pw-patch-update(1)"
name: "git-pw-patch-update"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pw-patch-update/"
description: "git-pw-patch-update – Update one or more patches."
---

<p>git-pw-patch-update – Update one or more patches.</p> <h2>SYNOPSIS</h2>
<pre><code>git-pw patch update [OPTIONS] PATCH_IDS...</code></pre><h2>DESCRIPTION</h2>
<p>Update one or more patches.</p>
<p> <br/> Updates one or more Patches on the Patchwork instance. Some operations may <br/> require admin or maintainer permissions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--commit-ref</b> COMMIT_REF</dt> 
<dd>Set the patch commit reference hash</dd> 
<dt><b>--state</b> STATE</dt> 
<dd>Set the patch state. Should be a slugified representation of a state. The available states are instance dependant and can be configured using 'git config pw.states'.</dd> 
<dt><b>--delegate</b> DELEGATE</dt> 
<dd>Set the patch delegate. Should be unique user identifier: either a username or a user's email address.</dd> 
<dt><b>--archived</b> ARCHIVED</dt> 
<dd>Set the patch archived state.</dd> 
<dt><b>-f,</b> --format [simple|table|csv|yaml]</dt> 
<dd>Output format. Defaults to the value of 'git config pw.format' else 'table'.</dd>
</dl>
