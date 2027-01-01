---
title: "git-annex-migrate(1)"
name: "git-annex-migrate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-migrate/"
description: "git-annex-migrate – switch data to different backend"
---

<p>git-annex-migrate – switch data to different backend</p> <h2>SYNOPSIS</h2>
<p>git annex migrate [path ...]</p><p>git annex migrate --update</p><h2>DESCRIPTION</h2>
<p>Changes the specified annexed files to use the default key-value backend (or the one specified with <b>--backend</b>). Only files whose content is currently present are migrated.</p>
<p>Note that the content is also still stored using the old keys after migration. When possible, hard links are used to avoid that taking up extra disk space. Use <b>git annex unused</b> to find and remove the old keys.</p>
<p>Normally, nothing will be done to specified files that are already using the new backend. However, if a backend changes the information it uses to construct a key, this can also be used to migrate files to use the new key format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--update</b></dt> 
 
 
<dd>This updates the local repository for migrations that were performed elsewhere. Only new migrations since the last time this was run will be performed.</dd> 
 
<dd>This does not modify the working tree, but only hard links (or in some cases copies) annex objects to their new keys.</dd> 
 
<dd><b>git-annex pull</b> and <b>git-annex sync --content</b> automatically do this, unless the <b>annex.syncmigrations</b> config is set to false.</dd> 
 
<dd>Note that older versions of git-annex did not record migrations in a way that this can use. Migrations performed with those older versions had to be manually run in each clone of the repository.</dd> 
<dt><b>--apply</b></dt> 
<dd>This applies all recorded migrations to the local repository. It is the non-incremental form of <b>--update</b>.</dd> 
 
<dd>One situation where this can be useful is when git-annex migrate --update has been run, but since then un-migrated objects have entered the repository. Using this option ensures that any such objects get migrated.</dd> 
 
<dd>Note that older versions of git-annex did not record migrations in a way that this can use. Migrations performed with those older versions had to be manually run in each clone of the repository.</dd> 
<dt><b>--backend</b></dt> 
<dd>Specify the new key-value backend to use for migrated data.</dd> 
<dt><b>--force</b></dt> 
<dd>Force migration of keys that are already using the new backend.</dd> 
<dt>file matching options</dt> 
<dd>The git-annex-matching-options(1) can be used to specify files to migrate.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 
 
<dt><b>--remove-size</b></dt> 
<dd>Keys often include the size of their content, which is generally a useful thing. In fact, this command defaults to adding missing size information to keys in most migrations. With this option, the size information is removed instead.</dd> 
 
<dd>One use of this option is to convert URL keys that were added by <b>git-annex addurl --fast</b> to ones that would have been added if that command was run with the <b>--relaxed</b> option. Eg:</dd> 
 
<dd>git-annex migrate --remove-size --backend=URL somefile</dd> 
 
<dd>To add back the size to an URL key, use this:</dd> 
 
<dd>git-annex migrate --backend=URL somefile</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-upgrade(1)</p>
<p>git-annex-backend(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
