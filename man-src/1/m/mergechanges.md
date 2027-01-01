---
title: "mergechanges(1)"
name: "mergechanges"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mergechanges/"
description: "mergechanges – merge multiple changes files"
---

<p>mergechanges – merge multiple changes files</p> <h2>SYNOPSIS</h2>
<pre><code>mergechanges [-d] [-f] [-S] [-i] file1 file2 [file...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mergechanges</b> merges two or more <i>.changes</i> files, merging the Architecture, Description and Files (and Checksums-*, if present) fields of the two. There are checks made to ensure that the changes files are from the same source package and version and use the same changes file Format. The first changes file is used as the basis and the information from the later ones is merged into it.</p>
<p>The output is normally written to <i>stdout</i>. If the <b>-f</b> option is given, the output is written to <i>package</i>_<i>version</i>_multi.changes instead, in the same directory as the first changes file listed.</p>
<p>If the <b>-d</b> option is given and the output is generated successfully, the input files will be deleted.</p>
<p>If the <b>-i</b> or <b>--indep</b> option is given, source packages and architecture-independent (Architecture: all) packages are included in the output, but architecture-dependent packages are not.</p>
<p>If the <b>-S</b> or <b>--source</b> option is given, only source packages are included in the output.</p> <h2>AUTHOR</h2>
<p>Gergely Nagy &lt;algernon@debian.org&gt;, modifications by Julian Gilbey &lt;jdg@debian.org&gt;, Mark Hymers &lt;mhy@debian.org&gt;, Adam D. Barratt &lt;adam@adam-barratt.org.uk&gt;, and Simon McVittie &lt;smcv@debian.org&gt;.</p>
