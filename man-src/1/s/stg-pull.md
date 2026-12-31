---

title: "stg-pull(1)"
name: "stg-pull"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-pull/"
description: "stg-pull – Pull changes from a remote repository"
---

<p>stg-pull – Pull changes from a remote repository</p> <h2>SYNOPSIS</h2>
<pre><code>stg pull [OPTIONS] [repository]</code></pre><h2>DESCRIPTION</h2>
<p>Pull the latest changes from a remote repository.</p>
<p>The remote repository may be specified on the command line, but defaults to branch.&lt;name&gt;.remote from the git configuration, or &quot;origin&quot; if not configured.</p>
<p>This command works by popping all currently applied patches from the stack, pulling the changes from the remote repository, updating the stack base to the new remote HEAD, and finally pushing all formerly applied patches back onto the stack. Merge conflicts may occur during the final push step. Those conflicts need to be resolved manually.</p>
<p>See <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1) for the format of remote repository argument.</p> <h2>OPTIONS</h2>
<p>-n, --nopush</p>
<p>Do not push back patches after pulling</p>
<p>-m, --merged</p>
<p>Check for patches that may have been merged upstream.</p><p>When pushing-back patches, each patch is checked to see if its changes already exist in the just-pulled upstream changes. If a patch’s changes have already been merged upstream, the patch will still exist in the stack, but become empty after the pull operation.</p> <p>--conflicts[=&lt;policy&gt;]</p>
<p>Either &quot;allow&quot; or &quot;disallow&quot; pushing a patch with conflicts.</p><p>Using <b>--conflicts=allow</b> (or just <b>--conflicts</b>) allows pushing a patch that may result in unresolved merge conflicts. The patch will be pushed and files with conflicts will be left with conflict markers to be resolved manually; or the operation undone with <b>stg undo --hard</b>. This is the default behavior and also corresponds to the &quot;stgit.push.allow-conflicts&quot; variable being set to &quot;true&quot;.</p>
<p>Using <b>--conflicts=disallow</b> disallows pushing any patch that would result in merge conflicts. The operation will stop on the last patch that can be pushed without conflicts. This behavior can be configured by setting &quot;stgit.push.allow-conflicts&quot; to &quot;false&quot;.</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
