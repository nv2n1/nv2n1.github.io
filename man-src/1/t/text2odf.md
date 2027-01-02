---
title: "text2odf(1)"
name: "text2odf"
section: "1"
letter: "t"
url: "/docs/linux/man/1-text2odf/"
description: "text2odf – Text to OpenDocument conversion"
---

<p>text2odf – Text to OpenDocument conversion</p> <h2>SYNOPSIS</h2>
<pre><code>cat sourcefile.txt | text2odf targetfile.odt</code></pre><h2>DESCRIPTION</h2>
<p>This filter creates an OpenDocument (ODF) file and fills it with the text coming through the standard entry. The target file is created, and any existing file with the same name is replaced. To avoid this behaviour and append the text to an existing ODF file, just remove the create =&gt; 'text' option in the script.</p>
