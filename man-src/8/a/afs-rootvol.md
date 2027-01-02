---
title: "afs-rootvol(8)"
name: "afs-rootvol"
section: "8"
letter: "a"
url: "/docs/linux/man/8-afs-rootvol/"
description: "afs-rootvol – Generate and populate root volumes for new AFS cells."
---

<p>afs-rootvol – Generate and populate root volumes for new AFS cells.</p> <h2>SYNOPSIS</h2>
<pre><code>afs-rootvol [--requirements-met] [--server server-name] [--partition partition-letter]</code></pre><h2>DESCRIPTION</h2>
<p>This script sets up an AFS cell's root volumes. It assumes that you already have a fileserver and database servers. The fileserver should have an empty root.afs. This script creates root.cell, user, and service and populates root.afs.</p> <h2>AUTHOR</h2>
<p>Sam Hartman &lt;hartmans@debian.org&gt;</p>
