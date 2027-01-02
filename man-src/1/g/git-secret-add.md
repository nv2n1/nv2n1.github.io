---
title: "git-secret-add(1)"
name: "git-secret-add"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-secret-add/"
description: "git-secret-add – starts to track added files."
---

<p><b>git-secret-add</b> - starts to track added files.</p> <h2>SYNOPSIS</h2>
<pre><code>git secret add [-v] [-i] &lt;pathspec&gt;...</code></pre><h2>DESCRIPTION</h2>
<p><b>git secret add</b> - tells <b>git secret</b> which files hold secrets.</p>
<p>Adds filepath(s) into <b>.gitsecret/paths/mapping.cfg</b>. (It is not recommended to alter <b>.gitsecret/paths/mapping.cfg</b> manually.)</p>
<p>As of 0.2.6, this command also ensures the filepath is in <b>.gitignore</b> as the contents are now considered secret and should not be committed into the repository unencrypted.</p>
<p>The <b>add</b> action will fail unless there are already users in <b>git-secret</b>´s keyring.</p>
<p>(See git-secret(7) <i>https://git-secret.io/git-secret</i> for information about renaming the .gitsecret folder using the SECRETS_DIR environment variable.</p> <h2>OPTIONS</h2>
<pre>-v  - verbose, shows extra information.
-i  - does nothing, adding paths to .gitignore is now the default behavior.
-h  - shows this help.</pre> <h2>MANUAL</h2>
<p>Run <b>man git-secret-add</b> to see this document.</p> <h2>SEE ALSO</h2>
<p>git-secret-init(1) <i>https://git-secret.io/git-secret-init</i>, git-secret-tell(1) <i>https://git-secret.io/git-secret-tell</i>, git-secret-hide(1) <i>https://git-secret.io/git-secret-hide</i>, git-secret-reveal(1) <i>https://git-secret.io/git-secret-reveal</i></p>
