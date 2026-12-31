---
title: "sampasswd(8)"
name: "sampasswd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sampasswd/"
description: "sampasswd – reset passwords of users in the SAM user database"
---

<p>sampasswd – reset passwords of users in the SAM user database</p> <h2>SYNOPSIS</h2>
<pre><code>sampasswd [options] -uuser &lt;samfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>sampasswd</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>

<p><b>sampasswd</b> is a non-interactive command line utility that can reset a user's password and/or the user's account bits from the SAM user database file of a Microsoft Windows system (Windows NT, 2000, XP, Vista, 7, 8.1, etc.). This file is usually located at \WINDOWS\system32\config\SAM on the file system of a Microsoft Windows Operating System</p>
<p>On success, the program does not output any informatin and the exit code is 0.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-r</b></dt> 
<dd>Reset the user's password.</dd> 
<dt><b>-a</b></dt> 
<dd>Reset all the users. If this option is used there is no need to specify the next option.</dd> 
<dt><b>-u &lt;user&gt;</b></dt> 
<dd>User to change. The user value can be provided as a username, or a RID number in hexadecimal (if the username is preceded with '0x'). Usernames including international characters will probably not work.</dd> 
<dt><b>-l</b></dt> 
<dd>Lists the users in the SAM database.</dd> 
<dt><b>-H</b></dt> 
<dd>Output human readable output. The program by default will print a parsable table unless this option is used.</dd> 
<dt><b>-N</b></dt> 
<dd>Do not allocate more information, only allow the editing of existing values with same size.</dd> 
<dt><b>-E</b></dt> 
<dd>Do not expand the hive file (safe mode).</dd> 
<dt><b>-t</b></dt> 
<dd>Print debug information of allocated blocks.</dd> 
<dt><b>-v</b></dt> 
<dd>Print verbose information and debug messages.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>sampasswd -r -u theboss</b></dt> 
<dd>Reset the password of a user named 'theboss', if found.  </dd> 
<dt><b>sampasswd -r -u 0x3ea</b></dt> 
<dd>Reset the password of the user with RID '0x3a'.  </dd> 
<dt><b>samusrgrp -r -a</b></dt> 
<dd>Reset the password of all the users in the Administrator's group (0x220)  </dd> 
<dt><b>samusrgrp -r -f</b></dt> 
<dd>Reset the password of the administrative users with the lowest RID number. This does not include the built-in administrator (0x1f4) unless no other administrative user can be found in the database file.   </dd>
</dl> <h2>KNOWN BUGS</h2>
<p>If the username includes international (non-ASCII) characters the program will not (usually) find it. Use the RID number instead.</p>
 <h2>SEE ALSO</h2>
<p><b>chntpwd, reged, samusrgrp</b> <br/> You will find more information available on how this program works, in the text files <i>/usr/share/doc/chntpw/README.txt</i> and <i>/usr/share/doc/chntpw/MANUAL.txt</i></p>
<p>More documentation is available at the upstream's author site: <b>http://pogostick.net/~pnh/ntpasswd/</b></p>
 <h2>AUTHOR</h2>
<p>This program was written by Petter N Hagen.</p>
<p>This manual page was written by Javier Fernandez-Sanguino &lt;jfs@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
