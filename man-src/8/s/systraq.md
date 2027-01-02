---
title: "systraq(8)"
name: "systraq"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systraq/"
description: "systraq – monitors your system and warns you when files change"
---

<p>systraq – monitors your system and warns you when files change</p> <h2>SYNOPSIS</h2>
<pre><code>systraq</code></pre><h2>DESCRIPTION</h2>
<p><b>systraq</b> is part of the systraq package, a set of scripts that monitors your system for file changes. It is meant to be run by a cronjob, not directly.</p>
<p><b>systraq</b> runs various system commands, to inspect the state of the system: what is it doing now?, what has it been doing recently?, are we running to hardware limitations?. Furthermore, it runs commands to inspect some files in users' homedirectories, as well as some system files, for frequently seen flaws. All these commands are maintained in little scripts in /etc/systraq/systraq.d. The first two characters of the script's name are used for the execution-order. The names of executable files in systraq.d/ (or symlinks to such files) must consist entirely of upper and lower case letters, digits, underscores, and hyphens. Files which not adhere will be silently ignored. The systraq script supplies some environment variables to the scripts in systraq.d/, these might be helpful when adding your own scripts. Refer to the (very small) <b>systraq</b> code itself for the details.</p>
<p>We'll elaborate on some of the shipped systraq.d/ scripts.</p>
<p><b></b><i>AA</i><b>-shellrc</b> checks for unsafe umask setting in shell startup scripts, or unsafe PATH in these scripts.</p>
<p><b></b><i>AA</i><b>-debsums</b> runs <b>debsums</b>, to check md5sums as stated in packaging files with the sums of the actual files running the system. (NB: debsums has support for md5 checksums only, most Debian packages ship md5 checksums only. Therefore, we can't use sha256sum. See also the discussion on <b>proposed release goal: DEBIAN/md5sums for all packages</b>[1] at the Debian release mailinglist in August 2007 as well as <b>Debian Bug #268658</b>[2] for some considerations on this.)</p>
<p><b></b><i>AA</i><b>-localdigest</b> runs <b>sha256sum</b> (or the command set in the ST_SUM environment variable) to check message digests as locally maintained in a file named in the ST_LDIGESTS environment variable. Typically, this is set to /var/lib/systraq/systraq.sums. If this environment variable is unset, this check is silenty skipped.</p>
<p>Of course, you can add your own scripts. If you name them <b></b><i>AA</i><b>-local</b>, they'll never get overwritten by any version of this software. If you don't like one of these scripts, you can disable it by removing the symlink, and creating a new symlink with the same name pointing to <b>/bin/true</b>.</p> <h2>SEE ALSO</h2>
<p>The systraq Manual, installed in /usr/share/doc/systraq.</p> <h2>VERSION</h2>
<p>20260328</p> <h2>AUTHORS</h2>
<p><b>Joost van Baal-Ilić</b> &lt;joostvb-systraq-20151105@mdcc.cx&gt;</p>
<p>Author.</p>
<p><b>Laurent Fousse</b> &lt;laurent@komite.net&gt;</p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joost van Baal-Ilić <br/>
</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>This document is based upon a manual page written by Laurent Fousse for the Debian project.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd> <p>proposed release goal: DEBIAN/md5sums for all packages</p> </dd>
</dl>
<p>http://lists.debian.org/debian-release/2007/08/threads.html#00086</p>
<dl> 
<dt> 2.</dt> 
<dd>Debian Bug #268658</dd>
</dl>
<p>http://bugs.debian.org/268658</p>
