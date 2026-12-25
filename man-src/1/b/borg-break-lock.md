---
title: "borg-break-lock(1)"
name: "borg-break-lock"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-break-lock/"
description: "borg-break-lock – Break the repository lock (e.g. in case it was left by a dead borg."
---

<p>borg-break-lock - Break the repository lock (e.g. in case it was left by a dead borg.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] break-lock [options] [REPOSITORY]</code></pre><h2>DESCRIPTION</h2>
<p>This command breaks the repository and cache locks. Please use with care and only when no borg process (on any machine) is trying to access the cache or the repository.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>REPOSITORY</b></dt> 
<dd>repository for which to break the locks</dd>
</dl><h2>SEE ALSO</h2>
<p><i>borg-common(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
