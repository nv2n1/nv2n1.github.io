---
title: "git-annex-restage(1)"
name: "git-annex-restage"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-restage/"
description: "git-annex-restage – restages unlocked files in the git index"
---

<p>git-annex-restage – restages unlocked files in the git index</p> <h2>SYNOPSIS</h2>
<pre><code>git annex restage</code></pre><h2>DESCRIPTION</h2>
<p>Since getting or dropping an unlocked file modifies the file in the work tree, git needs to be told that the modification does not change the content that it has recorded (the annex pointer). Restaging the file accomplishes that.</p>
<p>You do not normally need to run this command, because usually git-annex is able to restage unlocked files itself. There are some situations where git-annex needs to restage a file, but the git index is locked, and so it cannot. It will then display a warning suggesting you run this command.</p>
<p>It's safe to run this command even after you have made a modification to an unlocked file.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1) git-annex-smudge(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
