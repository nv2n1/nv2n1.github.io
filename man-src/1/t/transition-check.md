---
title: "transition-check(1)"
name: "transition-check"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transition-check/"
description: "transition-check – check a package list for involvement in transitions"
---

<p>transition-check – check a package list for involvement in transitions</p> <h2>SYNOPSIS</h2>
<p>transition-check --help|--version</p><p>transition-check [-f|--filename=FILENAME] [source package list]</p><h2>DESCRIPTION</h2>
<p><b>transition-check</b> checks whether any of the listed source packages are involved in a transition for which uploads to unstable are currently blocked.</p>
<p>If neither a filename nor a list of packages is supplied, <b>transition-check</b> will use the source package name from <i>debian/control</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--filename=</b><i>filename</i></dt> 
<dd>Read a source package name from <i>filename</i>, which should be a Debian package control file or <i>.changes</i> file, and add that package to the list of packages to check.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status indicates whether any of the packages examined were found to be involved in a transition.</p>
<dl> 
<dt>0</dt> 
<dd>Either <b>--help</b> or <b>--version</b> was used, or none of the packages examined was involved in a transition.</dd> 
<dt>1</dt> 
<dd>At least one package examined is involved in a current transition.</dd>
</dl> <h2>LICENSE</h2>
<p>This code is copyright by Adam D. Barratt &lt;<i>adam@adam-barratt.org.uk</i>&gt;, all rights reserved.</p>
<p>This program comes with ABSOLUTELY NO WARRANTY. You are free to redistribute this code under the terms of the GNU General Public License, version 2 or later.</p> <h2>AUTHOR</h2>
<p>Adam D. Barratt &lt;<i>adam@adam-barratt.org.uk</i>&gt;</p>
