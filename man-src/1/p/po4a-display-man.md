---
title: "po4a-display-man(1)"
name: "po4a-display-man"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po4a-display-man/"
description: "po4a-display-man – display a translated man page according to a PO"
---

<p>po4a-display-man – display a translated man page according to a PO</p> <h2>SYNOPSIS</h2>
<pre><code>po4a-display-man -p PO_FILE [-m MASTER_FILE] [-o PO4A_OPT]</code></pre><h2>DESCRIPTION</h2>
<p>Translators can use <b>po4a-display-man</b> to see how their translation of a man page will be rendered to the end users, without recompiling and reinstalling the whole project.</p>
<p>This script only works with man pages written directly in <i>nroff</i> and handled by the po4a's <i>man</i> module. Manual pages generated from other formats, like DocBook or POD, are not supported. See <b>po4a-display-pod</b>(1) for an equivalent supporting <i>POD</i> documents.</p> <h2>OPTIONS</h2>
<p><b>-p </b><i>PO_FILE</i></p>
<p>The PO file containing the translations.</p>
<p><b>-m </b><i>MASTER_FILE</i></p>
<p>The original man page. It can be the absolute or relative path to the original man page (gzipped or not), the name of the man page or the name and section of the man page (using the man.section format). When the master document is not provided with the <b>-m</b> option, <b>po4a-display-man</b> tries to find the original man page based on the line reference of the first string in the PO.</p>
<p><b>-o </b><i>PO4A_OPT</i></p>
<p>Some options to pass to <b><a href="/docs/linux/man/1-po4a-translate/">po4a-translate</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b>po4a-display-pod</b>(1)</p> <h2>AUTHOR</h2>
<p>Thomas Huriaux</p>
