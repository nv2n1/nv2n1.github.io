---
title: "pkgsanitychecks(1)"
name: "pkgsanitychecks"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkgsanitychecks/"
description: "pkgsanitychecks – run sanity checks on the package"
---

<p>pkgsanitychecks – run sanity checks on the package</p>
 <h2>SYNOPSIS</h2>
<pre><code>pkgsanitychecks directory</code></pre><h2>DESCRIPTION</h2>
<p><b>pkgsanitychecks</b> runs sanity checks on the binary packages and lets the build fail if the sanity checks don't pass.</p>
<p>The following checks are run:</p>
<dl> 
<dt><b>Location of public python modules</b></dt> 
<dd>Starting with python-2.6 the public python modules are expected to be placed in <i>/usr/lib/pythonX.Y/dist-packages</i> instead of <i>/usr/lib/pythonX.Y/site-packages.</i></dd> 
<dt><b>Files in /usr/local</b></dt> 
<dd>Checks if any files are placed in <i>/usr/local</i> instead of <i>/usr.</i></dd> 
<dt><b>Files in /usr/share/initramfs-tools/hooks/</b></dt> 
<dd>Checks if any files are placed in <i>/usr/share/initramfs-tools/hooks/</i> are not executable.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>NO_PKG_MANGLE</b></dt> 
<dd>If this variable is set to a nonempty value, then pkgsanitychecks is disabled. This is most useful if source packages build nested binary packages as part of their build.  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>pkgsanitychecks</b> is developed by Matthias Klose &lt;doko@ubuntu.com&gt;.</p>
