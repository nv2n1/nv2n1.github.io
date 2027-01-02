---
title: "find-dbgsym-packages(1)"
name: "find-dbgsym-packages"
section: "1"
letter: "f"
url: "/docs/linux/man/1-find-dbgsym-packages/"
description: "find-dbgsym-packages – gets list of dbgsym packages from executable, library, core dump or process"
---

<p>find-dbgsym-packages – gets list of dbgsym packages from executable, library, core dump or process</p> <h2>SYNOPSIS</h2>
<pre><code>find-dbgsym-packages [--install] [--ssh] [--deb] [--all] executable, core file or PID [executable, library, core file or PID …]</code></pre><h2>DESCRIPTION</h2>
<p><b>find-dbgsym-packages</b> lists all <i>*-dbgsym</i> packages required to properly debug processes given by a list of executables, libraries, core dumps or PID numbers.</p> <h2>PREREQUISITES</h2>
<p>You must already have the correct debug lines in your <i>/etc/apt/sources.list</i> file, e.g.</p>

<pre>    deb http://debug.mirrors.debian.org/debian-debug/ unstable-debug main
</pre>
<p>Don't forget to run &quot;apt update&quot; as root after adding such a line.</p>
<p>Additionally, <b>find-dbgsym-packages</b> requires the <i>elfutils</i> and <i>dctrl-tools</i> packages to be installed.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;--install&quot;</dt> 
<dd>Don't display the list of required dbgsym packages but directly use <b>apt</b>(1) to install them. (Shows the apt command being executed, though.) If not being run as root and <b><a href="/docs/linux/man/1-sudo/">sudo</a></b>(1) is installed, call &quot;sudo apt install ...&quot;, else use &quot;su - -c 'apt install ...'&quot;.</dd> 
<dt>&quot;--ssh&quot;</dt> 
<dd>Use &quot;ssh root@localhost -t&quot; instead of &quot;sudo&quot; or &quot;su - -c&quot;. to gain administrative privileges. <p>This requires the package &quot;openssh-client&quot; and an SSH daemon (e.g. &quot;openssh-server&quot;) to be installed (and running).</p> </dd> 
<dt>&quot;--deb&quot;</dt> 
<dd>Generate a metapackage which depends on all the still needed debug symbol packages. <p>This requires the package &quot;equivs&quot; to be installed.</p> <p>If &quot;--install&quot; is also given, automatically install the package and all its (missing) dependencies.</p> </dd> 
<dt>&quot;--all&quot;</dt> 
<dd>Show or include <i>all</i> relevant debug symbol packages, not just those still missing.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>    $ find-dbgsym-packages 15865
    libcap2-dbgsym libtinfo5-dbg zsh-dbgsym
    $ find-dbgsym-packages /var/crash/1000/15865-1000-1000-11-1511059476-c6--bin-zsh.core
    libcap2-dbgsym libtinfo5-dbg zsh-dbgsym
    $ find-dbgsym-packages /bin/ls
    coreutils-dbgsym libpcre3-dbg libselinux1-dbgsym
    $ find-dbgsym-packages /lib/x86_64-linux-gnu/libselinux.so.1
    libpcre3-dbg libselinux1-dbgsym
</pre> <h2>AUTHOR</h2>
<p>Stefan Fritch &lt;sf@debian.org&gt;</p>
<p>This manpage was written by Axel Beckert &lt;abe@debian.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2017 Stefan Fritch &lt;sf@debian.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>On Debian systems, a copy of the GNU General Public License version 2 can be found in <i>/usr/share/common-licenses/GPL-2</i>.</p> <h2>SEE ALSO</h2>
<p>&lt;https://wiki.debian.org/AutomaticDebugPackages&gt;, <b><a href="/docs/linux/man/8-debuginfod/">debuginfod</a></b>(8), <b><a href="/docs/linux/man/1-debuginfod-find/">debuginfod-find</a></b>(1)</p>
