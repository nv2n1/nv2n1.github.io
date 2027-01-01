---
title: "git-annex-add(1)"
name: "git-annex-add"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-add/"
description: "git-annex-add – adds files to the git annex"
---

<p>git-annex-add – adds files to the git annex</p> <h2>SYNOPSIS</h2>
<pre><code>git annex add [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>Adds the specified files to the annex. If a directory is specified, acts on all files inside the directory and its subdirectories. If no path is specified, adds files from the current directory and below.</p>
<p>Files that are already checked into git and are unmodified, or that git has been configured to ignore will be silently skipped.</p>
<p>If annex.largefiles is configured (in git config, gitattributes, or git-annex config), and does not match a file, <b>git annex add</b> will behave the same as <b>git add</b> and add the non-large file directly to the git repository, instead of to the annex. (By default dotfiles and the contents of dotdirs) are assumed to not be large, and are added directly to git, but annex.dotfiles can be configured to annex those too.) See the git-annex manpage for documentation of these and other configuration settings.</p>
<p>By default, large files are added to the annex in locked form, which prevents further modification of their content until unlocked by git-annex-unlock(1). (This is not the case however when a repository is in a filesystem not supporting symlinks.) The annex.addunlocked git config (and git-annex config) can be used to change this behavior.</p>
<p>This command can also be used to add symbolic links, both symlinks to annexed content, and other symlinks.</p> <h2>EXAMPLES</h2><p> # git annex add foo bar <br/> add foo ok <br/> add bar ok <br/> # git commit -m added</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-check-gitignore</b></dt> 
 
 
<dd>Add gitignored files.</dd> 
<dt><b>--force-large</b></dt> 
<dd>Treat all files as large files, ignoring annex.largefiles and annex.dotfiles configuration, and add to the annex.</dd> 
<dt><b>--force-small</b></dt> 
<dd>Treat all files as small files, ignoring annex.largefiles and annex.dotfiles and annex.addsmallfiles configuration, and add to git.</dd> 
<dt><b>--backend</b></dt> 
<dd>Specifies which key-value backend to use.</dd> 
<dt>file matching options</dt> 
<dd>Many of the git-annex-matching-options(1) can be used to specify files to add.</dd> 
 
<dd>For example: <b>--largerthan=1GB</b></dd> 
<dt><b>--jobs=N</b> <b>-JN</b></dt> 
<dd>Adds multiple files in parallel. This may be faster. For example: <b>-J4</b></dd> 
 
<dd>Setting this to &quot;cpus&quot; will run one job per CPU core.</dd> 
<dt><b>--update</b> <b>-u</b></dt> 
<dd>Like <b>git add --update</b>, this does not add new files, but any updates to tracked files will be added to the index.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Output what would be done for each file, but avoid making any changes.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-progress</b></dt> 
<dd>Include progress objects in JSON output.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt><b>--batch</b></dt> 
<dd>Enables batch mode, in which a file to add is read in a line from stdin, the file is added, and repeat.</dd> 
 
<dd>Note that if a file is skipped (due to not existing, being gitignored, already being in git, or doesn't meet the matching options), an empty line will be output instead of the normal output produced when adding a file.</dd> 
<dt><b>-z</b></dt> 
<dd>Makes the <b>--batch</b> input be delimited by nulls instead of the usual newlines.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-unlock(1)</p>
<p>git-annex-lock(1)</p>
<p>git-annex-undo(1)</p>
<p>git-annex-import(1)</p>
<p>git-annex-unannex(1)</p>
<p>git-annex-reinject(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
