---
title: "dnf4-modulesync(8)"
name: "dnf4-modulesync"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf4-modulesync/"
description: "dnf4-modulesync – DNF modulesync Plugin"
---

<p>dnf4-modulesync – DNF modulesync Plugin</p>
<p>Download packages from modules and/or create a repository with modular data.</p> <h2>SYNOPSIS</h2>
<pre><code>dnf modulesync [options] [&lt;module-spec&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p><i>modulesync</i> downloads packages from modules according to provided arguments and creates a repository with modular data in working directory. In environment with modules it is recommend to use the command for redistribution of packages, because DNF does not allow installation of modular packages without modular metadata on the system (Fail-safe mechanism). The command without an argument creates a repository like <i>createrepo_c</i> but with modular metadata collected from all available repositories.</p>
<p>See examples.</p> <h2>ARGUMENTS</h2> <dl> 
<dt><b><b>&lt;module-spec&gt;</b></b></dt> 
<dd>Module specification for the package to download. The argument is an optional.</dd>
</dl><h2>OPTIONS</h2>
<p>All general DNF options are accepted. Namely, the <b>--destdir</b> option can be used to specify directory where packages will be downloaded and the new repository created. See <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> <dl> 
<dt><b><b>-n, --newest-only</b></b></dt> 
<dd>Download only packages from the newest modules.</dd> 
<dt><b><b>--enable_source_repos</b></b></dt> 
<dd>Enable repositories with source packages</dd> 
<dt><b><b>--enable_debug_repos</b></b></dt> 
<dd>Enable repositories with debug-info and debug-source packages</dd> 
<dt><b><b>--resolve</b></b></dt> 
<dd>Resolve and download needed dependencies</dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf modulesync nodejs</b></b></dt> 
<dd>Download packages from <i>nodejs</i> module and crete a repository with modular metadata in working directory</dd>
</dl><p><b>dnf download nodejs</b></p> <dl> 
<dt><b><b>dnf modulesync</b></b></dt> 
<dd>The first <i>download</i> command downloads nodejs package into working directory. In environment with modules <i>nodejs</i> package can be a modular package therefore when I create a repository I have to insert also modular metadata from available repositories to ensure 100% functionality. Instead of <i>createrepo_c</i> use <i>dnf modulesync</i> to create a repository in working directory with nodejs package and modular metadata.</dd> 
<dt><b><b>dnf --destdir=/tmp/my-temp modulesync nodejs:14/minimal --resolve</b></b></dt> 
<dd>Download package required for installation of <i>minimal</i> profile from module <i>nodejs</i> and stream <i>14</i> into directory <i>/tmp/my-temp</i> and all required dependencies. Then it will create a repository in <i>/tmp/my-temp</i> directory with previously downloaded packages and modular metadata from all available repositories.</dd>
</dl><p><b>dnf module install nodejs:14/minimal --downloadonly --destdir=/tmp/my-temp</b></p> <dl> 
<dt><b><b>dnf modulesync --destdir=/tmp/my-temp</b></b></dt> 
<dd>The first <i>dnf module install</i> command downloads package from required for installation of <i>minimal</i> profile from module <i>nodejs</i> and stream <i>14</i> into directory <i>/tmp/my-temp</i>. The second command <i>dnf modulesync</i> will create a repository in <i>/tmp/my-temp</i> directory with previously downloaded packages and modular metadata from all available repositories. In comparison to <i>dnf –destdir=/tmp/my-temp modulesync nodejs:14/minimal –resolve</i> it will only download packages required for installation on current system.</dd>
</dl><h2>SEE ALSO</h2> <dl> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b>, DNF Command Reference</dd>
</dl><h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
