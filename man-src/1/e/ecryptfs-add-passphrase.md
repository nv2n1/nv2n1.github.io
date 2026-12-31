---

title: "ecryptfs-add-passphrase(1)"
name: "ecryptfs-add-passphrase"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecryptfs-add-passphrase/"
description: "ecryptfs-add-passphrase – add an eCryptfs mount passphrase to the kernel keyring."
---

<p>ecryptfs-add-passphrase – add an eCryptfs mount passphrase to the kernel keyring.</p>
 <h2>SYNOPSIS</h2>
<p>ecryptfs-add-passphrase [--fnek]</p><p>printf "%s" "passphrase" | ecryptfs-add-passphrase [--fnek] -</p><h2>DESCRIPTION</h2>
<p><b>ecryptfs-add-passphrase</b> is a utility to manually add a passphrase to the kernel keyring.</p>
<p>If the --fnek option is specified, the filename encryption key associated with the input passphrase will also be added to the keyring.</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/7-ecryptfs/">ecryptfs</a></b>(7), <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1)</dt> 
 
<dt><i>/usr/share/doc/ecryptfs-utils/ecryptfs-faq.html</i></dt> 
 
<dt><i>http://ecryptfs.org/</i></dt> 

</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Dustin Kirkland &lt;kirkland@ubuntu.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On Debian and Ubuntu systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
