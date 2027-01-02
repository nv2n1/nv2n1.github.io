---
title: "git-pw-patch-apply(1)"
name: "git-pw-patch-apply"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pw-patch-apply/"
description: "git-pw-patch-apply – Apply patch."
---

<p>git-pw-patch-apply – Apply patch.</p> <h2>SYNOPSIS</h2>
<pre><code>git-pw patch apply [OPTIONS] PATCH_ID [ARGS]...</code></pre><h2>DESCRIPTION</h2>
<p>Apply patch.</p>
<p> <br/> Apply a patch locally using the 'git-am' command. Any additional ARGS <br/> provided will be passed to the 'git-am' command.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--series</b> SERIES</dt> 
<dd>Series to include dependencies from. Defaults to latest.</dd> 
<dt><b>--deps</b> / --no-deps</dt> 
<dd>When applying the patch, include series dependencies if available. Dependencies are retrieved from the most recent series by default. Defaults to the value of 'git config pw applyPatchDeps' else 'true'.</dd>
</dl>
