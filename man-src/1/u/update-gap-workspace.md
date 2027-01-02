---
title: "update-gap-workspace(1)"
name: "update-gap-workspace"
section: "1"
letter: "u"
url: "/docs/linux/man/1-update-gap-workspace/"
description: "update-gap-workspace – manage a GAP workspace."
---

<p>update-gap-workspace – manage a GAP workspace.</p> <h2>SYNOPSIS</h2>
<p>update-gap-workspace</p><p>update-gap-workspace update</p><dl> 
 
<dd>Create or update the GAP workspace.</dd>
</dl><p>update-gap-workspace delete</p><dl> 
 
<dd>Delete the GAP workspace.</dd>
</dl><h2>DESCRIPTION</h2>
<p>At start up, GAP load all libraries and packages available on the system. This take several seconds. To save time, GAP can store the result of this initialisation in a `workspace'. <i>update-gap-workspace</i> help to manage such workspaces. <i>update-gap-workspace</i> can be run as root to manage the system-wide workspace. <i>update-gap-workspace</i> can be run as a normal user. In this case the workspace is stored in $HOME/gap/workspace.gz.</p>
<p>Note that you need to rebuild the workspace each time GAP packages are added, removed or updated. To automate that task, if the system-wide workspace exists, it is automatically updated whenever a GAP-related Debian package is installed or upgraded.</p>
<p>The gap script will automatically load such workspace at start up.</p> <h2>FILES</h2>
<p><i>/var/lib/gap/workspace.gz:</i></p>
<p>The system-wide GAP workspace.</p><p><i>$HOME/gap/workspace.gz:</i></p><p>The user-specific GAP workspace.</p> <h2>SEE ALSO</h2>
<p><i>gap(1),</i> <i>The `SaveWorkspace' function in the GAP manual.</i></p> <h2>AUTHOR</h2>
<p>Bill Allombert &lt;ballombe@debian.org&gt;</p> <h2>NOTES</h2>
<p>We are considering enabling the system-wide workspace per default, though this feature could be too confusing for old-time GAP users. If you have opinions about it, please mail &lt;gap@packages.debian.org&gt;.</p>
