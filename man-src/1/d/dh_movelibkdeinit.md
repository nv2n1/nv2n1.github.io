---
title: "dh_movelibkdeinit(1)"
name: "dh_movelibkdeinit"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_movelibkdeinit/"
description: "dh_movelibkdeinit – move libkdeinit4_*.so from public to the private directory"
---

<p>dh_movelibkdeinit – move libkdeinit4_*.so from public to the private directory</p> <h2>SYNOPSIS</h2>
<pre><code>dh_movelibkdeinit [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_movelibkdeinit</b> is a helper program which moves all installed <i>usr/lib/libkdeinit4_*.so</i> kdeinit &quot;shared&quot; executables from the public location to the private subdirectory <i>/usr/lib/kde4/libkdeinit</i>. libkdeinit*.so shared executables are not proper public shared libraries by definition and they are built as shared library only for performance purposes.</p>
<p>Please note, however, that in order for the moved executables to work properly, the following conditions must be met:</p>
<ul> <li>the package should depend on the kde4libs binary packages built with the &quot;-DLIBKDEINIT_INSTALL_DIR=/usr/lib/kde4/libkdeinit&quot; cmake flag (enabled since kde4libs 4:4.4.0). <b>dh_movelibkdeinit</b> will try to confirm this condition and it will do nothing if it is not met.</li> <li>the source package was built with the &quot;-DENABLE_LIBKDEINIT_RUNPATH=ON&quot; cmake flag. This flag is enabled by default when building using the debhelper kde build system as shipped in the 0.6.2 or later version of the <i>pkg-kde-tools</i> package.</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-X</b><i>item</i>, <b>--exclude</b> <i>item</i></dt> 
<dd>Do not move libkdeinit4_*.so files that contain &quot;item&quot; anywhere in their filename. You may use this option multiple times to build up a list of things to exclude.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Modestas Vainius &lt;modax@debian.org&gt;</p>
