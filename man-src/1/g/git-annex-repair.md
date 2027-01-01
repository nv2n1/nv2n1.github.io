---
title: "git-annex-repair(1)"
name: "git-annex-repair"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-repair/"
description: "git-annex-repair – recover broken git repository"
---

<p>git-annex-repair – recover broken git repository</p> <h2>SYNOPSIS</h2>
<pre><code>git annex repair</code></pre><h2>DESCRIPTION</h2>
<p>This can repair many of the problems with git repositories that <b>git fsck</b> detects, but does not itself fix. It's useful if a repository has become badly damaged. One way this can happen is if a repository used by git-annex is on a removable drive that gets unplugged at the wrong time.</p>
<p>This command can actually be used inside git repositories that do not use git-annex at all; when used in a repository using git-annex, it does additional repairs of the git-annex branch.</p>
<p>It works by deleting any corrupt objects from the git repository, and retrieving all missing objects it can from the remotes of the repository.</p>
<p>If that is not sufficient to fully recover the repository, it can also reset branches back to commits before the corruption happened, delete branches that are no longer available due to the lost data, and remove any missing files from the index. It will only do this if run with the <b>--force</b> option, since that rewrites history and throws out missing data. Note that the <b>--force</b> option never touches tags, even if they are no longer usable due to missing data.</p>
<p>After running this command, you will probably want to run <b>git fsck</b> to verify it fixed the repository. Note that fsck may still complain about objects referenced by the reflog, or the stash, if they were unable to be recovered. This command does not try to clean up either the reflog or the stash.</p>
<p>It is also a good idea to run <b>git annex fsck --fast</b> after this command, to make sure that the git-annex branch reflects reality.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--force</b></dt> 
 
 
<dd>Enable repair actions that involve deleting data that has been lost due to git repository corruption.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-fsck(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
