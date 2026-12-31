---
title: "ecryptfs-migrate-home(8)"
name: "ecryptfs-migrate-home"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ecryptfs-migrate-home/"
description: "ecryptfs-migrate-home – migrate a user's home directory to an encrypted home setup"
---

<p>ecryptfs-migrate-home – migrate a user's home directory to an encrypted home setup</p>
 <h2>SYNOPSIS</h2>
<pre><code>ecryptfs-migrate-home [-u|--user USER]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --user USER</b></dt> 
<dd>Migrate USER's home directory to an encrypted home directory  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>WARNING</b>: Make a complete backup copy of the non-encrypted data to another system or external media. This script is dangerous and in case of an error, could result in data lost, or USER locked out of the system!</p>
<p>This program must be executed by root.</p>
<p>This program will attempt to migrate a user's home directory to an encrypted home directory.</p>
<p>This program requires free disk space 2.5x the current size of the home directory to be migrated. Once successful, you can recover most of this space by deleting the cleartext directory.</p>
<p>The USER must be logged out of all sessions in order to perform the migration, and have no open files according to <b>lsof</b>(1).</p>
<p>Once the migration has completed, the USER must login immediately, BEFORE THE NEXT REBOOT<b> in order to complete the migration.</b></p>
<p>After logging in, if USER can read and write files in their home directory successfully, then the migration has completed successfully and can remove the cleartext backup in <i>/home/</i>.</p>
<p>After a successful migration, the USER really must run <b><a href="/docs/linux/man/1-ecryptfs-unwrap-passphrase/">ecryptfs-unwrap-passphrase</a></b>(1) or <b>zescrow</b>(1) and record their randomly generated mount passphrase.</p>
<p>If swap is not already encrypted, it is highly recommended that your administrator setup encrypted swap using <b><a href="/docs/linux/man/1-ecryptfs-setup-swap/">ecryptfs-setup-swap</a></b>(1).</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ecryptfs-unwrap-passphrase/">ecryptfs-unwrap-passphrase</a></b>(1), <b><a href="/docs/linux/man/1-ecryptfs-setup-private/">ecryptfs-setup-private</a></b>(1), <b><a href="/docs/linux/man/1-ecryptfs-setup-swap/">ecryptfs-setup-swap</a></b>(1), <b>lsof</b>(1), <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1), <b>zescrow</b>(1)</p>
<p><i>http://ecryptfs.org/</i></p>
 <h2>AUTHOR</h2>
<p>This manpage was written by Dustin Kirkland &lt;kirkland@ubuntu.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On Debian and Ubuntu systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
