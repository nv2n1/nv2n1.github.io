---
title: "pam_ldap(8)"
name: "pam_ldap"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_ldap/"
description: "pam_ldap – PAM module for LDAP-based authentication"
---

<p>pam_ldap – PAM module for LDAP-based authentication</p> <h2>SYNOPSIS</h2>
<pre><code>pam_ldap.so
[...]</code></pre><h2>DESCRIPTION</h2>
<p>This is a PAM module that uses an LDAP server to verify user access rights and credentials.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>use_first_pass</b></dt> 
<dd>Specifies that the PAM module should use the first password provided in the authentication stack and not prompt the user for a password.</dd> 
<dt><b>try_first_pass</b></dt> 
<dd>Specifies that the PAM module should use the first password provided in the authentication stack and if that fails prompt the user for a password.</dd> 
<dt><b>nullok</b></dt> 
<dd>Specifying this option allows users to log in with a blank password. Normally logins without a password are denied.</dd> 
<dt><b>ignore_unknown_user</b></dt> 
<dd>Specifies that the PAM module should return PAM_IGNORE for users that are not present in the LDAP directory. This causes the PAM framework to ignore this module.</dd> 
<dt><b>ignore_authinfo_unavail</b></dt> 
<dd>Specifies that the PAM module should return PAM_IGNORE if it cannot contact the LDAP server. This causes the PAM framework to ignore this module.</dd> 
<dt><b>no_warn</b></dt> 
<dd>Specifies that warning messages should not be propagated to the PAM application.</dd> 
<dt><b>use_authtok</b></dt> 
<dd>This causes the PAM module to use the earlier provided password when changing the password. The module will not prompt the user for a new password (it is analogous to <b>use_first_pass</b>).</dd> 
<dt><b>debug</b></dt> 
<dd>This option causes the PAM module to log debugging information to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3).</dd> 
<dt><b>minimum_uid=</b><i>UID</i></dt> 
<dd>This option causes the PAM module to ignore the user if the user id is lower than the specified value. This can be used to bypass LDAP checks for system users (e.g. by setting it to 1000).</dd>
</dl> <h2>MODULE SERVICES PROVIDED</h2>
<p>All services are provided by this module but currently sessions changes are not implemented in the nslcd daemon.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/pam.conf</i></dt> 
<dd>the main PAM configuration file</dd> 
<dt><i>/etc/nslcd.conf</i></dt> 
<dd>The configuration file for the <b>nslcd</b> daemon (see <b><a href="/docs/linux/man/5-nslcd-conf/">nslcd.conf</a></b>(5))</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-pam-conf/">pam.conf</a></b>(5), <b><a href="/docs/linux/man/8-nslcd/">nslcd</a></b>(8), <b><a href="/docs/linux/man/5-nslcd-conf/">nslcd.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p>This manual was written by Arthur de Jong &lt;arthur@arthurdejong.org&gt;.</p>
