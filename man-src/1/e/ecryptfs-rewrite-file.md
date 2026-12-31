---

title: "ecryptfs-rewrite-file(1)"
name: "ecryptfs-rewrite-file"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecryptfs-rewrite-file/"
description: "ecryptfs-rewrite-file – force a file to be rewritten (reencrypted) in the lower filesystem"
---

<p>ecryptfs-rewrite-file – force a file to be rewritten (reencrypted) in the lower filesystem</p>
 <h2>SYNOPSIS</h2>
<pre><code>ecryptfs-rewrite-file [file1] [file2] [file3] ...</code></pre><h2>DESCRIPTION</h2>
<p>This script takes one or more files/directories/symlinks as arguments, moves each of them to a temporary file, and then moves them back to the original name. This causes the file to be rewritten (and reencrypted) in the lower filesystem.</p>
<p>This script may be combined with <b><a href="/docs/linux/man/1-find/">find</a></b>(1) and <b><a href="/docs/linux/man/1-xargs/">xargs</a></b>(1) to rewrite an entire eCryptfs mountpoint, unmount, and sync:</p>
<p> <br/> find . -xdev -print0 | xargs -r -0 /usr/bin/ecryptfs-rewrite-file <br/> ecryptfs-umount-private <br/> sync</p>
<p>It is advised that this script is executed in runlevel 1 or 3, to avoid simultanteous writes and race conditions with targeted files.</p>
<p><b>USING THIS SCRIPT WHILE GNOME, KDE, OR OTHER APPLICATIONS ARE RUNNING MAY CAUSE DATA LOSS.</b></p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-find/">find</a></b>(1), <b><a href="/docs/linux/man/1-xargs/">xargs</a></b>(1), <b><a href="/docs/linux/man/1-ecryptfs-umount-private/">ecryptfs-umount-private</a></b>(1), <b><a href="/docs/linux/man/1-sync/">sync</a></b>(1)</dt> 
 
<dt><i>http://ecryptfs.org/</i></dt> 

</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Dustin Kirkland &lt;kirkland@ubuntu.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On Debian and Ubuntu systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
