---
title: "gfxattr(1)"
name: "gfxattr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfxattr/"
description: "gfxattr – Manipulate extended attributes in Gfarm file system"
---

<p>gfxattr – Manipulate extended attributes in Gfarm file system</p> <h2>SYNOPSIS</h2>
<pre><code>gfxattr [-s | -g | -l | -r] [-x] [-c | -m] [-f xattrfile] file [xattrname]</code></pre><h2>DESCRIPTION</h2>
<p>gfxattr manipulates extended attributes and XML extended attributes of a specified file. An extended attribute consists of an attribute name and an attribute value, which are arbitrary strings. An XML extended attribute is an extended attribute having an XML attribute value. Since XML extended attributes have a different name space from extended attributes, the same attribute name can be used.</p>
<p>When the -x option is specified, XML extended attributes are manipulated. It is possible to search XML extended attributes by XPath query using gffindxmlattr command.</p>
<p>All files and directories in Gfarm file system can keep extended attributes. When removing a file or directory, the associated extended attributes are also removed.</p>
<p>Either -s, -g, -l, or -r option should be specified.</p> <h2>OPTIONS</h2>
<p><b>-s</b></p>
<p>sets a new value with an extended attribute xattrname for a specified file. With the -f option, the value can be specified by the file xattrfile instead of by the standard input. When neither -c nor -m option is specified, the extended attribute is overwritten if it is already set.</p>
<p><b>-g</b></p>
<p>reads a value with an extended attribute xattrname for a specified file.</p>
<p><b>-l</b></p>
<p>display a list of extended attributes for a specified file.</p>
<p><b>-r</b></p>
<p>removes a extended attribute xattrname for a specified file.</p>
<p><b>-x</b></p>
<p>manipulates XML extended attributes.</p>
<p><b>-c</b></p>
<p>sets a new extended attribute if it is not set. This option is used with the -s option.</p>
<p><b>-m</b></p>
<p>modifies the extended attribute if there it is. This option is used with the -s option.</p>
<p><b>-f</b> xattrfile</p>
<p>With the -s option, reads an extended attribute from the specified xattrfile instead of from the standard input. With the -g option, writes the extended attribute to the specified xattrfile instead of to the standard output.</p>
<p><b>-?</b></p>
<p>displays usage.</p> <h2>SEE ALSO</h2>
<p><b>gffindxmlattr</b>(1)</p>
