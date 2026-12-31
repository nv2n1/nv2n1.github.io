---

title: "installcheck(1)"
name: "installcheck"
section: "1"
letter: "i"
url: "/docs/linux/man/1-installcheck/"
description: "installcheck – find out which packages cannot be installed"
---

<p>installcheck – find out which packages cannot be installed</p> <h2>SYNOPSIS</h2>
<pre><code>installcheck ARCH REPO1 REPO2... --nocheck NREPO1 NREPO2...</code></pre><h2>DESCRIPTION</h2>
<p>The installcheck tool checks if all packages in <i>REPO1</i>...<i>REPON</i> are installable. A package is installable if there is a set of packages from the repositories that satisfies its dependencies. The repositories after the <b>--nocheck</b> option are only used for dependency resolving, but the tool does not check if the packages in them are installable.</p>
<p>A Repository can be a solv file, a rpmmd <b>primary.xml.gz</b> file, a SUSE <b>packages</b> or <b>packages.gz</b> file, or a Debian <b>Packages</b> or <b>Packages.gz</b> file.</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
