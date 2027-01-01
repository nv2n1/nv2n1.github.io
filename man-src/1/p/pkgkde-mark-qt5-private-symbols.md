---
title: "pkgkde-mark-qt5-private-symbols(1)"
name: "pkgkde-mark-qt5-private-symbols"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkgkde-mark-qt5-private-symbols/"
description: "pkgkde-mark-qt5-private-symbols – a helper tool to mark private symbols in Qt symbols files"
---

<p><b>pkgkde-mark-qt5-private-symbols</b> - a helper tool to mark private symbols in Qt symbols files</p>
 <h2>SYNOPSIS</h2>
<pre><code>pkgkde-mark-qt5-private-symbols [ --write-results | --print-diff ]</code></pre><h2>DESCRIPTION</h2>
<p><b>pkgkde-mark-qt5-private-symbols</b> is a helper tool to mark private symbols inside symbols files based on version tags inserted by the Qt buildsystem.</p>
<p>Symbols that are tagged with <b>Qt_5_PRIVATE_API</b> will be marked as private.</p>
<p>If <b>--print-diff</b> option is passed, this script will print the diff into stdout instead of overwriting the original symbols files.</p>
 <h2>LICENSE</h2>
<p>This program is free software distributed under the terms of the Expat license.</p>
 <h2>AUTHORS</h2>
<p>Dmitry Shachnev &lt;mitya57@debian.org&gt;</p>
