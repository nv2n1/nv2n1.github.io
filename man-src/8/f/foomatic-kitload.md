---
title: "foomatic-kitload(8)"
name: "foomatic-kitload"
section: "8"
letter: "f"
url: "/docs/linux/man/8-foomatic-kitload/"
description: "foomatic-kitload – installs a data kit into the foomatic database."
---

<p>foomatic-kitload – installs a data kit into the foomatic database.</p> <h2>SYNOPSIS</h2>
<pre><code>foomatic-kitload [ -k kit-dir] [ -d dest-dir]...</code></pre><h2>DESCRIPTION</h2>
<p><b>foomatic-kitload</b> installs a foomatic data kit into the local data library. It takes a <i>-k</i> <i>dirname</i> option, where <i>dirname</i> is the toplevel directory of a foomatic driver &quot;kit&quot;. A &quot;kit&quot; is a selection of XML source files arranged exactly as in the source/section of the master database (ie, opt/driver/printer/ subdirs).</p>
<p>Gimp-Print's foomatic-generator produces exactly such a kit.</p>
<p>Foomatic-kitload is moderately paranoid about kits: the kit must contain at least one of <i>printer</i>, <i>driver</i> or <i>opt</i>; the kit must contain only files ending in <i>.xml</i>, the kit cannot be the local library itself, etc. But it does not inspect the contents of the kit files in any way.</p>

 <h3>Options</h3>
<dl> 
<dt><b>-k</b><i> dirname</i></dt> 
<dd>dirname is the toplevel directory of a foomatic driver &quot;kit&quot;.</dd> 
<dt><b>-d</b><i> destdir</i></dt> 
<dd>destdir is a prefix to prepend to the install path. This will not normally be required, but is useful if installing into a temporary `staging area' prior to installing in the final destination.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>foomatic-kitload</b> returns 0 on success, 255 or something else when an error occurs.</p>
 <h2>AUTHOR</h2>
<p>Manfred Wassmann &lt;<i>manolo@NCC-1701.B.Shuttle.de</i>&gt; for the foomatic project using output from the associated binary.</p>
 <h2>BUGS</h2>
<p>Please post bug reports on</p>
<p>http://lists.freestandards.org/mailman/listinfo/printing-foomatic</p>
