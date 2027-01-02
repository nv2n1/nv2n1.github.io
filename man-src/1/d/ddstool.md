---
title: "ddstool(1)"
name: "ddstool"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ddstool/"
description: "ddstool – simple shell script to manage dds tapes"
---

<p>ddstool – simple shell script to manage dds tapes</p> <h2>SYNOPSIS</h2>
<pre><code>ddstool &lt;command&gt; &lt;options&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ddstool</b> command. This manual page was written for the Debian GNU/Linux distribution (but may be used by others), because the original program does not have a manual page.</p>
<p>Since the version of tar now shipping in Debian does not contain the patch necessary to support the --record-file option, this program will do nothing useful unless you're running a locally patched version of tar.</p>
<p>First label a tape:</p> <p>ddstool create-label 'unique-string and more'</p>
<p>To archive something:</p><p>ddstool append pathnames...</p>
<p>To delete the old index-files and make a new label:</p><p>ddstool new-label 'unique-string and more strings'</p>
<p>Each index is stored by the pathnames:</p><p>$A/$unique-string.$file-number (soft link)</p>
<p>$A/$timestamp-of-the-tapelabel.$file-number (file)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Christian Schwarz for the Debian GNU/Linux system.</p>
