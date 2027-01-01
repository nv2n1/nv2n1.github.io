---
title: "git-annex-adjust(1)"
name: "git-annex-adjust"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-adjust/"
description: "git-annex-adjust – enter an adjusted branch"
---

<p>git-annex-adjust – enter an adjusted branch</p> <h2>SYNOPSIS</h2>
<pre><code>git annex adjust --unlock|--lock|--fix|--hide-missing [--unlock|--lock|--fix]|--unlock-present</code></pre><h2>DESCRIPTION</h2>
<p>Enters an adjusted form of the current branch. The annexed files will be treated differently. For example with --unlock all annexed files will be unlocked.</p>
<p>The adjusted branch will have a name like &quot;adjusted/master(unlocked)&quot;. Since it's a regular git branch, you can use <b>git checkout</b> to switch back to the original branch at any time.</p>
<p>This allows changing how annexed files are handled, without making changes to a public branch with commands like <b>git-annex unlock</b>.</p>
<p>While in the adjusted branch, you can use git-annex and git commands as usual. Any commits that you make will initially only be made to the adjusted branch.</p>
<p>To propagate commits from the adjusted branch back to the original branch, and to other repositories, as well as to merge in changes from other repositories, run <b>git annex sync</b>. This will propagate changes that you've made such as adding/deleting files, but will not propagate the adjustments made by this command.</p>
<p>When in an adjusted branch, using <b>git merge otherbranch</b> is often not ideal, because merging a non-adjusted branch may lead to unnecessary merge conflicts, or add files in non-adjusted form. And such merges cannot be propagated from the adjusted branch back to the original branch. To avoid those problems, use <b>git annex merge otherbranch</b>.</p>
<p>Re-running this command with the same options while inside the adjusted branch will update the adjusted branch as necessary (eg for <b>--hide-missing</b> and <b>--unlock-present</b>), and will also propagate commits back to the original branch.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--unlock</b></dt> 
 
 
<dd>Unlock all annexed files in the adjusted branch. This allows annexed files to be modified.</dd> 
 
<dd>Normally, unlocking a file requires a copy to be made of its content, so that its original content is preserved, while the copy can be modified. To use less space, annex.thin can be set to true before running this command; this makes a hard link to the content be made instead of a copy. (When supported by the file system.) While this can save considerable disk space, any modification made to a file will cause the old version of the file to be lost from the local repository. So, enable annex.thin with care.</dd> 
 
<dd>When in an adjusted unlocked branch, <b>git annex add</b> will add files unlocked instead of the default behavior of adding them locked.</dd> 
<dt><b>--lock</b></dt> 
<dd>Lock all annexed files in the adjusted branch. This may be preferred by those who like seeing broken symlinks when the content of an annexed file is not present.</dd> 
 
<dd>When in an adjusted locked branch, <b>git annex add</b> will add files locked, as usual. However, <b>git add</b> (and <b>git commit -a</b> etc) still add files unlocked. This is because it's not possible for those git commands to add files locked.</dd> 
<dt><b>--fix</b></dt> 
<dd>Fix the symlinks to annexed files to point to the local git annex object directory. This can be useful if a repository is checked out in an unusual way that prevents the symlinks committed to git from pointing at the annex objects.</dd> 
<dt><b>--hide-missing</b></dt> 
<dd>Only include annexed files in the adjusted branch when their content is present.</dd> 
 
<dd>The adjusted branch is not immediately changed when content availability changes, so if you <b>git annex drop</b> files, they will become broken links in the usual way. And when files that were missing are copied into the repository from elsewhere, they won't immediatly become visible in the branch.</dd> 
 
<dd>To update the adjusted branch to reflect changes to content availability, run <b>git annex adjust --hide-missing</b> again. Or, to automate updates, set the <b>annex.adjustedbranchrefresh</b> config.</dd> 
 
<dd>Despite missing files being hidden, <b>git annex sync --content</b> will still operate on them, and can be used to download missing files from remotes. It also updates the adjusted branch after transferring content.</dd> 
 
<dd>This option can be combined with --unlock, --lock, or --fix.</dd> 
<dt><b>--unlock-present</b></dt> 
<dd>Unlock files whose content is present, and lock files whose content is missing. This provides the benefits of working with unlocked files, but makes it easier to see when the content of a file is not missing, since it will be a broken symlink.</dd> 
 
<dd>The adjusted branch is not immediately changed when content availability changes, so when you <b>git annex get</b> files, they will remain locked. And when you <b>git annex drop</b> files, they will remain locked and so will not be broken symlinks.</dd> 
 
<dd>To update the adjusted branch to reflect changes to content availability, run <b>git annex adjust --unlock-present</b> again. Or, to automate updates, set the <b>annex.adjustedbranchrefresh</b> config. Or use git-annex sync --content, which updates the branch after transferring content.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-unlock(1)</p>
<p>git-annex-lock(1)</p>
<p>git-annex-upgrade(1)</p>
<p>git-annex-sync(1)</p>
<p>git-annex-view(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
