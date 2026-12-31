---

title: "sgepasswd(1)"
name: "sgepasswd"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sgepasswd/"
description: "sgepasswd – Modify the Grid Engine password file of Grid Engine"
---

<p>sgepasswd – Modify the Grid Engine password file of Grid Engine</p> <h2>SYNTAX</h2>
<p><b>sgepasswd</b> [[ <b>-D domain</b> ] <b>-d user</b> ]</p>
<p><b>sgepasswd</b> [ <b>-D domain</b> ] [ <b>user</b> ]</p> <h2>DESCRIPTION</h2>
<p><i>sgepasswd</i> modifies the Grid Engine password file <i><a href="/docs/linux/man/5-sgepasswd/">sgepasswd</a></i>(5).</p>
<p>This file contains a list of usernames and their Microsoft Windows password in encrypted form. <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) and <i><a href="/docs/linux/man/8-sge_shepherd/">sge_shepherd</a></i>(8) on hosts running Microsoft Windows as operating systems use this information to start jobs for a certain user.</p>
<p>Each user can use the <i>sgepasswd</i> application to add a new entry for their own user account. (In fact, normal users can create an entry for any account, so the entry should be made initially, when the account is created.) It is also possible to change the stored password with <i>sgepasswd</i> if the user knows the old one.</p>
<p>The root user additionally has permission to change the password entries for other user accounts. Root can also delete existing entries.</p>
<p>The <i>sgepasswd</i> binary is only available on non-Windows hosts.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D domain</b></dt> 
<dd>By default <i>sgepasswd</i> will add/modify the current Unix username without a domain specification. This switch can be used to add a domain specification in front of the current user name. Consult your Microsoft Windows documentation to get more information about domain users.</dd> 
<dt><b>-d user</b></dt> 
<dd>Only root can use this parameter to delete entries from the <i><a href="/docs/linux/man/5-sgepasswd/">sgepasswd</a></i>(5) file.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints a listing of all options.</dd>
</dl> <h2>NOTE</h2>
<p>Prevent relevant jobs running before a password is changed both with <i>sgepasswd</i> and in the Windows domain. Otherwise, if multiple jobs try to run on a Windows host as the user concerned, and are unable to access the right password, Windows' intrusion detection system may disable the account. <i>sgepasswd</i> and in the Windows domain.</p> <h2>SECURITY</h2>
<p>This is a non-trivial program which needs to be setuid root, operating with various user-supplied input. It probably shouldn't be installed setuid if it is not needed to support Windows hosts.</p>
<p>See above concerning making initial entries.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_CERTFILE</b></dt> 
<dd>Specifies the location of the public key file. By default <i>sgepasswd</i> will use $SGE_ROOT/$SGE_CELL/common/sgeCA/certs/cert.pem.</dd> 
<dt><b>SGE_KEYFILE</b></dt> 
<dd>If set, specifies the location of the private key file. Default is /var/lib/sgeCA/port$SGE_QMASTER_PORT/$SGE_CELL/private/key.pem.</dd> 
<dt><b>SGE_RANDFILE</b></dt> 
<dd>If set, specifies the location of the seed used to create encrypted versions of user passwords. Default is /var/lib/sgeCA/port${SGE_QMASTER_PORT}/${SGE_CELL}/private/rand.seed.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/5-sgepasswd/">sgepasswd</a></i>(5)</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
