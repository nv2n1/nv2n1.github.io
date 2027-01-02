---
title: "hrename(1)"
name: "hrename"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hrename/"
description: "hrename – rename or move an HFS file or directory"
---

<p>hrename – rename or move an HFS file or directory</p> <h2>SYNOPSIS</h2>
<pre><code>hrename hfs-src-path [...] hfs-target-path</code></pre><h2>DESCRIPTION</h2>
<p><b>hrename</b> changes the name and/or location of one or more files or directories. If only one source path is specified and the target path is in the same directory as the source, only the name is changed. Otherwise the source object is moved as well as possibly being renamed.</p>
<p>If multiple source paths are specified, the target must be a directory, and all of the source objects will be moved into it (keeping the same names.)</p>
<p>If the source path refers to the root directory of a volume, the volume name will be changed. The root directory cannot be moved. Note that volume names can only have 1-27 characters, while all other names may have 1-31 characters.</p> <h2>SEE ALSO</h2>
<p>hfsutils(1)</p> <h2>FILES</h2>
<p>$HOME/.hcwd</p> <h2>AUTHOR</h2>
<p>Robert Leslie &lt;rob@mars.org&gt;</p>
