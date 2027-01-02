---
title: "git-secret-init(1)"
name: "git-secret-init"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-secret-init/"
description: "git-secret-init – initializes git-secret repository."
---

<p><b>git-secret-init</b> - initializes git-secret repository.</p> <h2>SYNOPSIS</h2>
<pre><code>git secret init</code></pre><h2>DESCRIPTION</h2>
<p><b>git-secret-init</b> - initializes a <b>git-secret</b> repo by setting up a <b>.gitsecret</b> directory.</p>
<p><b>git-secret-init</b> should be run inside a <b>git</b> repo, to create the <b>.gitsecret</b> directory and initialize the repo for git-secret. Until a repository is initialized with <b>git secret init</b>, all other <b>git-secret</b> commands are unavailable.</p>
<p>If a <b>.gitsecret</b> directory already exists, <b>git-secret-init</b> exits without making any changes. Otherwise,</p>
<ul> <li><b>.gitignore</b> is modified to ignore <b>git-secret</b>´s <b>random_seed_file</b>, and to not ignore <b>.secret</b> files,</li> <li>a .gitsecret directory is created with the sub-directories /keys and /paths,</li> <li>The <b>.gitsecret/keys</b> subdirectory permission is set to 700 to make gnupg happy.</li>
</ul>
<dl> 
 

</dl>
<p>See git-secret(7) <i>https://git-secret.io/git-secret</i> for information about renaming the .gitsecret folder with the <b>SECRETS_DIR</b> environment variable, and changing the extension <b>git-secret</b> uses for secret files with the <b>SECRETS_EXTENSION</b> environment variable.</p> <h2>OPTIONS</h2>
<pre>-h  - shows this help.</pre> <h2>MANUAL</h2>
<p>Run <b>man git-secret-init</b> to see this document.</p> <h2>SEE ALSO</h2>
<p>git-secret-usage(1) <i>https://git-secret.io/git-secret-usage</i>, git-secret-tell(1) <i>https://git-secret.io/git-secret-tell</i></p>
