---
title: "dglob(1)"
name: "dglob"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dglob/"
description: "dglob – Expand package names or files matching a pattern"
---

<p>dglob – Expand package names or files matching a pattern</p> <h2>SYNOPSIS</h2>
<p>dglob [-a] pattern</p><p>dglob [-0] -f pattern</p><h2>DESCRIPTION</h2>
<p><b>dglob</b> lists packages names matching a substring pattern. It can also list all the files they contain. By default <b>dglob</b> only searches installed packages; the <b>-a</b> and <b>-n</b> switch widens the search (see &quot;OPTIONS&quot;). The list is written to stdout, one name per line.</p>
<p><b><a href="/docs/linux/man/1-grep-dctrl/">grep-dctrl</a></b>(1) and <b><a href="/docs/linux/man/1-grep-aptavail/">grep-aptavail</a></b>(1) are used to search the list of packages, so you should refer to its documentation for information on how patterns are matched. By default, all packages whose name contains the given string will be matched, but several options are available to modify this behavior (see &quot;OPTIONS&quot;).</p>
<p>If you use dglob with the <b>-f</b> option, all files in the matched packages are listed instead of their names. If you do not use de <b>-a</b> switch, only existing, plain (i.e. no symlinks, directories or other special ones) files are listed. If the <b>-a</b> switch is use then all files will be listed both for installed and non-installed packages. The filenames are written to stdout, one file per line. You can use the <b>-0</b> option to get the filenames separated by '\0' instead of a newline.</p> <h2>OPTIONS</h2>
<p><b>dglob</b> supports the following options:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Search through all available packages, not just installed ones. If set, <b><a href="/docs/linux/man/1-grep-aptavail/">grep-aptavail</a></b>(1) is used.</dd> 
<dt><b>-A</b></dt> 
<dd>Do not emit architecture qualifiers on result.</dd> 
<dt><b>-n</b></dt> 
<dd>Search through all the available packages but not including installed ones. If set, <b><a href="/docs/linux/man/1-grep-aptavail/">grep-aptavail</a></b>(1) is used.</dd> 
<dt><b>-f</b></dt> 
<dd>List all files in the matched packages. By default, this lists only installed (i.e. locally existing) files from installed packages. If used together with <b>-a</b> then it will list all files both of installed and non-installed packages by mean of <b><a href="/docs/linux/man/1-apt-file/">apt-file</a></b>(1). If apt-file is not installed, using <b>-f</b> together with <b>-a</b> is rather pointless.</dd> 
<dt><b>-0</b></dt> 
<dd>When listing files (with <b>-f</b>) use '\0' as a separator instead of a newline. When specified without <b>-f</b>, this options does nothing.</dd> 
<dt><b>-r</b>, <b>-e</b>, <b>-i</b>, <b>-X</b>, <b>-v</b></dt> 
<dd>These options are passed directly to <b><a href="/docs/linux/man/1-grep-dctrl/">grep-dctrl</a></b>(1) or to <b><a href="/docs/linux/man/1-grep-aptavail/">grep-aptavail</a></b>(1) to modify how the pattern is matched. See <b><a href="/docs/linux/man/1-grep-dctrl/">grep-dctrl</a></b>(1).</dd>
</dl> <h2>EXAMPLES</h2>
<pre> $ dglob libc6
 libc6-dbg:amd64
 libc6:amd64
 libc6:i386
 libc6-i386:amd64
 libc6-dev:amd64
 $ dglob libc6:amd64
 libc6-dbg:amd64
 libc6:amd64
 libc6-i386:amd64
 libc6-dev:amd64
 $ dglob zsh:all
 zsh-syntax-highlighting:all
 zsh-theme-powerlevel9k:all
 zsh-doc:all
 zsh-common:all
 zsh-antigen:all
 fizsh:all
 $ dglob -n libc6:i386
 libc6-amd64-dbgsym:i386
 libc6-amd64:i386
 libc6-dbg:i386
 libc6-dev-amd64:i386
 libc6-dev-x32:i386
 libc6-dev:i386
 libc6-pic:i386
 libc6-x32-dbgsym:i386
 libc6-x32:i386
 libc6-xen:i386
 $ dglob -a :amd64 | wc -l
 45846
 $ dglob -a :i386 | wc -l
 45185
 $ dglob -a :all | wc -l
 28995
</pre> <h2>FILES</h2>
<dl> 
<dt><i>/var/lib/dpkg/status</i></dt> 
<dd><b>dpkg</b>(8) status file, which serves as source for the list of available and installed packages.</dd>
</dl> <h2>AUTHORS</h2>
<p>Matt Zimmerman &lt;mdz@debian.org&gt; Axel Beckert &lt;abe@debian.org&gt;</p>
<p>This manpage was written by Frank Lichtenheld &lt;frank@lichtenheld.de&gt;, and further enhanced by Javier Fernandez-Sanguino &lt;jfs@debian.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2001 Matt Zimmerman &lt;mdz@debian.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>On Debian systems, a copy of the GNU General Public License version 2 can be found in <i>/usr/share/common-licenses/GPL-2</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-grep-dctrl/">grep-dctrl</a></b>(1), <b><a href="/docs/linux/man/1-grep-available/">grep-available</a></b>(1), <b><a href="/docs/linux/man/1-apt-file/">apt-file</a></b>(1), <b>dpkg</b>(8)</p>
