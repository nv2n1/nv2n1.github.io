---
title: "runmirrors(1)"
name: "runmirrors"
section: "1"
letter: "r"
url: "/docs/linux/man/1-runmirrors/"
description: "runmirrors – Trigger downstream mirrors"
---

<p>runmirrors – Trigger downstream mirrors</p> <h2>SYNOPSIS</h2>
<pre><code>runmirrors</code></pre><h2>DESCRIPTION</h2>
<p><b>runmirrors</b> is part of the ftpsync suite for mirroring Debian and Debian-like repositories of packages. As there are way too many mirrors of Debian to populate them all from the machine that generates the archive (“ftp-master”), mirrors are organized in a tree-shaped hierarchy. Thus, every mirror has exactly one upstream from which it syncs, and each mirror can have any number of downstreams which in turn sync from it.</p> <h2>SEE ALSO</h2>
<p><b>ftpsync</b>(1), <b>runmirrors.conf</b>(5), <b>runmirrors.mirror</b>(5)</p> <h2>AUTHORS</h2>
<p>Debian mirror team.</p>
