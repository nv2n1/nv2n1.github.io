---
title: "update-pciids(8)"
name: "update-pciids"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-pciids/"
description: "update-pciids – download new version of the PCI ID list"
---

<p>update-pciids – download new version of the PCI ID list</p>
 <h2>SYNOPSIS</h2>
<pre><code>update-pciids [-q]</code></pre><h2>DESCRIPTION</h2>
<p><b>update-pciids</b> fetches the current version of the pci.ids file from the primary distribution site and installs it.</p>
<p>This utility requires curl, wget or lynx to be installed. If gzip or bzip2 are available, it automatically downloads the compressed version of the list.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b></dt> 
<dd>Be quiet and do not report anything except errors.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/share/misc/pci.ids</b></dt> 
<dd>Here we install the new list.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8), <b><a href="/docs/linux/man/5-pci-ids/">pci.ids</a></b>(5), <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1), <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1), <b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>The PCI Utilities are maintained by Martin Mares &lt;mj@ucw.cz&gt;.</p>
