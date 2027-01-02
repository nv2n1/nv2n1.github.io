---
title: "borg2-repo-info(1)"
name: "borg2-repo-info"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-repo-info/"
description: "borg-repo-info – Show repository information."
---

<p>borg-repo-info - Show repository information.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] repo-info [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command displays detailed information about the repository.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>--json</b></dt> 
<dd>format output as JSON</dd>
</dl><h2>EXAMPLES</h2> 
<pre>$ borg repo-info
Repository ID: 0a2744f216526be75ae14a5fa5b123127bb218558219f6203e09e4f220e45903
Location: /path/to/repo
Repository version: 5
Encrypted: Yes (repokey, aes256-ocb, sha256)
Security directory: /home/user/.local/share/borg/security/0a2744f216526be75ae14a5fa5b123127bb218558219f6203e09e4f220e45903
Cache: /home/user/.cache/borg/0a2744f216526be75ae14a5fa5b123127bb218558219f6203e09e4f220e45903
</pre>
<p>If the key has an empty passphrase, this is shown in the <b>Encrypted:</b> line, e.g. <b>Encrypted: Yes (repokey, aes256-ocb, sha256, empty passphrase)</b>.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
