---
title: "userlist(8)"
name: "userlist"
section: "8"
letter: "u"
url: "/docs/linux/man/8-userlist/"
description: "userlist – Userlisting of who's on your system."
---

<p>userlist – Userlisting of who's on your system.</p> <h2>SYNOPSIS</h2>
<pre><code>userlist</code></pre><h2>DESCRIPTION</h2>
<p>This program simply gives you a listing of who is connected to your system. It is used primarily in the sorted listing of <b>cfingerd</b>, which utilitizes the same method of display for a more uniform output between systems. (It also made more sense to do it this way instead of having jumbled up display listings in sorted finger displays. Besides, it made more sense to do this than use finger. :)</p>
<p>This program functions with the same types of things in mind that <b>cfingerd</b> does. If the user has a <i>.nofinger</i> file, their username will not be displayed in the userlisting.</p>
<p>Example output is shown as:</p>
<p> <br/> Username Real Name Idletime TTY Remote console <br/> username I'm real ... 9d 23:59 0 (remote.site.com)</p>
<p>where it would display the user's login name, the user's real name, their idle time given in the format &quot;dd hh:mm&quot;, their TTY, and their remote location (or where they're telnetting from).</p>
<p>If the username is over 8 characters, the program will not search for their information in the passwd file, since it may be too long. Besides, it checks getpwnam, anyway. :) <br/>
</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Give standard CFINGERD (custom) output.</dd> 
<dt><b>-n</b></dt> 
<dd>List only people idle less than one day.</dd>
</dl> <h2>ADDITIONAL</h2>
<p>Although userlist is not required to run as suid root, it is a good idea. The reason is it checks each users' directory for a <i>.nofinger</i> file. If indeed that user has a <i>.nofinger</i> file in his/her directory, that user will not be shown in the userlisting.</p>
<p>If you change the program to run as nobody.nobody, you are free to do so. But you will also show the users if they are online, regardless of whether or not they have a &quot;.nofinger&quot; file (as long as their directory is NOT world-readable.) <br/>
</p> <h2>CONTACTING</h2>
<p>If you like this program, have any suggestions on how it could be modified, or have bug reports, please write to: khollis@bitgate.com.</p>
<p>Your continued Public Domain support is appreciated! Thanks. <br/>
</p> <h2>SEE ALSO</h2>
<p><b>cfingerd.conf</b>(5), <b>cfingerd</b>(8), <b><a href="/docs/linux/man/1-finger/">finger</a></b>(1).</p>
