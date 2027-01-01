---
title: "git-annex-assist(1)"
name: "git-annex-assist"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-assist/"
description: "git-annex-assist – add files and sync changes with remotes"
---

<p>git-annex-assist – add files and sync changes with remotes</p> <h2>SYNOPSIS</h2>
<pre><code>git annex assist [remote ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command assists you in checking files into the repository and syncing with remotes. It's the simplest possible way to use git-annex at the command line, since only this one command needs to be run on a regular basis.</p>
<p>This command first adds any new files to the repository, and commits those as well as any modified files. Then it does the equivilant of running [[git-annex-pull](1) followed by git-annex-push(1).</p>
<p>This command operates on all files in the whole working tree, even when ran in a subdirectory. To limit it to operating on files in a subdirectory, use the <b>--content-of</b> option.</p>
<p>To block some files from being added to the repository, use <b>.gitignore</b> files.</p>
<p>By default, all files that are added are added to the annex, the same as when you run <b>git annex add</b>. If you configure annex.largefiles, files that it does not match will instead be added with <b>git add</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--message=msg</b> <b>-m msg</b></dt> 
 
 
<dd>Use this option to specify a commit message.</dd> 
 
<dd>If multiple -m options are given, their values are concatenated as separate paragraphs.</dd> 
<dt><b>--content-of=path</b> <b>-C path</b></dt> 
<dd>Only add, pull, and push files in the given path.</dd> 
 
<dd>This option can be repeated multiple times with different paths.</dd> 
<dt>Also all options supported by git-annex-pull(1) and</dt> 
<dd>git-annex-push(1) can be used.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-add(1)</p>
<p>git-annex-pull(1)</p>
<p>git-annex-push(1)</p>
<p>git-annex-sync(1)</p>
<p>git-annex-assistant(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
