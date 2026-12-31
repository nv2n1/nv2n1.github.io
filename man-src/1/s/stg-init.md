---

title: "stg-init(1)"
name: "stg-init"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-init/"
description: "stg-init – Initialize a StGit stack on a branch"
---

<p>stg-init – Initialize a StGit stack on a branch</p> <h2>SYNOPSIS</h2>
<pre><code>stg init [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Initialize a StGit stack on a branch.</p>
<p>Initializing a branch with a StGit stack commits initial, empty stack state for the branch to the repository. Theses stack metadata commits are tracked by the <b>refs/stacks/&lt;branch&gt;</b> reference. Updated stack state is committed by each StGit command that modifies the stack. StGit users do not have to do anything with the <b>refs/stacks/&lt;branch&gt;</b> ref directly.</p>
<p>Some StGit commands, such as <b>stg new</b> and <b>stg uncommit</b>, will automatically initialize the stack, so it is often not necessary to explicitly initialize the stack on a branch. Also, branches created with <b>stg branch --create</b> are automatically initialized.</p>
<p>The branch must already exist and point to a commit before initializing a StGit stack.</p>
<p>StGit stack metadata can be deinitialized from a branch using <b>stg branch --cleanup</b>. See <b><a href="/docs/linux/man/1-stg-branch/">stg-branch</a></b>(1) for more details.</p> <h2>OPTIONS</h2>
<p>-b &lt;branch&gt;, --branch=&lt;branch&gt;</p>
<p>Use &lt;branch&gt; instead of current branch</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
