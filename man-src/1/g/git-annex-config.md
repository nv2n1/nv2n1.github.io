---
title: "git-annex-config(1)"
name: "git-annex-config"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-config/"
description: "git-annex-config – configuration stored in git-annex branch"
---

<p>git-annex-config – configuration stored in git-annex branch</p> <h2>SYNOPSIS</h2>
<p>git annex config --set name value</p><p>git annex config --get name</p><p>git annex config --unset name</p><p>git annex config --show-origin name</p><h2>DESCRIPTION</h2>
<p>Set or get configuration settings stored in the git-annex branch.</p>
<p>Unlike <b>git config</b> settings, these settings can be seen in all clones of the repository, once they have gotten their git-annex branches in sync.</p>
<p>These settings can be overridden on a per-repository basis using <b>git config</b>.</p>
<p>git-annex does not check the git-annex branch for all the <b>git config</b> settings that affect it (which are listed on the git-annex man page CONFIGURATION section). Only a few make sense to be able to set such that all clones of a repository see the setting, and so git-annex only looks for these.</p> <h2>SUPPORTED SETTINGS</h2>
<dl> 
<dt><b>annex.numcopies</b></dt> 
 
 
<dd>Tells git-annex how many copies it should preserve of files, over all repositories. The default is 1.</dd> 
 
<dd>When git-annex is asked to drop a file, it first verifies that the number of copies can be satisfied among all the other repositories that have a copy of the file.</dd> 
 
<dd>In unusual situations, involving special remotes that do not support locking, and concurrent drops of the same content from multiple repositories, git-annex may violate the numcopies setting. It still guarantees at least 1 copy is preserved. This can be configured by setting annex.mincopies.</dd> 
 
<dd>This is the same setting that the git-annex-numcopies(1) command configures. It can be overridden on a per-file basis by the annex.numcopies setting in <b>.gitattributes</b> files.</dd> 
<dt><b>annex.mincopies</b></dt> 
<dd>Tells git-annex how many copies it is required to preserve of files, over all repositories. The default is 1.</dd> 
 
<dd>This supplements the annex.numcopies setting. In unusual situations, involving special remotes that do not support locking, and concurrent drops of the same content from multiple repositories, git-annex may violate the numcopies setting. In these unusual situations, git-annex ensures that the number of copies never goes below mincopies.</dd> 
 
<dd>It is a good idea to not only rely on only setting mincopies. Set numcopies as well, to a larger number, and keep mincopies at the bare minimum you're comfortable with. Setting mincopies to a large number, rather than setting numcopies will in some cases prevent droping content in entirely safe situations.</dd> 
 
<dd>This is the same setting that the git-annex-mincopies(1) command configures. It can be overridden on a per-file basis by the annex.mincopies setting in <b>.gitattributes</b> files.</dd> 
<dt><b>annex.largefiles</b></dt> 
<dd>Used to configure which files are large enough to be added to the annex. It is an expression that matches the large files, eg &quot;<b>include=*.mp3 or largerthan(500kb)</b>&quot;. See git-annex-matching-expression(1) for details on the syntax.</dd> 
 
<dd>This configures the behavior of both git-annex and git when adding files to the repository. By default, <b>git-annex add</b> adds all files to the annex (except dotfiles and files in dotdirs), and <b>git add</b> adds files to git (unless they were added to the annex previously). When annex.largefiles is configured, both <b>git annex add</b> and <b>git add</b> will add matching large files to the annex, and the other files to git.</dd> 
 
<dd>Other git-annex commands also honor annex.largefiles, including <b>git annex import</b>, <b>git annex addurl</b>, <b>git annex importfeed</b>, <b>git-annex assist</b>, and the <b>git-annex assistant</b>.</dd> 
 
<dd>This sets a default, which can be overridden by annex.largefiles attributes in <b>.gitattributes</b> files, or by <b>git config</b>.</dd> 
<dt><b>annex.dotfiles</b></dt> 
<dd>Normally, dotfiles and files inside dotdirs are assumed to be configuration files like .gitignore, whose content should always be part of the git repository, so they will not be added to the annex. Setting annex.dotfiles to true makes these files be added to the annex the same as any other file.</dd> 
 
<dd>This sets a default, which can be overridden by annex.dotfiles in <b>git config</b>.</dd> 
<dt><b>annex.addunlocked</b></dt> 
<dd>Commands like <b>git-annex add</b> default to adding files to the repository in locked form. This can make them add the files in unlocked form, the same as if git-annex-unlock(1) were run on the files.</dd> 
 
<dd>This can be set to &quot;true&quot; to add everything unlocked, or it can be a more complicated expression that matches files by name, size, or content. See git-annex-matching-expression(1) for details.</dd> 
 
<dd>This sets a default, which can be overridden by annex.addunlocked in <b>git config</b>.</dd> 
<dt><b>annex.autocommit</b></dt> 
<dd>Set to false to prevent the <b>git-annex assistant</b>, <b>git-annex assist</b> and <b>git-annex sync</b> from automatically committing changes to files in the repository.</dd> 
 
<dd>This sets a default, which can be overridden by annex.autocommit in <b>git config</b>.</dd> 
<dt><b>annex.resolvemerge</b></dt> 
<dd>Set to false to prevent merge conflicts in the checked out branch being automatically resolved by the <b>git-annex assitant</b>, <b>git-annex sync</b>, <b>git-annex pull</b>, <b></b>git-annex merge, and the <b>git-annex post-receive</b> hook.</dd> 
 
<dd>This sets a default, which can be overridden by annex.resolvemerge in <b>git config</b>.</dd> 
<dt><b>annex.synccontent</b></dt> 
<dd>Set to true to make <b>git-annex sync</b> default to transferring annexed content.</dd> 
 
<dd>Set to false to prevent <b>git-annex pull</b> and <b>git-annex</b> push from transferring annexed content.</dd> 
 
<dd>This sets a default, which can be overridden by annex.synccontent in <b>git config</b>.</dd> 
<dt><b>annex.synconlyannex</b></dt> 
<dd>Set to true to make <b>git-annex sync</b>, <b>git-annex pull</b> and git-annex push default to only operate on the git-annex branch and annexed content.</dd> 
 
<dd>This sets a default, which can be overridden by annex.synconlyannex in <b>git config</b>.</dd> 
<dt><b>annex.securehashesonly</b></dt> 
<dd>Set to true to indicate that the repository should only use cryptographically secure hashes (SHA2, SHA3) and not insecure hashes (MD5, SHA1) for content.</dd> 
 
<dd>When this is set, the contents of files using cryptographically insecure hashes will not be allowed to be added to the repository.</dd> 
 
<dd>Also, <b>git-annex fsck</b> will complain about any files present in the repository that use insecure hashes.</dd> 
 
<dd>Note that this is only read from the git-annex branch by <b>git annex init</b>, and is copied to the corresponding git config setting. So, changes to the value in the git-annex branch won't affect a repository once it has been initialized.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--set name value</b></dt> 
 
 
<dd>Set a value.</dd> 
<dt><b>--get name</b></dt> 
<dd>Get a value.</dd> 
<dt><b>--unset</b></dt> 
<dd>Unset a value.</dd> 
<dt><b>--show-origin name</b></dt> 
<dd>Explain where the value is configured, whether in the git-annex branch, or in a <b>git config</b> file, or <b>.gitattributes</b> file. When a value is configured in multiple places, displays the place and the value that will be used.</dd> 
 
<dd>Note that the parameter can be the name of one of the settings listed above, but also any other configuration setting supported by git-annex. For example, &quot;annex.backend&quot; cannot be set in the git-annex branch, but it can be set in <b>.gitattributes</b> or <b>git config</b> and this option can explain which setting will be used for it.</dd> 
<dt><b>--for-file file</b></dt> 
<dd>Can be used in combination with <b>--show-origin</b> to specify what filename to check for in <b>.gitattributes</b>.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>EXAMPLE</h2>
<p>Suppose you want to prevent git annex sync from committing changes to files, so a manual git commit workflow is used in all clones of the repository. Then run:</p>
<p> <br/> git annex config --set annex.autocommit false</p>
<p>If you want to override that in a partiticular clone, just use git config in the clone:</p>
<p> <br/> git config annex.autocommit true</p>
<p>And to get back to the default behavior:</p>
<p> <br/> git annex config --unset annex.autocommit</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p><a href="/docs/linux/man/1-git-config/">git-config</a>(1)</p>
<p>git-annex-vicfg(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
