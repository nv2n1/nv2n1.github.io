---
title: "deb-origin(5)"
name: "deb-origin"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-origin/"
description: "deb-origin – Vendor-specific information files"
---

<p>deb-origin – Vendor-specific information files</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/dpkg/origins/filename</code></pre><h2>DESCRIPTION</h2>
<p>The files in <b>/etc/dpkg/origins</b> can provide information about various vendors that are providing Debian packages. These files are usually used both to determine the behavior of tools and resulting contents during package builds targeting a specific vendor, and to describe the provenance of packages.</p>
<p>Packages can explicitly declare their vendor by including an <b>Origin</b> field, otherwise the vendor for a package without such field is assumed to be the one pointed to by the <i>default</i> origin symbolic link.</p>
<p>They contain a number of fields, or comments when the line starts with ‘<b>#</b>’. Each field begins with a tag, such as <b>Vendor</b> or <b>Parent</b>, followed by a colon and the body of the field. Fields are delimited only by field tags. In other words, field text may be multiple lines in length, but the tools will join lines when processing the body of the field.</p>
<p>The file should be named according to the vendor name. The usual convention is to name the vendor file using the vendor name in all lowercase, but some variation is permitted.</p>
<p>Namely (since dpkg 1.21.10), first, non-alphanumeric characters (‘<b>[^A-Za-z0-9]</b>’) are mapped to dashes (‘<b>-</b>’), then the resulting name will be tried in sequence by lower-casing it, keeping it as is, lower-casing then capitalizing it (that is upper-casing the first character), and only capitalizing it.</p> <h2>FIELDS</h2>
<dl> 
<dt><b>Vendor:</b> <i>vendor-name</i> (required)</dt> 
<dd>The value of this field determines the vendor name.</dd> 
<dt><b>Vendor-URL:</b> <i>vendor-url</i></dt> 
<dd>The value of this field determines the vendor URL.</dd> 
<dt><b>Bugs:</b> <i>bug-url</i></dt> 
<dd>The value of this field determines the type and address of the bug tracking system used by this vendor. It can be a mailto URL or a debbugs URL (e.g., debbugs://bugs.debian.org/).</dd> 
<dt><b>Parent:</b> <i>vendor-name</i></dt> 
<dd>The value of this field determines the vendor name of the vendor that this vendor derives from.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> Vendor: Debian
 Vendor-URL: https://www.debian.org/
 Bugs: debbugs://bugs.debian.org
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg-vendor/">dpkg-vendor</a></b>(1).</p>
