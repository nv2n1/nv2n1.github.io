---
title: "convert-dtsv0(1)"
name: "convert-dtsv0"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convert-dtsv0/"
description: "convert-dtsv0 – Device Tree Compiler -- Conversion to Version 1"
---

<p><b>convert-dtsv0</b> - Device Tree Compiler -- Conversion to Version 1</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/bin/convert-dtsv0 [&lt;input_filename ... &gt;]</code></pre><h2>DESCRIPTION</h2>
<p>convert-dtsv0 is a small utility program which converts (DTS)</p>
<p>Device Tree Source from the obsolete version 0 to version 1. Version 1 DTS files are marked by line &quot;/dts-v1/;&quot; at the top of the file.</p>
<p>Each file passed will be converted to the new /dts-v1/ version by creating a new file with a &quot;v1&quot; appended the filename.</p>
<p>Comments, empty lines, etc. are preserved.</p> <h2>AUTHOR</h2>
<p><b>convert-dtsv0</b> was written by David Gibson &lt;david@gibson.dropbear.id.au&gt;. Since April 1, 2006, Jon Loeliger &lt;jdl@jdl.com&gt; assumes maintainership.</p>
<p>This manual page was written by Héctor Orón &lt;zumbi@debian.org&gt;, for the Debian project (but may be used by others).</p>
