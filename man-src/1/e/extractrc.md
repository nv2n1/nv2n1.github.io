---

title: "extractrc(1)"
name: "extractrc"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extractrc/"
description: "extractrc – Extract message strings from UI and GUI-RC files"
---

<p>extractrc – Extract message strings from UI and GUI-RC files</p> <h2>SYNOPSIS</h2>
<pre><code>extractrc [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>extractrc</b> finds all text tags and other message strings in the given files and writes the corresponding i18n() calls to standard output so that xgettext can parse them.</p>
<p>It understands both (Qt(TM)/KDE) designer's UI files and XML GUI-RC files.</p>
<p>This utility is part of the KDE Software Development Kit.</p> <h2>AUTHOR</h2>
<p><b>Ben Burton</b> &lt;bab@debian.org&gt;</p>
<p>Author.</p>
