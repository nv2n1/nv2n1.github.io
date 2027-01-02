---
title: "git-secret-clean(1)"
name: "git-secret-clean"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-secret-clean/"
description: "git-secret-clean – removes all the hidden files."
---

<p><b>git-secret-clean</b> - removes all the hidden files.</p> <h2>SYNOPSIS</h2>
<pre><code>git secret clean [-v]</code></pre><h2>DESCRIPTION</h2>
<p><b>git-secret-clean</b> - deletes all files in the current <b>git-secret</b> repo that end with <b>.secret</b>.</p>
<p>You can change the extension <b>git-secret</b> uses for encrypted files with the <b>SECRETS_EXTENSION</b> environment variable.</p>
<p>Note that it will delete any files ending in <b>.secret</b>, even if they are not tracked by <b>git-secret</b>.</p>
<p>Also note that this command does not delete unencrypted versions of files.</p>
<p>Verbose mode, enabled with the <b>-v</b> option, displays the filenames deleted.</p> <h2>OPTIONS</h2>
<pre>-v  - verbose mode, shows which files are deleted.
-h  - shows this help.</pre>
<p>You can also enable verbosity using the SECRETS_VERBOSE environment variable, as documented at git-secret(7) <i>https://git-secret.io/</i></p> <h2>MANUAL</h2>
<p>Run <b>man git-secret-clean</b> to see this document.</p> <h2>SEE ALSO</h2>
<p>git-secret-whoknows(1) <i>https://git-secret.io/git-secret-whoknows</i>, git-secret-add(1) <i>https://git-secret.io/git-secret-add</i>, git-secret-remove(1) <i>https://git-secret.io/git-secret-remove</i>, git-secret-removeperson(1) <i>https://git-secret.io/git-secret-removeperson</i></p>
