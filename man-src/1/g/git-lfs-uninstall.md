---
title: "git-lfs-uninstall(1)"
name: "git-lfs-uninstall"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-uninstall/"
description: "git-lfs-uninstall – Remove Git LFS configuration"
---

<p>git-lfs-uninstall – Remove Git LFS configuration</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs uninstall</code></pre><h2>DESCRIPTION</h2>
<p>Perform the following actions to remove the Git LFS configuration:</p>

<p>•Remove the &quot;lfs&quot; clean and smudge filters from the global Git config.</p>

<p>•Uninstall the Git LFS pre-push hook if run from inside a Git repository.</p> <h2>OPTIONS</h2>
<p>-l, --local</p>
<p>Removes the &quot;lfs&quot; smudge and clean filters from the local repository’s git config, instead of the global git config (~/.gitconfig).</p>
<p>-w, --worktree</p>
<p>Removes the &quot;lfs&quot; smudge and clean filters from the current working tree’s git config, instead of the global git config (~/.gitconfig) or local repository’s git config ($GIT_DIR/config). If multiple working trees are in use, the Git config extension worktreeConfig must be enabled to use this option. If only one working tree is in use, --worktree has the same effect as --local. This option is only available if the installed Git version is at least 2.20.0 and therefore supports the &quot;worktreeConfig&quot; extension.</p>
<p>--system</p>
<p>Removes the &quot;lfs&quot; smudge and clean filters from the system git config, instead of the global git config (~/.gitconfig).</p>
<p>--file=&lt;file&gt;</p>
<p>Removes the lfs smudge and clean filters from the Git configuration file specified by the &lt;file&gt; argument.</p>
<p>--skip-repo</p>
<p>Skips cleanup of the local repo; use if you want to uninstall the global lfs filters but not make changes to the current repo.</p> <h2>SEE ALSO</h2>
<p>git-lfs-install(1), <a href="/docs/linux/man/1-git-worktree/">git-worktree</a>(1).</p>
<p>Part of the git-lfs(1) suite.</p>
