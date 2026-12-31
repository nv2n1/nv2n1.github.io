---
title: "samusrgrp(8)"
name: "samusrgrp"
section: "8"
letter: "s"
url: "/docs/linux/man/8-samusrgrp/"
description: "samusrgrp – add or remove users from groups in SAM database files"
---

<p>samusrgrp – add or remove users from groups in SAM database files</p> <h2>SYNOPSIS</h2>
<pre><code>samusrgrp [options] &lt;samfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>samusrgrp</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>samusrgrp</b> is a non-interactive command line utility that can add or remove a user from a local group that exists in the SAM user database of a Microsoft Windows system (Windows NT, 2000, XP, Vista, 7, 8.1, etc.). This file is usually located at \WINDOWS\system32\config\SAM on the file system of a Microsoft Windows Operating System</p>
<p>On success, the program does not output any informatin and the exit code is 0.</p>
<p>The binary program supports multiple names. If it is called named <b>samusrtogrp</b> it will assume <b>-a</b> mode (add user). If it is called named <b>samusrfromgrp</b> it will assume <b>-r</b> mode (remove user).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-a</b></dt> 
<dd>The user is added to the group. This option has to be followed by -u and -g .</dd> 
<dt><b>-r</b></dt> 
<dd>The user is removed from the group. This option has to be followed by -u and -g .</dd> 
<dt><b>-u &lt;user&gt;</b></dt> 
<dd>User to change. The user value can be provided as a username, or a RID number in hexadecimal (if the username is preceded with '0x'). Usernames including international characters will probably not work.</dd> 
<dt><b>-g &lt;group&gt;</b></dt> 
<dd>Group to change. The group can only be given as a group number, in hexadecimal, preceded with with '0x'.</dd> 
<dt><b>-l</b></dt> 
<dd>Lists the groups in the SAM database.</dd> 
<dt><b>-L</b></dt> 
<dd>Lists the groups in the SAM database as well as their members.</dd> 
<dt><b>-s</b></dt> 
<dd>Print the machine SID.</dd> 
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
<dt><b>samusrgrp -a -u theboss -g 0x220 SAMFILE</b></dt> 
<dd>Adds a user named 'theboss' to the group 0x220 (Administrators)  </dd> 
<dt><b>samusrgrp -a -u 0x3ea -g 0x221 SAMFILE</b></dt> 
<dd>Adds a user with the id '0x3aa' to the group 0x221 (Users)  </dd> 
<dt><b>samusrgrp -r -u 0x3ff -g 0x221 SAMFILE</b></dt> 
<dd>Remove a user with the id '0x3ff' from the group 0x221 (Users)  </dd>
</dl> <h2>KNOWN BUGS</h2>
<p>If the username includes international (non-ASCII) characters the program will not (usually) find it. Use the RID number instead.</p>
 <h2>SEE ALSO</h2>
<p><b>chntpwd, reged, sampasswd</b> <br/> You will find more information available on how this program works, in the text files <i>/usr/share/doc/chntpw/README.txt</i> and <i>/usr/share/doc/chntpw/MANUAL.txt</i></p>
<p>More documentation is available at the upstream's author site: <b>http://pogostick.net/~pnh/ntpasswd/</b></p>
 <h2>AUTHOR</h2>
<p>This program was written by Petter N Hagen.</p>
<p>This manual page was written by Javier Fernandez-Sanguino &lt;jfs@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
