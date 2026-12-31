---

title: "ecryptfs-unwrap-passphrase(1)"
name: "ecryptfs-unwrap-passphrase"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecryptfs-unwrap-passphrase/"
description: "ecryptfs-unwrap-passphrase – unwrap an eCryptfs mount passphrase from file."
---

<p>ecryptfs-unwrap-passphrase – unwrap an eCryptfs mount passphrase from file.</p>
 <h2>SYNOPSIS</h2>
<p>ecryptfs-unwrap-passphrase [file]</p><p>printf "%s" "wrapping passphrase" | ecryptfs-unwrap-passphrase [file] -</p><h2>DESCRIPTION</h2>
<p><b>ecryptfs-unwrap-passphrase</b> is a utility to unwrap an eCryptfs mount passphrase from file, using a specified wrapping passphrase, and display the decrypted result on standard out.</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/7-ecryptfs/">ecryptfs</a></b>(7), <b><a href="/docs/linux/man/1-ecryptfs-rewrap-passphrase/">ecryptfs-rewrap-passphrase</a></b>(1), <b><a href="/docs/linux/man/1-ecryptfs-wrap-passphrase/">ecryptfs-wrap-passphrase</a></b>(1)</dt> 
 
<dt><i>/usr/share/doc/ecryptfs-utils/ecryptfs-faq.html</i></dt> 
 
<dt><i>http://ecryptfs.org/</i></dt> 

</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Dustin Kirkland &lt;kirkland@ubuntu.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On Debian and Ubuntu systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
