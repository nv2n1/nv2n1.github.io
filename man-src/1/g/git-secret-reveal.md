---
title: "git-secret-reveal(1)"
name: "git-secret-reveal"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-secret-reveal/"
description: "git-secret-reveal – decrypts all added files."
---

<p><b>git-secret-reveal</b> - decrypts all added files.</p> <h2>SYNOPSIS</h2>
<pre><code>git secret reveal [-f] [-F] [-P] [-v] [-d dir] [-p password] [pathspec]...</code></pre><h2>DESCRIPTION</h2>
<p><b>git-secret-reveal</b> - decrypts passed files, or all files considered secret by <b>git-secret</b>.</p>
<p>Under the hood, <b>reveal</b> uses the <b>gpg --decrypt</b> command and your private key (typically from your personal keyring in your home directory) to <i>decrypt</i> files.</p>
<p>Therefore, for this operation to succeed, your personal keyring must contain a private key matching one of the public keys which were used to encrypt the secrets -- i.e., one of the public keys in your repo´s <b>git-secret</b> keyring when the file was encrypted.</p> <h2>OPTIONS</h2>
<pre>-f  - forces gpg to overwrite existing files without prompt.
-F  - forces reveal to continue even if a file fails to decrypt.
-d  - specifies `--homedir` option for the `gpg`, basically use this option if you store your keys in a custom location.
-v  - verbose, shows extra information.
-p  - specifies password for noinput mode, adds `--passphrase` option for `gpg`.
-P  - preserve permissions of encrypted file in unencrypted file.
-h  - shows help.</pre> <h2>ENV VARIABLES</h2>
<ul> <li><b>SECRETS_GPG_COMMAND</b> changes the default <b>gpg</b> command to anything else</li> <li><b>SECRETS_GPG_ARMOR</b> is a boolean to enable <b>--armor</b> mode <i>https://www.gnupg.org/gph/en/manual/r1290.html</i> to store secrets in text format over binary</li> <li><b>SECRETS_DIR</b> changes the default <b>.gitsecret/</b> folder to another name as documented at git-secret(7) <i>https://git-secret.io/</i></li> <li><b>SECRETS_EXTENSION</b> changes the default <b>.secret</b> file extension</li> <li><b>SECRETS_VERBOSE</b> changes the output verbosity as documented at git-secret(7) <i>https://git-secret.io/</i></li> <li><b>SECRETS_PINENTRY</b> changes the <b>gpg --pinentry</b> mode <i>https://github.com/gpg/pinentry</i> as documented at git-secret(7) <i>https://git-secret.io/</i></li>
</ul>
<dl> 
 

</dl> <h2>MANUAL</h2>
<p>Run <b>man git-secret-reveal</b> to see this document.</p> <h2>SEE ALSO</h2>
<p>git-secret-init(1) <i>https://git-secret.io/git-secret-init</i>, git-secret-cat(1) <i>https://git-secret.io/git-secret-cat</i>, git-secret-tell(1) <i>https://git-secret.io/git-secret-tell</i>, git-secret-add(1) <i>https://git-secret.io/git-secret-add</i>, git-secret-hide(1) <i>https://git-secret.io/git-secret-hide</i></p>
