---
title: "gffindxmlattr(1)"
name: "gffindxmlattr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gffindxmlattr/"
description: "gffindxmlattr – Find XML extended attributes by XPath query"
---

<p>gffindxmlattr – Find XML extended attributes by XPath query</p> <h2>SYNOPSIS</h2>
<pre><code>gffindxmlattr [-d depth] [-F delim] [XPath | [-f XPath-file]] path</code></pre><h2>DESCRIPTION</h2>
<p>gffindxmlattr finds XML extended attributes by a specified XPath expression, and displays path names and the corresponding XML extended attribute names. When a file is specified, XML extended attributes associated to the file are searched if there is the read permission.</p>
<p>When a directory is specified, files or directories within the depth are recursively searched. When 0 is specified for the depth, the specified directory is searched. If the depth is not specified, all files and directories under the specified directory are searched. If the negative value is specified, gffindxmlattr returns error. Directories that do not have execute permission cannot be searched.</p>
<p>gffindxmlattr displays path names and the corresponding XML extended attribute separated by the delim.</p> <h2>OPTIONS</h2>
<p><b>-d</b> depth</p>
<p>specifies the depth to be searched recursively.</p>
<p><b>-F</b> delim</p>
<p>specifies a delimiter that separates the path name and the XML extended attribute name. By detault, the delimiter is TAB.</p>
<p><b>-f</b> XPath-file</p>
<p>specifies a file that contains XPath expression.</p>
<p><b>-?</b></p>
<p>displays usage.</p> <h2>SEE ALSO</h2>
<p><b>gfxattr</b>(1)</p>
