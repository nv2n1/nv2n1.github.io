---
title: "borg2-key-migrate-to-repokey(1)"
name: "borg2-key-migrate-to-repokey"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-key-migrate-to-repokey/"
description: "borg-key-migrate-to-repokey – Migrate passphrase -> repokey"
---

<p>borg-key-migrate-to-repokey – Migrate passphrase -&gt; repokey</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] key migrate-to-repokey [options] [REPOSITORY]</code></pre><h2>DESCRIPTION</h2>
<p>This command migrates a repository from passphrase mode (removed in Borg 1.0) to repokey mode.</p>
<p>You will be first asked for the repository passphrase (to open it in passphrase mode). This is the same passphrase as you used to use for this repo before 1.0.</p>
<p>It will then derive the different secrets from this passphrase.</p>
<p>Then you will be asked for a new passphrase (twice, for safety). This passphrase will be used to protect the repokey (which contains these same secrets in encrypted form). You may use the same passphrase as you used to use, but you may also use a different one.</p>
<p>After migrating to repokey mode, you can change the passphrase at any time. But please note: the secrets will always stay the same and they could always be derived from your (old) passphrase-mode passphrase.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3>
<p>REPOSITORY</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>AUTHOR</h2>
<p>The Borg Collective</p>
