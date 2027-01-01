---
title: "git-annex-fsck(1)"
name: "git-annex-fsck"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-fsck/"
description: "git-annex-fsck – find and fix problems"
---

<p>git-annex-fsck – find and fix problems</p> <h2>SYNOPSIS</h2>
<pre><code>git annex fsck [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command checks annexed files for consistency, and warns about or fixes any problems found. This is a good complement to <b>git fsck</b>.</p>
<p>The default is to check all annexed files in the current directory and subdirectories. With parameters, only the specified files are checked.</p>
<p>The problems fsck finds include files that have gotten corrupted, files whose content has somehow become lost, files that do not have the configured number of copies yet made, and keys that can be upgraded to a better format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--from=remote</b></dt> 
 
 
<dd>Check a remote, rather than the local repository.</dd> 
 
<dd>Note that by default, files will be copied from the remote to check their contents. To avoid this expensive transfer, and only verify that the remote still has the files that are expected to be on it, add the <b>--fast</b> option.</dd> 
<dt><b>--fast</b></dt> 
<dd>Avoids expensive checksum calculations (and expensive transfers when fscking a remote).</dd> 
<dt><b>--incremental</b></dt> 
<dd>Start a new incremental fsck pass, clearing records of all files that were checked in the previous incremental fsck pass.</dd> 
<dt><b>--more</b></dt> 
<dd>Skip files that were checked since the last incremental fsck pass was started.</dd> 
 
<dd>Note that before <b>--incremental</b> is used to start an incremental fsck pass, files that are checked are still recorded, and using this option will skip checking those files again.</dd> 
 
<dd>Resuming may redundantly check some files that were checked before. Any files that fsck found problems with before will be re-checked on resume. Also, checkpoints are made every 1000 files or every 5 minutes during a fsck, and it resumes from the last checkpoint, so if an incremental fsck is interrupted using eg ctrl-c, it will recheck files that didn't get into the last checkpoint.</dd> 
<dt><b>--incremental-schedule=time</b></dt> 
<dd>This makes a new incremental fsck be started only a specified time period after the last incremental fsck was started.</dd> 
 
<dd>The time is in the form &quot;10d&quot; or &quot;300h&quot;.</dd> 
 
<dd>Maybe you'd like to run a fsck for 5 hours at night, picking up each night where it left off. You'd like this to continue until all files have been fscked. And once it's done, you'd like a new fsck pass to start, but no more often than once a month. Then put this in a nightly cron job:</dd> 
 
<dd>git annex fsck --incremental-schedule 30d --time-limit 5h</dd> 
<dt><b>--numcopies=N</b></dt> 
<dd>Override the normally configured number of copies.</dd> 
 
<dd>To verify data integrity only while disregarding required number of copies, use <b>--numcopies=1</b>.</dd> 
<dt><b>--all</b> <b>-A</b></dt> 
<dd>Normally only the files in the currently checked out branch are fscked. This option causes all versions of all files to be fscked.</dd> 
 
<dd>This is the default behavior when running git-annex in a bare repository.</dd> 
<dt><b>--branch=ref</b></dt> 
<dd>Operate on files in the specified branch or treeish.</dd> 
<dt><b>--unused</b></dt> 
<dd>Operate on files found by last run of git-annex unused.</dd> 
<dt><b>--key=keyname</b></dt> 
<dd>Use this option to fsck a specified key.</dd> 
<dt>matching options</dt> 
<dd>The git-annex-matching-options(1) can be used to control what to fsck.</dd> 
<dt><b>--jobs=N</b> <b>-JN</b></dt> 
<dd>Runs multiple fsck jobs in parallel. For example: <b>-J4</b></dd> 
 
<dd>Setting this to &quot;cpus&quot; will run one job per CPU core.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Like all git-annex commands, this option makes only error and warning messages be displayed. This is particularly useful with fsck, which normally displays all the files it's checking even when there is no problem with them.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-repair(1)</p>
<p>git-annex-expire(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
