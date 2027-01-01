---
title: "git-annex-get(1)"
name: "git-annex-get"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-get/"
description: "git-annex-get – make content of annexed files available"
---

<p>git-annex-get – make content of annexed files available</p> <h2>SYNOPSIS</h2>
<pre><code>git annex get [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>Makes the content of annexed files available in this repository. This will involve copying them from a remote repository, or downloading them, or transferring them from some kind of key-value store.</p>
<p>With no parameters, gets all annexed files in the current directory whose content was not already present. Paths of files or directories to get can be specified.</p> <h2>EXAMPLES</h2><p> # evince foo.pdf <br/> error: Unable to open document foo.pdf: No such file or directory <br/> # ls foo.pdf <br/> foo.pdf@ <br/> # git annex get foo.pdf <br/> get foo.pdf (from origin..) ok <br/> # evince foo.pdf</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--auto</b></dt> 
 
 
<dd>Rather than getting all the specified files, get only those that don't yet have the desired number of copies, or that are preferred content of the repository. See git-annex-preferred-content(1)</dd> 
<dt><b>--from=remote</b></dt> 
<dd>Normally git-annex will choose which remotes to get the content from, preferring remotes with lower costs. Use this option to specify which remote to use.</dd> 
 
<dd>Any files that are not available on the remote will be silently skipped.</dd> 
<dt><b>--jobs=N</b> <b>-JN</b></dt> 
<dd>Enables parallel download with up to the specified number of jobs running at once. For example: <b>-J10</b></dd> 
 
<dd>Setting this to &quot;cpus&quot; will run one job per CPU core.</dd> 
 
<dd>When files can be downloaded from multiple remotes, enabling parallel downloads will split the load between the remotes. For example, if the files are available on remotes A and B, then one file will be downloaded from A, and another file will be downloaded from B in parallel. (Remotes with lower costs are still preferred over higher cost remotes.)</dd> 
<dt>matching options</dt> 
<dd>The git-annex-matching-options(1) can be used to control what to get.</dd> 
<dt><b>--incomplete</b></dt> 
<dd>Resume any incomplete downloads of files that were started and interrupted at some point previously. Useful to pick up where you left off ... when you don't quite remember where that was.</dd> 
 
<dd>These incomplete files are the same ones that are listed as unused temp files by git-annex-unused(1).</dd> 
 
<dd>Note that the git-annex key will be displayed when downloading, as git-annex does not know the associated file, and the associated file may not even be in the current git working directory.</dd> 
<dt><b>--all</b> <b>-A</b></dt> 
<dd>Rather than specifying a filename or path to get, this option can be used to get all available versions of all files.</dd> 
 
<dd>This is the default behavior when running git-annex in a bare repository.</dd> 
<dt><b>--branch=ref</b></dt> 
<dd>Operate on files in the specified branch or treeish.</dd> 
<dt><b>--unused</b></dt> 
<dd>Operate on files found by last run of git-annex unused.</dd> 
<dt><b>--failed</b></dt> 
<dd>Operate on files that have recently failed to be transferred.</dd> 
 
<dd>Not to be confused with <b>--incomplete</b> which resumes only downloads that managed to transfer part of the content of a file.</dd> 
<dt><b>--key=keyname</b></dt> 
<dd>Use this option to get a specified key.</dd> 
<dt><b>--batch</b></dt> 
<dd>Enables batch mode, in which lines containing names of files to get are read from stdin.</dd> 
 
<dd>As each specified file is processed, the usual progress output is displayed. If the specified file's content is already present, or it does not match specified matching options, or it is not an annexed file, a blank line is output in response instead.</dd> 
 
<dd>Since the usual output while getting a file is verbose and not machine-parseable, you may want to use --json in combination with --batch.</dd> 
<dt><b>--batch-keys</b></dt> 
<dd>This is like <b>--batch</b> but the lines read from stdin are parsed as keys.</dd> 
<dt><b>-z</b></dt> 
<dd>Makes batch input be delimited by nulls instead of the usual newlines.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-progress</b></dt> 
<dd>Include progress objects in JSON output.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-drop(1)</p>
<p>git-annex-copy(1)</p>
<p>git-annex-move(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
