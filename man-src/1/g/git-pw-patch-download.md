---
title: "git-pw-patch-download(1)"
name: "git-pw-patch-download"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pw-patch-download/"
description: "git-pw-patch-download – Download patch in diff or mbox format."
---

<p>git-pw-patch-download – Download patch in diff or mbox format.</p> <h2>SYNOPSIS</h2>
<pre><code>git-pw patch download [OPTIONS] PATCH_ID [OUTPUT]</code></pre><h2>DESCRIPTION</h2>
<p>Download patch in diff or mbox format.</p>
<p> <br/> Download a patch but do not apply it. ``OUTPUT`` is optional and can be an <br/> output file path or a directory or ``-`` to output to ``stdout``. If <br/> ``OUTPUT`` is not provided, the output path will be automatically chosen.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--diff</b></dt> 
<dd>Show patch in diff format.</dd> 
<dt><b>--mbox</b></dt> 
<dd>Show patch in mbox format.</dd>
</dl>
