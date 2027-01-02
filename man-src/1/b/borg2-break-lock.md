---
title: "borg2-break-lock(1)"
name: "borg2-break-lock"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-break-lock/"
description: "borg-break-lock – Breaks the repository lock (for example, if it was left by a dead Borg process)."
---

<p>borg-break-lock - Breaks the repository lock (for example, if it was left by a dead Borg process).</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] break-lock [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command breaks the repository and cache locks. Use with care and only when no Borg process (on any machine) is trying to access the cache or the repository.</p>
<p>The repository lock objects are protected by the repository key, so this command needs the key.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
