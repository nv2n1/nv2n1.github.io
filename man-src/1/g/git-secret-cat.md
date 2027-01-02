---
title: "git-secret-cat(1)"
name: "git-secret-cat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-secret-cat/"
description: "git-secret-cat – decrypts files passed on command line to stdout."
---

<p><b>git-secret-cat</b> - decrypts files passed on command line to stdout.</p> <h2>SYNOPSIS</h2>
<pre><code>git secret cat [-d dir] [-p password] filename [filenames]</code></pre><h2>DESCRIPTION</h2>
<p><b>git-secret-cat</b> - prints the decrypted contents of the passed files.</p>
<p>As with <b>git-secret-reveal</b>, you´ll need to have the private key for one of the emails allowed to decrypt this repo in your personal keyring.</p>
<p>Note this command can be affected by the <b>SECRETS_PINENTRY</b> environment variable. See (See git-secret(7) <i>https://git-secret.io/git-secret</i> for information using <b>SECRETS_PINENTRY</b>.</p> <h2>OPTIONS</h2>
<pre>-d  - specifies `--homedir` option for the `gpg`, use this option if you store your keys in a custom location.
-p  - specifies password for noinput mode, adds `--passphrase` option for `gpg`.
-h  - shows help.</pre> <h2>MANUAL</h2>
<p>Run <b>man git-secret-cat</b> to see this document.</p> <h2>SEE ALSO</h2>
<p>git-secret-init(1) <i>https://git-secret.io/git-secret-init</i>, git-secret-tell(1) <i>https://git-secret.io/git-secret-tell</i>, git-secret-add(1) <i>https://git-secret.io/git-secret-add</i>, git-secret-hide(1) <i>https://git-secret.io/git-secret-hide</i>, git-secret-reveal(1) <i>https://git-secret.io/git-secret-cat</i></p>
