---
title: "smbldap-userinfo(8)"
name: "smbldap-userinfo"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smbldap-userinfo/"
description: "smbldap-userinfo – change user real name, information and shell"
---

<p>smbldap-userinfo – change user real name, information and shell</p> <h2>SYNOPSIS</h2>
<pre><code>smbldap-userinfo [-f full_name] [-r room_no] [-w work_ph] [-h home_ph] [-o other] [-s login_shell] [-l] [-?] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>This command changes user gecos fields and login shell. The normal user can change only the fields for his own account, the super user may change the fiels for any account.</p>
<p>If none of the options are selected, the command is run in an interactive mode for the current user account. User is asked for all fields. To accept a default value you should just press &lt;ENTER&gt;, otherwise write text and press &lt;ENTER&gt;.</p>
<p>posixAccount objectClasses has to be present in the modified entry. If inetOrgPerson objectClass is also present additional attributes will be changed (givenName,sn,roomNumber,telephoneNumber, homePhone)</p>
<p>-l <br/> Display users information and password status.</p>
<p>-f full_name <br/> affected attributes: 'gecos', 'cn' (and 'givenName', 'sn' <br/> if inetOrgPerson is present)</p>
<p>-r room_number <br/> affected attributes: 'gecos' (and 'roomNumber' <br/> if inetOrgPerson is present)</p>
<p>-w work_phone <br/> affected attributes: 'gecos' (and 'telephoneNumber' <br/> if inetOrgPerson is present)</p>
<p>-h home_phone <br/> affected attributes: 'gecos' (and 'homePhone' <br/> if inetOrgPerson is present)</p>
<p>-o other <br/> affected attributes: 'gecos'</p>
<p>-s login_shell <br/> affected attributes: 'loginShell'</p>
<p>-? show the help message</p>
<p>-v verbose - show modified user entry</p>
