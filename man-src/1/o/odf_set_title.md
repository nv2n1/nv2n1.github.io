---
title: "odf_set_title(1)"
name: "odf_set_title"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odf_set_title/"
description: "odf_set_title – Set the title of a document using the first heading of the content"
---

<p>odf_set_title – Set the title of a document using the first heading of the content</p> <h2>USAGE</h2>
<p>odf_set_title &lt;filename&gt; &lt;new title&gt;</p> <h2>SYNOPSIS</h2>
<p>This sample script outputs the current title of an ODF file, then it replaces it using a command line argument as the new title. If the command line doesn't provide a new title, then the program uses the first heading text in the document body. If the document doesn't contain any heading element, nothing is changed.</p>
