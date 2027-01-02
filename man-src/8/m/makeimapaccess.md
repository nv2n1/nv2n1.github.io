---
title: "makeimapaccess(8)"
name: "makeimapaccess"
section: "8"
letter: "m"
url: "/docs/linux/man/8-makeimapaccess/"
description: "makeimapaccess – Build IMAP server access file"
---

<p>makeimapaccess – Build IMAP server access file</p> <h2>SYNOPSIS</h2>
<pre><code>makeimapaccess</code></pre><h2>DESCRIPTION</h2>
<p><b>makeimapaccess</b> rebuilds the contents of the /etc/courier/imapaccess.dat database from the contents of the files in the /etc/courier/imapaccess directory. When the <b>imapd</b> script starts <b>couriertcpd</b>, the script specifies the /etc/courier/imapaccess.dat file to control access to the Courier mail server's IMAP daemon. The <b>makeimapaccess</b> script must be run before any changes in the /etc/courier/imapaccess directory take effect.</p>
<p>The <b></b><b>couriertcpd</b>(8)[1] manual page describes the general format of access files.</p> <h3>The imapaccess configuration file</h3>
<p>The <b></b><b>couriertcpd</b>(8)[1] manual page describes the generic format of the access file. The access file specifies what should be done with connections from defined IP address ranges. The basic choices are to accept or reject the connection. Also, the generic format of the access file allows arbitrary environment variables to be set based on the connection's remote IP address, however the IMAP server does not use any special environment variables on its own.</p> <h2>SUBDIRECTORY CHECKS</h2>
<p>/etc/courier/imapaccess can be a subdirectory instead of a text file. This has the effect of concatenating all files in that directory (subject to the following checks) and then using the result as the /etc/courier/imapaccess file. The following checks are made:</p>

<p>•Files whose names contain a tilde, “~” are skipped over.</p>

<p>•Files whose names end with the following suffixes result in an error message: “.rpmsave”, “.rpmnew”, and “.dpkg-<i>suffix</i>”. These files are backup files created by package manager when updating to a newer version of the package and contain the old or the new version of a configuration file whose settings may be new or obsolete.</p><p>The contents of the file whose name does not have the suffix should be checked against the backup. The backup file should be deleted after making any needed manual changes to the configuration file.</p> 
<p>•Files whose names end with the “.dist” suffix is also treated as a configuration file backup or template, but with the following exception: the “.dist” file gets ignored and automatically skipped over, without any error message, if the suffix-less file exists and its modification time is more recent than the “.dist” file's modification time.</p><p>Otherwise an error message gets reported. Resolving the error message is done by either copying the “.dist” file or editing and saving the file without the suffix (resulting in a newer timestamp).</p> <h2>SEE ALSO</h2>
<p><b></b><b>couriertcpd</b>(8)[1].</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>couriertcpd</b>(8)</dd>
</dl>
<p>https://www.courier-mta.org/couriertcpd.html</p>
