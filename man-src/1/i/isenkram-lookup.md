---
title: "isenkram-lookup(1)"
name: "isenkram-lookup"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isenkram-lookup/"
description: "isenkram-lookup – look up hardware related packages relevant for this machine"
---

<p>isenkram-lookup - look up hardware related packages relevant for this machine</p> <h2>SYNOPSIS</h2>
<pre><code>isenkram-lookup [--help|-h] [modalias] ...</code></pre><h2>DESCRIPTION</h2>
<p>Extract all modalias values present in /proc on the current machine, and check if these modalias values map to installable packages.</p>
<p>If arguments are given, these are interpreted as a modalias value and used instead of the modalias values present on the current machine.</p>
<p>You can run this to locate all modalias strings for your machine:</p> <p>find /sys/devices -name modalias -print0 | xargs -0 sort -u</p><h2>OPTIONS</h2>
<p>There are no options.</p> <h2>SEE ALSO</h2> <dl> 
<dt>•</dt> 
<dd>isenkramd(1), isenkram-autoinstall-firmware(8), isenkram-pkginstall(8)</dd>
</dl><h2>Author</h2>
<p>The isenkram system is written Petter Reinholdtsen and others. This manual page for isenkram-lookup was written by Petter Reinholdtsen.</p> <h2>Copyright</h2>
<p>GPL v2+</p>
