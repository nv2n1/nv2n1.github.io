---

title: "adddebug(1)"
name: "adddebug"
section: "1"
letter: "a"
url: "/docs/linux/man/1-adddebug/"
description: "adddebug – Modifies Makefile(s) to add debug info"
---

<p>adddebug – Modifies Makefile(s) to add debug info</p> <h2>SYNOPSIS</h2>
<pre><code>adddebug [-k] [-r] [-n]</code></pre><h2>DESCRIPTION</h2>
<p><b>adddebug</b> modifies the Makefile in the current directory (and optionally in its subdirectories) to add debug info (<b>-g3</b>). It will also remove optimisations (<b>-O[1-9]</b>).</p>
<p>This utility is part of the KDE Software Development Kit.</p> <h2>OPTIONS</h2>
<p><b>-k</b></p>
<p>Keep optimisations (do not remove <b>-O[1-9]?</b> flags which are removed by default).</p>
<p><b>-r</b></p>
<p>Recursively search through all subdirectories of the current directory and operate on every Makefile that is found.</p>
<p><b>-n</b></p>
<p>compile without NDEBUG and NO_DEBUG being defined (makes <b>kDebug</b> calls work)</p> <h2>AUTHOR</h2>
<p><b>Ben Burton</b> &lt;bab@debian.org&gt;</p>
<p>Author.</p>
