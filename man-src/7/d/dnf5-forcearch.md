---
title: "dnf5-forcearch(7)"
name: "dnf5-forcearch"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dnf5-forcearch/"
description: "dnf5-forcearch – Forcearch Parameter"
---

<p>dnf5-forcearch – Forcearch Parameter</p> <h2>DESCRIPTION</h2>
<p>The <b>--forcearch=&lt;arch&gt;</b> parameter overrides the system architecture detected by DNF 5. It allows querying repositories for packages not compatible with your host system and installing them. Any architecture can be specified, but using a package with an architecture not supported natively by your CPU will require emulation of some kind, e.g. using qemu-user-static.</p>
<p><b>--forcearch</b> is supported by the following commands: <b>distro-sync</b>, <b>download</b>, <b>group</b>, <b>info</b>, <b>install</b>, <b>list</b>, <b>makecache</b>, <b>repo</b>, <b>repoquery</b>, <b>search</b>, and <b>swap</b>.</p> <h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 install --forcearch=aarch64 my-example-package</b></b></dt> 
<dd>Installs the version of <b>my-example-package</b> for the AArch64 architecture, regardless of the architecture of the host system.</dd> 
<dt><b><b>dnf5 download --forcearch=s390x hello</b></b></dt> 
<dd>Downloads the <b>hello</b> package for the s390x architecture.</dd> 
<dt><b><b>dnf5 repoquery --forcearch=aarch64 --arch=aarch64</b></b></dt> 
<dd>Query all packages available for the AArch64 architecture. If your system has a different native architecture, then both <b>--arch</b> and <b>--forcearch</b> are necessary here. <b>--arch</b> will filter for only packages with the <b>aarch64</b> architecture, and <b>--forcearch</b> sets the &quot;arch&quot; and &quot;basearch&quot; substitution variables to ensure the correct repositories are queried.</dd>
</dl><h2>SEE ALSO</h2> <pre>Tutorial to override the system architecture for C++ API users
Tutorial to override the system architecture for Python API users</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
