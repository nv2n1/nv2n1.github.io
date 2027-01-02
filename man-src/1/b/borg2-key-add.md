---
title: "borg2-key-add(1)"
name: "borg2-key-add"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-key-add/"
description: "borg-key-add – Add a new borg key (protected by an independent passphrase) to the repository."
---

<p>borg-key-add - Add a new borg key (protected by an independent passphrase) to the repository.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] key add [options]</code></pre><h2>DESCRIPTION</h2>
<p>A repository can be protected by more than one borg key. Each borg key contains the same secret key material, but is protected by an independent (potentially different) passphrase, and any of them can be used to unlock the same repository. This is useful e.g. to give individual users their own passphrase while keeping a separate admin/recovery passphrase.</p>
<p>This command adds an additional borg key. It does not re-encrypt any repository data and does not change the existing borg keys. The new passphrase is read from <b>BORG_NEW_PASSPHRASE</b> or queried interactively.</p>
<p>Each borg key has a label. The first borg key, created at repository creation time, has the reserved label <b>admin</b> and is protected from deletion. Additionally added borg keys require a unique, user-defined <b>--label</b>.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>--label</b><i> LABEL</i></dt> 
<dd>label for the new borg key (must be unique)</dd>
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
