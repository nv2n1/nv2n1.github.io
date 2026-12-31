---

title: "ecryptfs-find(1)"
name: "ecryptfs-find"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecryptfs-find/"
description: "ecryptfs-find – use inode numbers to match encrypted/decrypted filenames"
---

<p>ecryptfs-find – use inode numbers to match encrypted/decrypted filenames</p>
 <h2>SYNOPSIS</h2>
<pre><code>ecryptfs-find cleartext-filename ecryptfs-find ECRYPTFS_FNEK_ENCRYPTED.fwBGx18a.UcYl18CF7VKLMSDuEadV</code></pre><h2>DESCRIPTION</h2>
<p>This program will attempt to match encrypted filenames to their decrypted counterpart, and attempt to match decrypted filenames to their encrypted counterpart.</p>
<p>Notes: <br/> - the eCryptfs filesystem must be mounted in order to work <br/> - it uses <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1) in order to determine the inode <br/> - it uses <b><a href="/docs/linux/man/1-find/">find</a></b>(1) in order to locate the inode</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-find/">find</a></b>(1), <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1)</p>
<p><i>http://ecryptfs.org/</i></p>
 <h2>AUTHOR</h2>
<p>This manpage was written by Dustin Kirkland &lt;kirkland@ubuntu.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On Debian and Ubuntu systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
