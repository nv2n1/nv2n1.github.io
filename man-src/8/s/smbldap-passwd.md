---
title: "smbldap-passwd(8)"
name: "smbldap-passwd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smbldap-passwd/"
description: "smbldap-passwd – change user password"
---

<p>smbldap-passwd – change user password</p> <h2>SYNOPSIS</h2>
<pre><code>smbldap-passwd [-?|--help|-s|-u] [name]</code></pre><h2>DESCRIPTION</h2>
<p>smbldap-passwd changes passwords for user accounts. A normal user may only change the password for their own account, the super user may change the password for any account.</p>
<p>If option -s specified then changed only samba password. If options -u specified then changed only UNIX password. With no options then changed both - UNIX and samba passwords.</p>
<p>Password Changes The user is first prompted for their old password, if one is present. This password is then tested against the stored password by binding to the server. The user has only one chance to enter the correct passwword. The super user is permitted to bypass this step so that forgotten passwords may be changed. The user is then prompted for a replacement password. As a general guideline, passwords should consist of 6 to 8 characters including one or more from each of following sets:</p>
<p>Lower case alphabetics</p>
<p>Upper case alphabetics</p>
<p>Digits 0 thru 9</p>
<p>Punctuation marks</p>
<p>Password will prompt again and compare the second entry against the first. Both entries are require to match in order for the password to be changed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1)</p>
