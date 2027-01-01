---
title: "suspicious-source(1)"
name: "suspicious-source"
section: "1"
letter: "s"
url: "/docs/linux/man/1-suspicious-source/"
description: "suspicious-source – search for files that do not meet the GPL's definition of \"source\" for a work"
---

<p>suspicious-source – search for files that do not meet the GPL's definition of &quot;source&quot; for a work</p>
 <h2>SYNOPSIS</h2>
<pre><code>suspicious-source [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>suspicious-source</b> outputs a list of files which are probably not the source form of a work. This should be run in the root of a source tree to find files which might not be, in the definition from the GNU GPL, the &quot;preferred form of the work for making modifications to it&quot;.</p>
<p>The files inside version control system directories (like <i>.bzr/</i> or <i>CVS/</i>) are not considered.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print more information.</dd> 
<dt><b>-d </b><i>directory</i>, <b>--directory=</b><i>directory</i></dt> 
<dd>Check the files in the specified <i>directory</i> instead of the current directory.</dd> 
<dt><b>-m </b><i>mimetype</i>, <b>--mimetype=</b><i>mimetype</i></dt> 
<dd>Add <i>mimetype</i> to list of white-listed MIME types.</dd> 
<dt><b>-e </b><i>extension</i>, <b>--extension=</b><i>extension</i></dt> 
<dd>Add <i>extension</i> to list of white-listed extensions.  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>suspicious-source</b> and this manpage have been written by Benjamin Drung &lt;bdrung@debian.org&gt;.</p>
<p>Both are released under the ISC license.</p>
