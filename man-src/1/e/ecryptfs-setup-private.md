---

title: "ecryptfs-setup-private(1)"
name: "ecryptfs-setup-private"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecryptfs-setup-private/"
description: "ecryptfs-setup-private – setup an eCryptfs private directory."
---

<p>ecryptfs-setup-private – setup an eCryptfs private directory.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ecryptfs-setup-private [-f|--force] [-w|--wrapping] [-b|--bootstrap] [-n|--no-fnek] [--nopwcheck] [-u|--username USER] [-l|--loginpass LOGINPASS] [-m|--mountpass MOUNTPASS]</code></pre><h2>OPTIONS</h2>
<p>Options available for the <b>ecryptfs-setup-private</b> command:</p>
<dl> 
<dt><b>-f, --force</b></dt> 
<dd>Force overwriting of an existing setup</dd> 
<dt><b>-w, --wrapping</b></dt> 
<dd>Use an independent wrapping passphrase, different from the login passphrase</dd> 
<dt><b>-u, --username USER</b></dt> 
<dd>User to setup, default is current user if omitted</dd> 
<dt><b>-l, --loginpass LOGINPASS</b></dt> 
<dd>System passphrase for USER, used to wrap MOUNTPASS, will interactively prompt if omitted</dd> 
<dt><b>-m, --mountpass MOUNTPASS</b></dt> 
<dd>Passphrase for mounting the ecryptfs directory, default is 16 bytes from /dev/random if omitted</dd> 
<dt><b>-b, --bootstrap</b></dt> 
<dd>Bootstrap a new user's entire home directory</dd> 
<dt><b>--undo</b></dt> 
<dd>Display instructions on how to undo an encrypted private setup</dd> 
<dt><b>-n, --no-fnek</b></dt> 
<dd>Do not encrypt filenames; otherwise, filenames will be encrypted on systems which support filename encryption</dd> 
<dt><b>--nopwcheck</b></dt> 
<dd>Do not check the validity of the specified login password (useful for LDAP user accounts)</dd> 
<dt><b>--noautomount</b></dt> 
<dd>Setup this user such that the encrypted private directory is not automatically mounted on login</dd> 
<dt><b>--noautoumount</b></dt> 
<dd>Setup this user such that the encrypted private directory is not automatically unmounted at logout   </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>ecryptfs-setup-private</b> is a program that sets up a private cryptographic mountpoint for a non-root user.</p>
<p>Be sure to properly escape your parameters according to your shell's special character nuances, and also surround the parameters by double quotes, if necessary. Any of the parameters may be:</p>
<p> <br/> 1) exported as environment variables <br/> 2) specified on the command line <br/> 3) left empty and interactively prompted</p>
<p><b>The user SHOULD ABSOLUTELY RECORD THE MOUNT PASSPHRASE AND STORE IN A SAFE LOCATION. If the mount passphase file is lost, or the mount passphrase is forgotten, THERE IS NO WAY TO RECOVER THE ENCRYPTED DATA.</b></p>
<p>Using the values of USER, MOUNTPASS, and LOGINPASS, <b>ecryptfs-setup-private</b> will: <br/> - Create ~/.Private (permission 700) <br/> - Create ~/Private (permission 500) <br/> - Backup any existing wrapped passphrases <br/> - Use LOGINPASS to wrap and encrypt MOUNTPASS <br/> - Write to ~/.ecryptfs/wrapped-passphrase <br/> - Add the passphrase to the current keyring <br/> - Write the passphrase signature to ~/.ecryptfs/Private.sig <br/> - Test the cryptographic mount with a few reads and writes</p>
<p>The system administrator can add the pam_ecryptfs.so module to the PAM stack which will automatically use the login passphrase to unwrap the mount passphrase, add the passphrase to the user's kernel keyring, and automatically perform the mount. See <b><a href="/docs/linux/man/8-pam_ecryptfs/">pam_ecryptfs</a></b>(8).</p>
 <h2>FILES</h2>
<p><i>~/.ecryptfs/auto-mount</i></p>
<p><i>~/.Private</i> - underlying directory containing encrypted data</p>
<p><i>~/Private</i> - mountpoint containing decrypted data (when mounted)</p>
<p><i>~/.ecryptfs/Private.sig</i> - file containing signature of mountpoint passphrase</p>
<p><i>~/.ecryptfs/Private.mnt</i> - file containing path of the private directory mountpoint</p>
<p><i>~/.ecryptfs/wrapped-passphrase</i> - file containing the mount passphrase, wrapped with the login passphrase</p>
<p><i>~/.ecryptfs/wrapping-independent</i> - this file exists if the wrapping passphrase is independent from login passphrase</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-ecryptfs-rewrap-passphrase/">ecryptfs-rewrap-passphrase</a></b>(1), <b><a href="/docs/linux/man/1-mount-ecryptfs_private/">mount.ecryptfs_private</a></b>(1), <b><a href="/docs/linux/man/8-pam_ecryptfs/">pam_ecryptfs</a></b>(8), <b><a href="/docs/linux/man/1-umount-ecryptfs_private/">umount.ecryptfs_private</a></b>(1)</dt> 
 
<dt><i>/usr/share/doc/ecryptfs-utils/ecryptfs-faq.html</i></dt> 
 
<dt><i>http://ecryptfs.org/</i></dt> 

</dl> <h2>AUTHOR</h2>
<p>This manpage and the <b>ecryptfs-setup-private</b> utility was written by Dustin Kirkland &lt;kirkland@ubuntu.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On Debian and Ubuntu systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
