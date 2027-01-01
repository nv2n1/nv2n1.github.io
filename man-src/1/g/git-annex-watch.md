---
title: "git-annex-watch(1)"
name: "git-annex-watch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-watch/"
description: "git-annex-watch – daemon to watch for changes"
---

<p>git-annex-watch – daemon to watch for changes</p> <h2>SYNOPSIS</h2>
<pre><code>git annex watch</code></pre><h2>DESCRIPTION</h2>
<p>Watches for changes to files in the current directory and its subdirectories, and takes care of automatically adding new files, as well as dealing with deleted, copied, and moved files. With this running as a daemon in the background, you no longer need to manually run git commands when manipulating your files.</p>
<p>By default, all new files in the directory will be added to the repository. (Including dotfiles.) To block some files from being added, use <b>.gitignore</b> files.</p>
<p>By default, all files that are added are added to the annex, the same as when you run <b>git annex add</b>. If you configure annex.largefiles, files that it does not match will instead be added with <b>git add</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--foreground</b></dt> 
 
 
<dd>Avoid forking to the background.</dd> 
<dt><b>--stop</b></dt> 
<dd>Stop a running daemon in the current repository.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-assistant(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
