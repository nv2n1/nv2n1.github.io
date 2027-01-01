---
title: "git-annex-drop(1)"
name: "git-annex-drop"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-drop/"
description: "git-annex-drop – remove content of files from repository"
---

<p>git-annex-drop – remove content of files from repository</p> <h2>SYNOPSIS</h2>
<pre><code>git annex drop [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>Drops the content of annexed files from this repository, when possible.</p>
<p>git-annex will refuse to drop content if it cannot verify it is safe to do so. Usually this involves verifying that the content is stored in some other repository.</p>
<p>Content that is required to be stored in the repository will not be dropped even if enough copies exist elsewhere. See git-annex-required(1).</p>
<p>With no parameters, tries to drop all annexed files in the current directory. Paths of files or directories to drop can be specified.</p> <h2>EXAMPLES</h2><p> # git annex drop *.jpeg <br/> drop photo1.jpg (checking origin...) ok <br/> drop photo2.jpg (unsafe) <br/> Could only verify the existence of 0 out of 1 necessary copies</p>
<p> <br/> Rather than dropping this file, try using: git annex move</p>
<p> <br/> (Use --force to override this check, or adjust numcopies.) <br/> failed <br/> drop photo3.jpg (checking origin...) ok</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--from=remote</b></dt> 
 
 
<dd>Rather than dropping the content of files in the local repository, this option can specify a remote from which the files' contents should be removed.</dd> 
<dt><b>--fast</b></dt> 
<dd>When dropping from a remote, avoid doing anything when the remote is not believed to contain a file. Usually each file is attempted to be dropped from the remote. This can be faster, but might leave some files on the remote in some cases.</dd> 
<dt><b>--auto</b></dt> 
<dd>Rather than trying to drop all specified files, drop only those that are not preferred content of the repository, and avoid trying to drop files when there are not enough other copies for the drop to be possible. See git-annex-preferred-content(1)</dd> 
<dt><b>--force</b></dt> 
<dd>Use this option with care! It bypasses safety checks, and forces git-annex to delete the content of the specified files, even from the last repository that is storing their content. Data loss can result from using this option.</dd> 
<dt><b>--all</b> <b>-A</b></dt> 
<dd>Rather than specifying a filename or path to drop, this option can be used to drop all available versions of all files.</dd> 
 
<dd>This is the default behavior when running git-annex drop in a bare repository.</dd> 
 
<dd>Note that this bypasses checking the .gitattributes annex.numcopies setting and required content settings.</dd> 
<dt><b>--branch=ref</b></dt> 
<dd>Drop files in the specified branch or treeish.</dd> 
 
<dd>Note that this bypasses checking the .gitattributes annex.numcopies setting and required content settings.</dd> 
<dt><b>--unused</b></dt> 
<dd>Drop files found by last run of git-annex unused.</dd> 
 
<dd>Note that this bypasses checking the .gitattributes annex.numcopies setting and required content settings.</dd> 
<dt><b>--key=keyname</b></dt> 
<dd>Use this option to drop a specified key.</dd> 
 
<dd>Note that this bypasses checking the .gitattributes annex.numcopies setting and required content settings.</dd> 
<dt>matching options</dt> 
<dd>The git-annex-matching-options(1) can be used to specify what to drop.</dd> 
<dt><b>--jobs=N</b> <b>-JN</b></dt> 
<dd>Runs multiple drop jobs in parallel. This is particularly useful when git-annex has to contact remotes to check if it can drop files. For example: <b>-J4</b></dd> 
 
<dd>Setting this to &quot;cpus&quot; will run one job per CPU core.</dd> 
<dt><b>--batch</b></dt> 
<dd>Enables batch mode, in which lines containing names of files to drop are read from stdin.</dd> 
 
<dd>As each specified file is processed, the usual output is displayed. If a file's content is not present, or it does not match specified matching options, or it is not an annexed file, a blank line is output in response instead.</dd> 
<dt><b>--batch-keys</b></dt> 
<dd>This is like <b>--batch</b> but the lines read from stdin are parsed as keys.</dd> 
 
<dd>Note that this bypasses checking the .gitattributes annex.numcopies setting and required content settings.</dd> 
<dt><b>-z</b></dt> 
<dd>Makes the batch input be delimited by nulls instead of the usual newlines.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-get(1)</p>
<p>git-annex-move(1)</p>
<p>git-annex-copy(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
