---

title: "ecryptfs-mount-private(1)"
name: "ecryptfs-mount-private"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecryptfs-mount-private/"
description: "ecryptfs-mount-private – interactive eCryptfs private mount wrapper script."
---

<p>ecryptfs-mount-private – interactive eCryptfs private mount wrapper script.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ecryptfs-mount-private</code></pre><h2>DESCRIPTION</h2>
<p><b>ecryptfs-mount-private</b> is a wrapper script for the <b>mount.ecryptfs_private</b> utility that will interactively prompt for the user's login password, if necessary.</p>
 <h2>FILES</h2>
<p><i>~/.Private</i> - underlying directory containing encrypted data</p>
<p><i>~/Private</i> - mountpoint containing decrypted data (when mounted)</p>
<p><i>~/.ecryptfs/Private.sig</i> - file containing signature of mountpoint passphrase</p>
<p><i>~/.ecryptfs/wrapped-passphrase</i> - file containing the wrapped passphrase</p>
<p><i>~/.ecryptfs/wrapping-independent</i> - this file exists if the wrapping passphrase is independent from login passphrase</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-mount-ecryptfs_private/">mount.ecryptfs_private</a></b>(1), <b><a href="/docs/linux/man/1-ecryptfs-umount-private/">ecryptfs-umount-private</a></b>(1)</dt> 
 
<dt><i>/usr/share/doc/ecryptfs-utils/ecryptfs-faq.html</i></dt> 
 
<dt><i>http://ecryptfs.org/</i></dt> 

</dl> <h2>AUTHOR</h2>
<p>This manpage and the <b>ecryptfs-mount-private</b> utility was written by Dustin Kirkland &lt;kirkland@ubuntu.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On Debian and Ubuntu systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
