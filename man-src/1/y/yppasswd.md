---

title: "yppasswd(1)"
name: "yppasswd"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yppasswd/"
description: "yppasswd, ypchfn, ypchsh – change your password in the NIS database"
---

<p>yppasswd, ypchfn, ypchsh – change your password in the NIS database</p> <h2>SYNOPSIS</h2>
<pre><code>yppasswd [-f] [-l] [-p] [user]
ypchfn [user]
ypchsh [user]</code></pre><h2>DESCRIPTION</h2>
<p>In the old days, the standard <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b><a href="/docs/linux/man/1-chfn/">chfn</a></b>(1) and <b><a href="/docs/linux/man/1-chsh/">chsh</a></b>(1) tools could not be used under Linux to change the users NIS password, shell and GECOS information. For changing the NIS information, they were replaced by their NIS counterparts, <b>yppasswd</b>, <b>ypchfn</b> and <b>ypchsh</b>.</p>
<p>Today, this versions are deprecated and should not be used any longer.</p>
<p>Using the command line switches, you can choose whether to update your password <b>-p</b>, your login shell <b>-l</b>, or your GECOS field <b>-f</b>, or a combination of them. <b>yppasswd</b> implies the <b>-p</b> option, if no other option is given. If you use the <b>-f</b> or <b>-l</b> option, you also need to add the <b>-p</b> flag. <b>ypchfn</b> implies the <b>-f</b> option, and <b>ypchsh</b> <b>-l</b>.</p>
<p>When invoked without the <i>user</i> argument, the account information for the invoking user will be updated, otherwise that of <i>user</i> will be updated. This option is only available to the super-user. If the yppasswdd daemon on the server supports it, you can give the root password of the server instead of the users [old] password.</p>
<p>All tools will first prompt the user for the current NIS password needed for authentication with the <b><a href="/docs/linux/man/8-yppasswdd/">yppasswdd</a></b>(8) daemon. Subsequently, the program prompts for the updated information:</p>
<dl> 
<dt><b>yppasswd</b> or <b>-p</b></dt> 
<dd>Change the user's NIS password.	The user is prompted for the new password. While typing the password, echoing is turned off, so the password does not appear on the screen. An empty password is rejected, as are passwords shorter than six characters. The user will then be requested to retype the password to make sure it wasn't	misspelled the first time.</dd> 
<dt><b>ypchsh</b> or <b>-l</b></dt> 
<dd>Change the user's login shell. The user is prompted for a new shell, offering the old one as default:</dd> 
 
<dd><pre>Login shell [/bin/sh]: _</pre> </dd> 
 
<dd>To accept the default, simply press return. To clear the shell field in your <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5) file entry (so that the system's default shell is selected), enter the string <i>none</i>.</dd> 
<dt><b>ypchfn</b> or <b>-f</b></dt> 
<dd>Change the user's full name and related information. Traditionally, some applications expect the GECOS field (field 4) of the <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5) file to contain the user's real name (as opposed to the login name) plus some additional information like the office phone number. This information is displayed by <b><a href="/docs/linux/man/1-finger/">finger</a></b>(1) and probably some other tools, too.</dd> 
 
<dd>When setting the full name, <b>ypchfn</b> displays the following prompts, with the defaults in brackets:</dd> 
 
<dd><pre>Name [Joe Doe]:
Location [2nd floor, bldg 34]:
Office Phone [12345]:
Home Phone []:</pre> </dd> 
 
<dd>To accept a default, simply press return. To clear a field, enter the string <i>none</i>.</dd>
</dl> <h2>NOTE</h2>
<p><b>yppasswd</b> cannot do password checks on systems, where shadow passwords are enabled. On such systems, a PAM enabled <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1) should be used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chfn/">chfn</a></b>(1), <b><a href="/docs/linux/man/1-chsh/">chsh</a></b>(1), <b><a href="/docs/linux/man/1-finger/">finger</a></b>(1), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5), <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b><a href="/docs/linux/man/1-ypcat/">ypcat</a></b>(1), <b><a href="/docs/linux/man/8-yppasswdd/">yppasswdd</a></b>(8), <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8), <b><a href="/docs/linux/man/1-ypwhich/">ypwhich</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>yppasswd</b> is part of the <b>yp-tools</b> package, which was written by Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;.</p>
