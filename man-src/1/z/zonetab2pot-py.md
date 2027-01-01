---
title: "zonetab2pot.py(1)"
name: "zonetab2pot-py"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zonetab2pot-py/"
description: "zonetab2pot.py – Converts a timezone list to a PO file template."
---

<p>zonetab2pot.py – Converts a timezone list to a PO file template.</p> <h2>SYNOPSIS</h2>
<pre><code>zonetab2pot.py [timezone-list]</code></pre><h2>DESCRIPTION</h2>
<p><b>zonetab2pot.py</b> reads the timezone list given on the command-line and converts it to a gettext message file (PO-file) template containing the names of the individual timezones.</p>
<p>The given timezone list should be in the same format as the system zone.tab. If no timezone list is specified on the command-line, /usr/share/zoneinfo/zone.tab will be used.</p>
<p>The new PO-file template will be written to standard output.</p>
<p>This utility is part of the KDE Software Development Kit.</p> <h2>AUTHORS</h2>
<p>zonetab2pot.py was written by Lukas Tinkl&lt;lukas@kde.org&gt;</p>
<p>This manual page was prepared by Ben Burton&lt;bab@debian.org&gt;</p> <h2>AUTHOR</h2>
<p><b>Ben Burton</b> &lt;&gt;</p>
<p>Author.</p>
