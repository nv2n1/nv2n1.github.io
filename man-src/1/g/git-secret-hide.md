---
title: "git-secret-hide(1)"
name: "git-secret-hide"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-secret-hide/"
description: "git-secret-hide – encrypts all added files with repo keyring."
---

<p><b>git-secret-hide</b> - encrypts all added files with repo keyring.</p> <h2>SYNOPSIS</h2>
<pre><code>git secret hide [-c] [-F] [-P] [-v] [-d] [-m]</code></pre><h2>DESCRIPTION</h2>
<p><b>git-secret-hide</b> - writes an encrypted version of each file added by <b>git-secret-add</b> command.</p>
<p>Then anyone enabled via <b>git secret tell</b> can decrypt these files.</p>
<p>Under the hood, <b>git-secret</b> uses the keyring of public keys in <b>.gitsecret/keys</b> to <i>encrypt</i> files, encrypted versions are typically called <b>filename.txt.secret</b>.</p>
<p>Later permitted users can use their secret key (typically from their home directory) to <i>decrypt</i> files.</p>
<p>It is recommended to encrypt (or re-encrypt) all the files in a <b>git-secret</b> repo each time <b>git secret hide</b> is run. <br/> Otherwise the keyring (the one stored in <b>.gitsecret/keys/*.gpg</b>), may have changed since the last time the files were encrypted, and it´s possible to create a state where the users in the output of <b>git secret whoknows</b> may not be able to decrypt the some files in the repo, or may be able decrypt files they´re not supposed to be able to.</p>
<p>In other words, unless you re-encrypt all the files in a repo each time you <b>hide</b> any, it´s possible to make it so some files can no longer be decrypted by users who should be (and would appear) able to decrypt them, and vice-versa.</p>
<p>If you know what you are doing and wish to encrypt or re-encrypt only a subset of the files even after reading the above paragraphs, you can use the <b>-F</b> or <b>-m</b> options. The <b>-F</b> option forces <b>git secret hide</b> to skip any hidden files where the unencrypted versions aren´t present. The <b>-m</b> option skips any hidden files that have not be been modified since the last time they were encrypted.</p> <h2>OPTIONS</h2>
<pre>-v  - verbose, shows extra information.
-c  - deletes encrypted files before creating new ones.
-F  - forces hide to continue if a file to encrypt is missing.
-P  - preserve permissions of unencrypted file in encrypted file.
-d  - deletes unencrypted files after encryption.
-m  - encrypt files only when modified.
-h  - shows help.</pre> <h2>ENV VARIABLES</h2>
<ul> <li><b>SECRETS_GPG_COMMAND</b> changes the default <b>gpg</b> command to anything else</li> <li><b>SECRETS_GPG_ARMOR</b> is a boolean to enable <b>--armor</b> mode <i>https://www.gnupg.org/gph/en/manual/r1290.html</i> to store secrets in text format over binary</li> <li><b>SECRETS_DIR</b> changes the default <b>.gitsecret/</b> folder to another name as documented at git-secret(7) <i>https://git-secret.io/</i></li> <li><b>SECRETS_EXTENSION</b> changes the default <b>.secret</b> file extension</li> <li><b>SECRETS_VERBOSE</b> changes the output verbosity as documented at git-secret(7) <i>https://git-secret.io/</i></li> <li><b>SECRETS_PINENTRY</b> changes the <b>gpg --pinentry</b> mode <i>https://github.com/gpg/pinentry</i> as documented at git-secret(7) <i>https://git-secret.io/</i></li>
</ul>
<dl> 
 

</dl> <h2>MANUAL</h2>
<p>Run <b>man git-secret-hide</b> to see this document.</p> <h2>SEE ALSO</h2>
<p>git-secret-init(1) <i>https://git-secret.io/git-secret-init</i>, git-secret-tell(1) <i>https://git-secret.io/git-secret-tell</i>, git-secret-add(1) <i>https://git-secret.io/git-secret-add</i>, git-secret-reveal(1) <i>https://git-secret.io/git-secret-reveal</i>, git-secret-cat(1) <i>https://git-secret.io/git-secret-cat</i></p>
