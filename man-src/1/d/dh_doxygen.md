---

title: "dh_doxygen(1)"
name: "dh_doxygen"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_doxygen/"
description: "dh_doxygen – helps with packaging doxygen-generated documentation"
---

<p>dh_doxygen – helps with packaging doxygen-generated documentation</p> <h2>SYNOPSIS</h2>
<pre><code>dh_doxygen [debhelper options]
    [-Xitem] [directory...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_doxygen</b> is a debhelper program that prepares doxygen-generated documentation for inclusion in a Debian package. More specifically:</p>
<dl> 
<dt>•</dt> 
<dd>It removes <i>*.md5</i> and <i>*.map</i> files. These are created by doxygen to speed up incremental runs.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><i>directory</i></dt> 
<dd>By default, <b>dh_doxygen</b> scans your package looking for directories looking like they contain doxygen-generated documentation. However, if you explicitly provide one or more directories, only they will be processed.</dd> 
<dt><b>-X</b><i>item</i>, <b>--exclude=</b><i>item</i></dt> 
<dd>Exclude files that contain <i>item</i> anywhere in their filename from being symlinked, removed or checked for existence.</dd>
</dl> <h2>BUGS</h2>
<p>Probably.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1).</p>
<p>This program is meant to be used together with debhelper.</p> <h2>AUTHORS</h2>
<p>Jakub Wilk &lt;jwilk@debian.org&gt; Helmut Grohne &lt;helmut@subdivi.de&gt;</p>
