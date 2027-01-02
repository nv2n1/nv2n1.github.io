---
title: "dh_pyppd(1)"
name: "dh_pyppd"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_pyppd/"
description: "dh_pyppd – Compress the CUPS PPDs using pyppd."
---

<p>dh_pyppd – Compress the CUPS PPDs using pyppd.</p> <h2>SYNOPSIS</h2>
<pre><code>dh_pyppd [--archive-filename=archvname] [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_pyppd</b> is a debhelper program that compresses PPDs installed under /usr/share using pyppd, removes them from the binary package and adds the needed Depends to the package's ${misc:Depends}.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--archive-filename</b>=<i>archvname</i></dt> 
<dd>Use the specified pyppd archive filename instead of deriving it from the binary package name (by dropping printer-driver-). This is usually not needed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Didier Raboud &lt;odyx@debian.org&gt;</p>
