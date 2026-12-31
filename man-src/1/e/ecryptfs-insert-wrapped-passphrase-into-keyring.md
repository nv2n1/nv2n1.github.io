---

title: "ecryptfs-insert-wrapped-passphrase-into-keyring(1)"
name: "ecryptfs-insert-wrapped-passphrase-into-keyring"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecryptfs-insert-wrapped-passphrase-into-keyring/"
description: "ecryptfs-insert-wrapped-passphrase-into-keyring – unwrap a wrapped passphrase from file and insert into the kernel keyring."
---

<p>ecryptfs-insert-wrapped-passphrase-into-keyring – unwrap a wrapped passphrase from file and insert into the kernel keyring.</p>
 <h2>SYNOPSIS</h2>
<p>ecryptfs-insert-wrapped-passphrase-into-keyring [file]</p><p>printf "%s" "wrapping passphrase" | ecryptfs-insert-wrapped-passphrase-into-keyring [file] -</p><h2>DESCRIPTION</h2>
<p><b>ecryptfs-insert-wrapped-passphrase-into-keyring</b> is a utility to manually unwrap a passphrase from a file, and insert the unwrapped passphrase into the kernel keyring.</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/7-ecryptfs/">ecryptfs</a></b>(7), <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1)</dt> 
 
<dt><i>/usr/share/doc/ecryptfs-utils/ecryptfs-faq.html</i></dt> 
 
<dt><i>http://ecryptfs.org/</i></dt> 

</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Dustin Kirkland &lt;kirkland@ubuntu.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On Debian and Ubuntu systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
