---
title: "git-secret-tell(1)"
name: "git-secret-tell"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-secret-tell/"
description: "git-secret-tell – adds person who can access private data."
---

<p><b>git-secret-tell</b> - adds person who can access private data.</p> <h2>SYNOPSIS</h2>
<pre><code>git secret tell [-m] [-d dir] [emails]...</code></pre><h2>DESCRIPTION</h2>
<p><b>git-secret tell</b> - adds user(s) to the list of those able to encypt/decrypt secrets.</p>
<p>This lets the specified user encrypt new files, but will not immediately be able to decrypt existing files, which were encrypted without their key. Files should be re-encrypted with the new keyring by someone who already has access in order for the new user to be able to decrypt the files.</p>
<p><b>git-secret tell</b> works only with email addresses, and will exit with an error if you have multiple keys in your keyring with specified email addresses, or if one of the specified emails is already associated with a key in the <b>git-secret</b> repo´s keyring.</p>
<p>Under the hood, <b>git-secret-tell</b> searches in the current user´s <b>gnupg</b> keyring for public key(s) of passed email(s), then imports the corresponding public key(s) into your <b>git-secret</b> repo´s keyring.</p>
<p>Versions of <b>git-secret tell</b> after <b>0.3.2</b> will warn about keys that are expired, revoked, or otherwise invalid. It will also warn if multiple keys are found for a single email address.</p>
<p><b>Do not manually import secret keys into </b><b>git-secret</b>. It won´t work with imported secret keys anyway.</p>
<p>For more details about how <b>git-secret</b> uses public and private keys, see the documentation for <b>git-secret-hide</b> and <b>git-secret-reveal</b>.</p> <h2>OPTIONS</h2>
<pre>-m  - uses your current `git config user.email` setting as an identifier for the key.
-d  - specifies `--homedir` option for `gpg`, basically use this option if your store your keys in a custom location.
-h  - shows help.</pre> <h2>MANUAL</h2>
<p>Run <b>man git-secret-tell</b> to see this document.</p> <h2>SEE ALSO</h2>
<p>git-secret-init(1) <i>https://git-secret.io/git-secret-init</i>, git-secret-add(1) <i>https://git-secret.io/git-secret-add</i>, git-secret-hide(1) <i>https://git-secret.io/git-secret-hide</i>, git-secret-reveal(1) <i>https://git-secret.io/git-secret-reveal</i>, git-secret-cat(1) <i>https://git-secret.io/git-secret-cat</i>, git-secret-removeperson(1) <i>https://git-secret.io/git-secret-removeperson</i></p>
