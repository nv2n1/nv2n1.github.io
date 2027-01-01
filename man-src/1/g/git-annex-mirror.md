---
title: "git-annex-mirror(1)"
name: "git-annex-mirror"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-mirror/"
description: "git-annex-mirror – mirror content of files to/from another repository"
---

<p>git-annex-mirror – mirror content of files to/from another repository</p> <h2>SYNOPSIS</h2>
<pre><code>git annex mirror [path ...] [--to=remote|--from=remote]</code></pre><h2>DESCRIPTION</h2>
<p>This causes a destination repository to mirror a source repository.</p>
<p>Each specified file in the source repository is mirrored to the destination repository. If a file's content is present in the source repository, it is copied to the destination repository. If a file's content is not present in the source repository, it will be dropped from the destination repository when the numcopies setting allows.</p>
<p>Note that mirror does not sync the git repository, but only the file contents. Use git-annex-sync(1) for that.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--to=remote</b></dt> 
 
 
<dd>Use the local repository as the source repository, and mirror its contents to the remote.</dd> 
<dt><b>--from=remote</b></dt> 
<dd>Use the remote as the source repository, and mirror its contents to the local repository.</dd> 
<dt><b>--jobs=N</b> <b>-JN</b></dt> 
<dd>Enables parallel transfers with up to the specified number of jobs running at once. For example: <b>-J10</b></dd> 
 
<dd>Setting this to &quot;cpus&quot; will run one job per CPU core.</dd> 
<dt><b>--all</b> <b>-A</b></dt> 
<dd>Mirror all objects stored in the git annex, not only objects used by currently existing files.</dd> 
 
<dd>However, this bypasses checking the .gitattributes annex.numcopies setting when dropping files.</dd> 
 
<dd>This is the default behavior when running git-annex in a bare repository.</dd> 
<dt><b>--branch=ref</b></dt> 
<dd>Operate on files in the specified branch or treeish.</dd> 
 
<dd>Like --all, this bypasses checking the .gitattributes annex.numcopies setting when dropping files.</dd> 
<dt><b>--unused</b></dt> 
<dd>Operate on files found by last run of git-annex unused.</dd> 
<dt><b>--failed</b></dt> 
<dd>Operate on files that have recently failed to be transferred.</dd> 
<dt>matching options</dt> 
<dd>The git-annex-matching-options(1) can be used to control what to mirror.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
 
<dd>Note that unlike all other commands that support <b>--json</b>, this command outputs different types of json objects in different circumstances.</dd> 
<dt><b>--json-progress</b></dt> 
<dd>Include progress objects in JSON output.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-sync(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
