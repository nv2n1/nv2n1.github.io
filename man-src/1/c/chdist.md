---
title: "chdist(1)"
name: "chdist"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chdist/"
description: "chdist – script to easily play with several distributions"
---

<p>chdist – script to easily play with several distributions</p> <h2>SYNOPSIS</h2>
<p>chdist [options] [command] [command parameters]</p><p>chdist [options] DIST command [command parameters]</p><p>The second syntax is accepted when the DIST does not match one of the known commands from the list below (see "COMMANDS"). Then the command may be any program available on the system and anything based on apt will be using the DIST apt data.</p><h2>DESCRIPTION</h2>
<p><b>chdist</b> is a rewrite of what used to be known as 'MultiDistroTools' (or mdt). Its use is to create 'APT trees' for several distributions, making it easy to query the status of packages in other distribution without using chroots, for instance.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--arch</b> <i>ARCH</i></dt> 
<dd>Choose architecture (default: `<b>dpkg --print-architecture</b>`).</dd> 
<dt><b>-d</b>, <b>--data-dir</b> <i>DIR</i></dt> 
<dd>Choose data directory (default: <i>~/.chdist/</i>).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Provide a usage message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>create</b> <i>DIST</i> [<i>URL</i> <i>RELEASE</i> <i>SECTIONS</i>]</dt> 
<dd>Prepare a new tree named <i>DIST</i></dd> 
<dt><b>list</b></dt> 
<dd>List available <i>DIST</i>s</dd> 
<dt><b>apt</b> <i>DIST</i> &lt;<b>update</b>|<b>source</b>|<b>show</b>|<b>showsrc</b>|...&gt;</dt> 
<dd>Run <b>apt</b> inside <i>DIST</i></dd> 
<dt><b>apt-get</b> <i>DIST</i> &lt;<b>update</b>|<b>source</b>|...&gt;</dt> 
<dd>Run <b>apt-get</b> inside <i>DIST</i></dd> 
<dt><b>apt-cache</b> <i>DIST</i> &lt;<b>show</b>|<b>showsrc</b>|...&gt;</dt> 
<dd>Run <b>apt-cache</b> inside <i>DIST</i></dd> 
<dt><b>apt-file</b> <i>DIST</i> &lt;<b>update</b>|<b>search</b>|...&gt;</dt> 
<dd>Run <b>apt-file</b> inside <i>DIST</i></dd> 
<dt><b>apt-rdepends</b> <i>DIST</i> [...]</dt> 
<dd>Run <b>apt-rdepends</b> inside <i>DIST</i></dd> 
<dt><b>build-rdeps</b> <i>DIST</i> [...]</dt> 
<dd>Run <b>build-rdeps</b> inside <i>DIST</i>. When the <i>DIST</i> origin and suite/codename differ from the system origin and suite/codename then they need to be set using <b>build-rdeps</b> options.</dd> 
<dt><b>aptitude</b> <i>DIST</i> [...]</dt> 
<dd>Run <b>aptitude</b> inside <i>DIST</i></dd> 
<dt><b>src2bin</b> <i>DIST SRCPKG</i></dt> 
<dd>List binary packages for <i>SRCPKG</i> in <i>DIST</i></dd> 
<dt><b>bin2src</b> <i>DIST BINPKG</i></dt> 
<dd>List source package for <i>BINPKG</i> in <i>DIST</i></dd> 
<dt><b>compare-packages</b> <i>DIST1 DIST2</i> [<i>DIST3</i>, ...]</dt> 
 
<dt><b>compare-bin-packages</b> <i>DIST1 DIST2</i> [<i>DIST3</i>, ...]</dt> 
<dd>List versions of packages in several <i>DIST</i>ributions</dd> 
<dt><b>compare-versions</b> <i>DIST1 DIST2</i></dt> 
 
<dt><b>compare-bin-versions</b> <i>DIST1 DIST2</i></dt> 
<dd>Same as <b>compare-packages</b>/<b>compare-bin-packages</b>, but also runs <b>dpkg --compare-versions</b> and display where the package is newer.</dd> 
<dt><b>compare-src-bin-packages</b> <i>DIST</i></dt> 
<dd>Compare sources and binaries for <i>DIST</i></dd> 
<dt><b>compare-src-bin-versions</b> <i>DIST</i></dt> 
<dd>Same as <b>compare-src-bin-packages</b>, but also run <b>dpkg --compare-versions</b> and display where the package is newer</dd> 
<dt><b>grep-dctrl-packages</b> <i>DIST</i> [...]</dt> 
<dd>Run <b>grep-dctrl</b> on <i>*_Packages</i> inside <i>DIST</i></dd> 
<dt><b>grep-dctrl-sources</b> <i>DIST</i> [...]</dt> 
<dd>Run <b>grep-dctrl</b> on <i>*_Sources</i> inside <i>DIST</i></dd>
</dl> <h2>COPYRIGHT</h2>
<p>This program is copyright 2007 by Lucas Nussbaum and Luk Claes. This program comes with ABSOLUTELY NO WARRANTY.</p>
<p>It is licensed under the terms of the GPL, either version 2 of the License, or (at your option) any later version.</p>
