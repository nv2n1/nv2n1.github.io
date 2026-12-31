---
title: "pam_ecryptfs(8)"
name: "pam_ecryptfs"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_ecryptfs/"
description: "pam_ecryptfs – PAM module for eCryptfs"
---

<p>pam_ecryptfs – PAM module for eCryptfs</p> <h2>SYNOPSIS</h2>
<pre><code>pam_ecryptfs.so [unwrap]</code></pre><h2>DESCRIPTION</h2>
<p>pam_ecryptfs is a PAM module that can use the login password to unwrap an ecryptfs mount passphrase stored in ~/.ecryptfs/wrapped-passphrase, and automatically mount a private cryptographic directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>unwrap</b></dt> 
<dd>Use the login passphrase to unwrap an eCryptfs mount passphrase.</dd>
</dl> <h2>MODULE SERVICES PROVIDED</h2>
<p>The services <b>auth</b>, and <b>session</b> are supported.</p> <h2>EXAMPLES</h2>
<p>To unwrap a mount passphrase and automatically mount a private directory on login, add the following lines to</p>
<p><i>/etc/pam.d/common-auth</i>:</p>
 <pre>        auth    required        pam_ecryptfs.so unwrap</pre> <p><i>/etc/pam.d/common-session</i>:</p>
 <pre>        session optional        pam_ecryptfs.so unwrap</pre> 
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-ecryptfs/">ecryptfs</a></b>(7), <b><a href="/docs/linux/man/5-pam-conf/">pam.conf</a></b>(5), <b>pam.d</b>(8), <b><a href="/docs/linux/man/8-pam/">pam</a></b>(8)</p>

<dl> 
<dt><i>/usr/share/doc/ecryptfs-utils/ecryptfs-faq.html</i></dt> 
 
<dt><i>http://ecryptfs.org/</i></dt> 

</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Dustin Kirkland &lt;kirkland@ubuntu.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On Debian and Ubuntu systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
