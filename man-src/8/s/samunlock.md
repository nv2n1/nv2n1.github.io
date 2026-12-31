---
title: "samunlock(8)"
name: "samunlock"
section: "8"
letter: "s"
url: "/docs/linux/man/8-samunlock/"
description: "samunlock – unlock users in the SAM user database"
---

<p>samunlock – unlock users in the SAM user database</p> <h2>SYNOPSIS</h2>
<pre><code>samunlock [options] -uuser &lt;samfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>samunlock</b> command.</p>

<p><b>samunlock</b> is a non-interactive command line utility that can unlock a user and/or the user's account bits from the SAM user database file of a Microsoft Windows system (Windows NT, 2000, XP, Vista, 7, 8.1, etc.). This file is usually located at \WINDOWS\system32\config\SAM on the file system of a Microsoft Windows Operating System</p>
<p>On success, the program does not output any informatin and the exit code is 0.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-U</b></dt> 
<dd>Unlock the user.</dd> 
<dt><b>-a</b></dt> 
<dd>Unlock all the users. If this option is used there is no need to specify the next option.</dd> 
<dt><b>-u &lt;user&gt;</b></dt> 
<dd>User to unlock. The user value can be provided as a username, or a RID number in hexadecimal (if the username is preceded with '0x'). Usernames including international characters will probably not work.</dd> 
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
<dt><b>samunlock -U -u theboss</b></dt> 
<dd>Unlock an user named 'theboss', if found.  </dd> 
<dt><b>samunlock -U -u 0x3ea</b></dt> 
<dd>Unlock an user with RID '0x3a'.  </dd>
</dl> <h2>KNOWN BUGS</h2>
<p>If the username includes international (non-ASCII) characters the program will not (usually) find it. Use the RID number instead.</p>
 <h2>SEE ALSO</h2>
<p><b>chntpwd, reged, samusrgrp</b> <br/> You will find more information available on how this program works, in the text files <i>/usr/share/doc/chntpw/README.txt</i> and <i>/usr/share/doc/chntpw/MANUAL.txt</i></p>
<p>More documentation is available at the non upstream's author site: <b>https://github.com/rescatux/chntpw</b></p>
 <h2>AUTHOR</h2>
<p>This program was written by Adrian Gibanel Lopez.</p>
<p>This manual page was written by Adrian Gibanel Lopez &lt;adrian15sgd@gmail.com&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
