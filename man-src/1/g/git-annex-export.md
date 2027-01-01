---
title: "git-annex-export(1)"
name: "git-annex-export"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-export/"
description: "git-annex-export – export a tree of files to a special remote"
---

<p>git-annex-export – export a tree of files to a special remote</p> <h2>SYNOPSIS</h2>
<pre><code>git annex export treeish --to remote</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to export a tree of files from a git-annex repository.</p>
<p>Normally files are stored on a git-annex special remote named by their keys. That is great for reliable data storage, but your filenames are obscured. Exporting replicates the tree to the special remote as-is.</p>
<p>To use this, you have to configure a special remote with <b>exporttree=yes</b> when initially setting it up with git-annex-initremote(1).</p>
<p>The treeish to export can be the name of a git branch, or a tag, or any other treeish accepted by git, including eg master:subdir to only export a subdirectory from a branch.</p>
<p>When the remote has a preferred content expression set by git-annex-wanted(1), the treeish is filtered through it, excluding annexed files it does not want from being exported to it. (Note that things in the expression like &quot;include=&quot; match relative to the top of the treeish being exported.)</p>
<p>Any files in the treeish that are stored on git will also be exported to the special remote.</p>
<p>Repeated exports are done efficiently, by diffing the old and new tree, and transferring only the changed files, and renaming files as necessary.</p>
<p>Exports can be interrupted and resumed. However, partially uploaded files will be re-started from the beginning in most cases.</p>
<p>Once content has been exported to a remote, commands like <b>git annex get</b> can download content from there the same as from other remotes. However, since an export is not a key/value store, git-annex has to do more verification of content downloaded from an export. Some types of keys, that are not based on checksums, cannot be downloaded from an export. And, git-annex will never trust an export to retain the content of a key.</p>
<p>However, some special remotes, notably S3, support keeping track of old versions of files stored in them. If a special remote is set up to do that, it can be used as a key/value store and the limitations in the above paragraph do not apply. Note that dropping content from such a remote is not supported. See individual special remotes' documentation for details of how to enable such versioning.</p>
<p>Commands like <b>git-annex push</b> can also be used to export a branch to a special remote, updating the special remote whenever the branch is changed. To do this, you need to configure &quot;remote.&lt;name&gt;.annex-tracking-branch&quot; to tell it what branch to track. For example:</p>
<p> <br/> git config remote.myremote.annex-tracking-branch master <br/> git annex push myremote</p>
<p>You can combine using <b>git annex export</b> to send changes to a special remote with <b>git annex import</b> to fetch changes from a special remote. When a file on a special remote has been modified by software other than git-annex, exporting to it will not overwrite the modified file, and the export will not succeed. You can resolve this conflict by using <b>git annex import</b>.</p>
<p>(Some types of special remotes such as S3 with versioning may instead let an export overwrite the modified file; then <b>git annex import</b> will create a sequence of commits that includes the modified file, so the overwritten modification is not lost.)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--to=remote</b></dt> 
 
 
<dd>Specify the special remote to export to.</dd> 
<dt><b>--from=remote</b></dt> 
<dd>When the content of a file is not available in the local repository, this option lets it be downloaded from another remote, and sent on to the destination remote. The file will be temporarily stored on local disk, but will never enter the local repository.</dd> 
 
<dd>This option can be repeated multiple times.</dd> 
 
<dd>It is possible to use --from with the same remote as --to. If the tree contains several files with the same content, and the remote being exported to already contains one copy of the content, this allows making a copy by downloading the content from it.</dd> 
<dt><b>--tracking</b></dt> 
<dd>This is a deprecated way to set &quot;remote.&lt;name&gt;.annex-tracking-branch&quot;. Instead of using this option, you should just set the git configuration yourself.</dd> 
<dt><b>--fast</b></dt> 
<dd>This sets up an export of a tree, but avoids any expensive file uploads to the remote. You can later run <b>git annex push</b> to upload the files to the export.</dd> 
<dt><b>--jobs=N</b> <b>-JN</b></dt> 
<dd>Exports multiple files in parallel. This may be faster. For example: <b>-J4</b></dd> 
 
<dd>Setting this to &quot;cpus&quot; will run one job per CPU core.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-progress</b></dt> 
<dd>Include progress objects in JSON output.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>EXAMPLE</h2><p> git annex initremote myremote type=directory directory=/mnt/myremote \ <br/> exporttree=yes encryption=none <br/> git annex export master --to myremote</p>
<p>After that, /mnt/myremote will contain the same tree of files as the master branch does.</p>
<p> <br/> git mv myfile subdir/myfile <br/> git commit -m renamed <br/> git annex export master --to myremote</p>
<p>That updates /mnt/myremote to reflect the renamed file.</p>
<p> <br/> git annex export master:subdir --to myremote</p>
<p>That updates /mnt/myremote, to contain only the files in the &quot;subdir&quot; directory of the master branch.</p> <h2>EXPORT CONFLICTS</h2>
<p>If two different git-annex repositories are both exporting different trees to the same special remote, it's possible for an export conflict to occur. This leaves the special remote with some files from one tree, and some files from the other. Files in the special remote may have entirely the wrong content as well.</p>
<p>It's not possible for git-annex to detect when making an export will result in an export conflict. The best way to avoid export conflicts is to either only ever export to a special remote from a single repository, or to have a rule about the tree that you export to the special remote. For example, if you always export origin/master after pushing to origin, then an export conflict can't happen.</p>
<p>An export conflict can only be detected after the two git repositories that produced it get back in sync. Then the next time you run git annex export, it will detect the export conflict, and resolve it.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-initremote(1)</p>
<p>git-annex-import(1)</p>
<p>git-annex-push(1)</p>
<p>git-annex-preferred-content(1)</p> <h2>HISTORY</h2>
<p>The <b>export</b> command was introduced in git-annex version 6.20170925.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
