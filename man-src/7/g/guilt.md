---
title: "guilt(7)"
name: "guilt"
section: "7"
letter: "g"
url: "/docs/linux/man/7-guilt/"
description: "guilt – quilt on top of git"
---

<p>guilt – quilt on top of git</p> <h2>SYNOPSIS</h2>
<pre><code>guilt COMMAND [ARGS]</code></pre><h2>DESCRIPTION</h2>
<p>Andrew Morton originally developed a set of scripts for maintaining kernel patches outside of any SCM tool. Others extended these into a suite called quilt. The basic idea behind quilt is to maintain patches instead of maintaining source files. Patches can be added, removed or reordered, and they can be refreshed as you fix bugs or update to a new base revision. quilt is very powerful, but it is not integrated with the underlying SCM tools. This makes it difficult to visualize your changes.</p>
<p>Guilt allows one to use quilt functionality on top of a Git repository. Changes are maintained as patches which are committed into Git. Commits can be removed or reordered, and the underlying patch can be refreshed based on changes made in the working directory. The patch directory can also be placed under revision control, so you can have a separate history of changes made to your patches.</p> <h2>PATCHES DIRECTORY</h2>
<p>In Guilt, all the patches are stored in .git/patches/$branch/, where $branch is the name of the branch being worked on. This means that one can have a independent series of patches for each branch present in the repository. Each of these per-branch directories contains 3 special files:</p>
<p>guards: This file contains any guards that should be applied to the series when pushing. It is only present when guards are selected.</p>
<p>series: This file contains a list of all the patch filenames relative to the per-branch patch directory. Empty and commented out lines are ignored.</p>
<p>status: This file contains the state of the stack. What patches are applied.</p> <h2>HOOKS</h2>
<p>Any guilt operation may execute zero or more hook scripts which can be used to run any housekeeping commands or even abort the execution of the command.</p> <h2>HOOKS DIRECTORY</h2>
<p>Guilt follows the same basic design of hooks in Git itself. All Guilt hooks are executable files (generally shell scripts, but they can be anything the operating system can execute) in .git/hooks/guilt/.</p>
<p>The following hooks are supported:</p>

<p>delete &lt;patch name&gt;</p>
<p>Executed when a patch is deleted from the patch series via <b><a href="/docs/linux/man/1-guilt-delete/">guilt-delete</a></b>(1).</p> <h2>GUILT COMMANDS</h2>
<p>All commands must be called without a dash. e.g. <i>guilt add</i></p>

<p><b><a href="/docs/linux/man/1-guilt-add/">guilt-add</a></b>(1)</p>
<p>guilt-add - Add a file to git and guilt.</p>
<p><b><a href="/docs/linux/man/1-guilt-applied/">guilt-applied</a></b>(1)</p>
<p>guilt-applied - List applied patches.</p>
<p><b><a href="/docs/linux/man/1-guilt-branch/">guilt-branch</a></b>(1)</p>
<p>guilt-branch - Branch the entire patch series.</p>
<p><b><a href="/docs/linux/man/1-guilt-commit/">guilt-commit</a></b>(1)</p>
<p>guilt-commit - Commit specified number of patches.</p>
<p><b><a href="/docs/linux/man/1-guilt-delete/">guilt-delete</a></b>(1)</p>
<p>guilt-delete - Delete a patch.</p>
<p><b><a href="/docs/linux/man/1-guilt-diff/">guilt-diff</a></b>(1)</p>
<p>guilt-diff - Outputs various diffs.</p>
<p><b><a href="/docs/linux/man/1-guilt-export/">guilt-export</a></b>(1)</p>
<p>guilt-export - Export a patch series (to be used by quilt).</p>
<p><b><a href="/docs/linux/man/1-guilt-files/">guilt-files</a></b>(1)</p>
<p>guilt-files - Print the list of files that the topmost patch changes.</p>
<p><b><a href="/docs/linux/man/1-guilt-fold/">guilt-fold</a></b>(1)</p>
<p>guilt-fold - Fold a specified patch into the topmost applied patch.</p>
<p><b><a href="/docs/linux/man/1-guilt-fork/">guilt-fork</a></b>(1)</p>
<p>guilt-fork - Fork the topmost applied patch.</p>
<p><b><a href="/docs/linux/man/1-guilt-graph/">guilt-graph</a></b>(1)</p>
<p>guilt-graph - Create a patch dependency graph.</p>
<p><b><a href="/docs/linux/man/1-guilt-guard/">guilt-guard</a></b>(1)</p>
<p>guilt-guard - Assign guards to patches.</p>
<p><b><a href="/docs/linux/man/1-guilt-header/">guilt-header</a></b>(1)</p>
<p>guilt-header - Print a patch header.</p>
<p><b><a href="/docs/linux/man/1-guilt-help/">guilt-help</a></b>(1)</p>
<p>guilt-help - open man page of a guilt command.</p>
<p><b><a href="/docs/linux/man/1-guilt-import-commit/">guilt-import-commit</a></b>(1)</p>
<p>guilt-import-commit - Import one or more commits as patches.</p>
<p><b><a href="/docs/linux/man/1-guilt-import/">guilt-import</a></b>(1)</p>
<p>guilt-import - Import specified patch file.</p>
<p><b><a href="/docs/linux/man/1-guilt-init/">guilt-init</a></b>(1)</p>
<p>guilt-init - Initialize guilt for use in a git repository.</p>
<p><b><a href="/docs/linux/man/1-guilt-new/">guilt-new</a></b>(1)</p>
<p>guilt-new - Create a new patch.</p>
<p><b><a href="/docs/linux/man/1-guilt-next/">guilt-next</a></b>(1)</p>
<p>guilt-next - Output the name of next patch to be pushed.</p>
<p><b><a href="/docs/linux/man/1-guilt-patchbomb/">guilt-patchbomb</a></b>(1)</p>
<p>guilt-patchbomb - Email a series of commits interactively.</p>
<p><b><a href="/docs/linux/man/1-guilt-pop/">guilt-pop</a></b>(1)</p>
<p>guilt-pop - Pop patches from the tree.</p>
<p><b><a href="/docs/linux/man/1-guilt-prev/">guilt-prev</a></b>(1)</p>
<p>guilt-prev - Output name of second topmost applied patch.</p>
<p><b><a href="/docs/linux/man/1-guilt-push/">guilt-push</a></b>(1)</p>
<p>guilt-push - Push patches onto the tree.</p>
<p><b><a href="/docs/linux/man/1-guilt-rebase/">guilt-rebase</a></b>(1)</p>
<p>guilt-rebase - Rebase pushed patches.</p>
<p><b><a href="/docs/linux/man/1-guilt-refresh/">guilt-refresh</a></b>(1)</p>
<p>guilt-refresh - Refresh topmost applied patch.</p>
<p><b><a href="/docs/linux/man/1-guilt-repair/">guilt-repair</a></b>(1)</p>
<p>guilt-repair - Repair the repository state.</p>
<p><b><a href="/docs/linux/man/1-guilt-rm/">guilt-rm</a></b>(1)</p>
<p>guilt-rm - Remove a file from the git tree and guilt.</p>
<p><b><a href="/docs/linux/man/1-guilt-select/">guilt-select</a></b>(1)</p>
<p>guilt-select - Select guards to apply when pushing patches.</p>
<p><b><a href="/docs/linux/man/1-guilt-series/">guilt-series</a></b>(1)</p>
<p>guilt-series - Print the stack of patches.</p>
<p><b><a href="/docs/linux/man/1-guilt-status/">guilt-status</a></b>(1)</p>
<p>guilt-status - Print the status of files since the last refresh.</p>
<p><b><a href="/docs/linux/man/1-guilt-top/">guilt-top</a></b>(1)</p>
<p>guilt-top - Output name of topmost applied patch.</p>
<p><b><a href="/docs/linux/man/1-guilt-unapplied/">guilt-unapplied</a></b>(1)</p>
<p>guilt-unapplied - List all unapplied patches.</p> <h2>AUTHOR</h2>
<p>Written by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>DOCUMENTATION</h2>
<p>Documentation by Brandon Philips &lt;<b>brandon@ifup.org</b>[2]&gt; and Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>GUILT</h2>
<p>Part of the <b><a href="/docs/linux/man/7-guilt/">guilt</a></b>(7) suite (Generated for Guilt v0.36)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>jeffpc@josefsipek.net</dd>
</dl>
<p>mailto:jeffpc@josefsipek.net</p>
<dl> 
<dt> 2.</dt> 
<dd>brandon@ifup.org</dd>
</dl>
<p>mailto:brandon@ifup.org</p>
