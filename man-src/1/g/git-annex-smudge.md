---
title: "git-annex-smudge(1)"
name: "git-annex-smudge"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-smudge/"
description: "git-annex-smudge – git filter driver for git-annex"
---

<p>git-annex-smudge – git filter driver for git-annex</p> <h2>SYNOPSIS</h2>
<p>git annex smudge [--clean] file</p><p>git annex smudge --update</p><h2>DESCRIPTION</h2>
<p>This command lets git-annex be used as a git filter driver which lets annexed files in the git repository to be unlocked, instead of being symlinks, and lets <b>git add</b> store files in the annex.</p>
<p>When adding a file with <b>git add</b>, the annex.largefiles config is consulted to decide if a given file should be added to git as-is, or if its content are large enough to need to use git-annex. The annex.gitaddtoannex setting overrides that; setting it to false prevents <b>git add</b> from adding files to the annex.</p>
<p>However, if git-annex can tell that a file was annexed before, it will still be added to the annex even when those configs would normally prevent it. Two examples of this are adding a modified version of an annexed file, and moving an annexed file to a new filename and adding that.</p>
<p>The git configuration to use this command as a filter driver is as follows. This is normally set up for you by git-annex init, so you should not need to configure it manually.</p>
<p> <br/> [filter &quot;annex&quot;] <br/> smudge = git-annex smudge %f <br/> clean = git-annex smudge --clean %f</p>
<p>To make git use that filter driver, it needs to be configured in the <b>.gitattributes</b> file or in <b>.git/info/attributes</b>. The latter is normally configured when a repository is initialized, with the following contents:</p>
<p> <br/> * filter=annex</p>
<p>The smudge filter does not provide git with the content of annexed files, because that would be slow and triggers memory leaks in git. Instead, it records which worktree files need to be updated, and <b>git annex smudge --update</b> later updates the work tree to contain the content. That is run by several git hooks, including post-checkout and post-merge. However, a few git commands, notably <b>git stash</b> and <b>git cherry-pick</b>, do not run any hooks, so after using those commands you can manually run <b>git annex smudge --update</b> to update the working tree.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1) git-annex-filter-process(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
