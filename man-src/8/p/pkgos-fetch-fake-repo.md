---
title: "pkgos-fetch-fake-repo(8)"
name: "pkgos-fetch-fake-repo"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pkgos-fetch-fake-repo/"
description: "pkgos-fetch-fake-repo – prepear repository(folder) which contain Packages.gz and Sources.gz files of target distribution."
---

<p>pkgos-fetch-fake-repo – prepear repository(folder) which contain Packages.gz and Sources.gz files of target distribution.</p> <h2>SYNOPSIS</h2>
<pre><code>pkgos-fetch-fake-repo</code></pre><h2>DESCRIPTION</h2>
<p><b>pkgos-fetch-fake-repo</b> prepares a /etc/pkgos/fake-${TARGET_DISTRO}-mirror folder with Packages.gz and Sources.gz files so that we can later on use the madison-lite script when using pkgos-parse-requirements. Indeed, using rmadison for this task is a way too slow, considering the average amount of dependency in a typical OpenStack component.</p> <h2>OPTIONS</h2>
<p>The <b>pkgos-fetch-fake-repo</b> does not take any options.</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Script is written by Thomas Goirand &lt;zigo@debian.org&gt;</p>
<dl> 
<dt>Man page is written by Andrii Kroshchenko &lt;akroshchenko@mirantis.com&gt;</dt> 

</dl>
