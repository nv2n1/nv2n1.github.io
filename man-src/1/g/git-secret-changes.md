---
title: "git-secret-changes(1)"
name: "git-secret-changes"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-secret-changes/"
description: "git-secret-changes – view diff of the hidden files."
---

<p><b>git-secret-changes</b> - view diff of the hidden files.</p> <h2>SYNOPSIS</h2>
<pre><code>git secret changes [-h] [-d dir] [-p password] [pathspec]...</code></pre><h2>DESCRIPTION</h2>
<p><b>git-secret-changes</b> - shows changes between the current versions of secret files and encrypted versions.</p>
<p>If no filenames are provided, changes to all hidden files will be shown. Alternately, provide any number of hidden files to this command as arguments, and it will show changes for those files.</p>
<p>Note files must be specified by their unencrypted names, without the <b>.secret</b> suffix, (or whatever is specified by the <b>SECRETS_EXTENSION</b> environment variable).</p>
<p>Note also this command can be affected by the <b>SECRETS_PINENTRY</b> environment variable. See (See git-secret(7) <i>https://git-secret.io/git-secret</i> for information using <b>SECRETS_PINENTRY</b>.</p> <h2>OPTIONS</h2>
<pre>-d  - specifies `--homedir` option for the `gpg`. Use this option if your store your keys in a custom location.
-p  - specifies password for noinput mode, adds `--passphrase` option for `gpg`.
-h  - shows help.</pre> <h2>MANUAL</h2>
<p>Run <b>man git-secret-changes</b> to see this document.</p> <h2>SEE ALSO</h2>
<p>git-secret-add(1) <i>https://git-secret.io/git-secret-add</i>, git-secret-tell(1) <i>https://git-secret.io/git-secret-tell</i>, git-secret-hide(1) <i>https://git-secret.io/git-secret-hide</i>, git-secret-reveal(1) <i>https://git-secret.io/git-secret-reveal</i>, git-secret-cat(1) <i>https://git-secret.io/git-secret-cat</i></p>
