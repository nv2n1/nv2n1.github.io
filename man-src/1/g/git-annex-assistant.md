---
title: "git-annex-assistant(1)"
name: "git-annex-assistant"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-assistant/"
description: "git-annex-assistant – daemon to add files and automatically sync changes"
---

<p>git-annex-assistant – daemon to add files and automatically sync changes</p> <h2>SYNOPSIS</h2>
<pre><code>git annex assistant</code></pre><h2>DESCRIPTION</h2>
<p>Watches for changes to files in the current directory and its subdirectories, and automatically syncs them to other remotes. This includes adding new files. New files published to remotes by others are also automatically downloaded.</p>
<p>By default, all new files in the directory will be added to the repository. (Including dotfiles.) To block some files from being added, use <b>.gitignore</b> files.</p>
<p>By default, all files that are added are added to the annex, the same as when you run <b>git annex add</b>. If you configure annex.largefiles, files that it does not match will instead be added with <b>git add</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--autostart</b></dt> 
 
 
<dd>Automatically starts the assistant running in each repository listed in the file <b>~/.config/git-annex/autostart</b></dd> 
 
<dd>This is typically started at boot, or when you log in.</dd> 
<dt><b>--startdelay=N</b></dt> 
<dd>Wait N seconds before running the startup scan. This process can be expensive and you may not want to run it immediately upon login.</dd> 
 
<dd>When --autostart is used, defaults to --startdelay=5.</dd> 
<dt><b>--foreground</b></dt> 
<dd>Avoid forking to the background.</dd> 
<dt><b>--stop</b></dt> 
<dd>Stop a running daemon in the current repository.</dd> 
<dt><b>--autostop</b></dt> 
<dd>The complement to --autostart; stops all running daemons in the repositories listed in the autostart file.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-watch(1)</p>
<p>git-annex-assist(1)</p>
<p>git-annex-schedule(1)</p>
<p>For more details about the git-annex assistant, see &lt;https://git-annex.branchable.com/assistant/&gt;</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
