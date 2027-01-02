---
title: "afs-newcell(8)"
name: "afs-newcell"
section: "8"
letter: "a"
url: "/docs/linux/man/8-afs-newcell/"
description: "afs-newcell – Set up initial database server for AFS cell"
---

<p>afs-newcell – Set up initial database server for AFS cell</p> <h2>SYNOPSIS</h2>
<pre><code>afs-newcell [--requirements-met] [--admin admin_user]</code></pre><h2>DESCRIPTION</h2>
<p>This script sets up the initial AFS database and configures the first database/file server.</p>
<p>The <b>--requirements-met</b> option specifies that the initial requirements have been met and that the script can proceed without displaying the initial banner or asking for confirmation.</p>
<p>The <b>--admin</b> option specifies the name of the administrative user. This user will be given system:administrators and susers permission in the cell.</p> <h2>AUTHOR</h2>
<p>Sam Hartman &lt;hartmans@debian.org&gt;</p>
