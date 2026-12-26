---
title: "deb-override(5)"
name: "deb-override"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-override/"
description: "deb-override – Debian archive override file"
---

<p>deb-override – Debian archive override file</p> <h2>SYNOPSIS</h2>
<pre><code>override</code></pre><h2>DESCRIPTION</h2>
<p>While most information about a package can be found in the control file, some is managed centrally by the distribution czars rather than by the maintainer in order to offer some global consistency. This information is found in the override file.</p>
<p>The override file has a simple whitespace-delimited format. Comments are allowed (denoted with a <b>#</b>).</p>

<p><i>package</i> <i>priority</i> <i>section</i> [<i>maintainer-info</i>]</p>
<p><i>package</i> is the name of the package. Entries in the override file for packages not found in the tree of binary packages are ignored.</p>
<p><i>priority</i> and <i>section</i> correspond to the respective control fields available in the .deb. The allowed values are specific to each distribution archive.</p>
<p><i>maintainer-info</i>, if present, can be either the name of a maintainer for an unconditional override, or else <i>old-maintainer</i> <b>=&gt;</b> <i>new-maintainer</i> to perform a substitution.</p>
<p>The override files used to make the official Packages lists may be found in the <i>indices</i> directory on any Debian mirror.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg-scanpackages/">dpkg-scanpackages</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-scansources/">dpkg-scansources</a></b>(1), <b><a href="/docs/linux/man/1-apt-ftparchive/">apt-ftparchive</a></b>(1).</p>
