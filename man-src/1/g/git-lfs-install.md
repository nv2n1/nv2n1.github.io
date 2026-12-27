---
title: "git-lfs-install(1)"
name: "git-lfs-install"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-install/"
description: "git-lfs-install – Install Git LFS configuration."
---

<p>git-lfs-install – Install Git LFS configuration.</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs install [options]</code></pre><h2>DESCRIPTION</h2>
<p>Perform the following actions to ensure that Git LFS is setup properly:</p>

<p>•Set up the clean and smudge filters under the name &quot;lfs&quot; in the global Git config.</p>

<p>•Install a pre-push hook to run git-lfs-pre-push(1) for the current repository, if run from inside one. If &quot;core.hooksPath&quot; is configured in any Git configuration (and supported, i.e., the installed Git version is at least 2.9.0), then the pre-push hook will be installed to that directory instead.</p> <h2>OPTIONS</h2>
<p>Without any options, git lfs install will only setup the &quot;lfs&quot; smudge and clean filters if they are not already set.</p>
<p>-f, --force</p>
<p>Sets the &quot;lfs&quot; smudge and clean filters, overwriting existing values.</p>
<p>-l, --local</p>
<p>Sets the &quot;lfs&quot; smudge and clean filters in the local repository’s git config, instead of the global git config (~/.gitconfig).</p>
<p>-w, --worktree</p>
<p>Sets the &quot;lfs&quot; smudge and clean filters in the current working tree’s git config, instead of the global git config (~/.gitconfig) or local repository’s git config ($GIT_DIR/config). If multiple working trees are in use, the Git config extension worktreeConfig must be enabled to use this option. If only one working tree is in use, --worktree has the same effect as --local. This option is only available if the installed Git version is at least 2.20.0 and therefore supports the &quot;worktreeConfig&quot; extension.</p>
<p>-m, --manual</p>
<p>Print instructions for manually updating your hooks to include git-lfs functionality. Use this option if git lfs install fails because of existing hooks and you want to retain their functionality.</p>
<p>--system</p>
<p>Sets the &quot;lfs&quot; smudge and clean filters in the system git config, e.g. /etc/gitconfig instead of the global git config (~/.gitconfig).</p>
<p>--file=&lt;file&gt;</p>
<p>Sets the lfs smudge and clean filters in the Git configuration file specified by the &lt;file&gt; argument.</p>
<p>-s, --skip-smudge</p>
<p>Skips automatic downloading of objects on clone or pull. This requires a manual &quot;git lfs pull&quot; every time a new commit is checked out on your repository.</p>
<p>--skip-repo</p>
<p>Skips installation of hooks into the local repository; use if you want to install the LFS filters but not make changes to the hooks. It is valid to use --local, --global, or --system in conjunction with this option.</p> <h2>SEE ALSO</h2>
<p>git-lfs-uninstall(1), <a href="/docs/linux/man/1-git-worktree/">git-worktree</a>(1).</p>
<p>Part of the git-lfs(1) suite.</p>
