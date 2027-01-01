---
title: "po4a-display-pod(1)"
name: "po4a-display-pod"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po4a-display-pod/"
description: "po4a-display-pod – display of a translated POD file according to a PO"
---

<p>po4a-display-pod – display of a translated POD file according to a PO</p> <h2>SYNOPSIS</h2>
<pre><code>po4a-display-pod -p PO_FILE -m POD_FILE [-o PO4A_OPT]</code></pre><h2>DESCRIPTION</h2>
<p>Translators can use <b>po4a-display-pod</b> to see how their translation of a man page will be rendered to the end users, without recompiling and reinstalling the whole project. Most of the time, the POD file is only available in source package or embedded in Perl script.</p> <h2>OPTIONS</h2>
<p><b>-p </b><i>PO_FILE</i></p>
<p>The PO file containing the translations.</p>
<p><b>-m </b><i>POD_FILE</i></p>
<p>The original POD file used by po4a to generate PO file.</p>
<p><b>-o </b><i>PO4A_OPT</i></p>
<p>Some options to pass to <b><a href="/docs/linux/man/1-po4a-translate/">po4a-translate</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b>po4a-display-man</b>(1)</p> <h2>AUTHOR</h2>
<p>Florentin Duneau</p>
