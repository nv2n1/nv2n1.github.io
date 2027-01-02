---
title: "slapo-smbk5pwd(5)"
name: "slapo-smbk5pwd"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-smbk5pwd/"
description: "slapo-smbk5pwd – Samba & Kerberos password sync overlay to slapd"
---

<p>slapo-smbk5pwd – Samba &amp; Kerberos password sync overlay to slapd</p> <h2>SYNOPSIS</h2>
<p>ETCDIR/slapd.conf</p><p>include &lt;path to&gt;/krb5-kdc.schema</p><p>include &lt;path to&gt;/samba.schema</p><p>moduleload smbk5pwd.so</p><p>...</p><p>database mdb</p><p>...</p><p>overlay smbk5pwd</p><h2>DESCRIPTION</h2>
<p>The <b>smbk5pwd</b> overlay to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) overloads the Password Modify Extended Operation (RFC 3062) to update Kerberos keys and Samba password hashes for an LDAP user, as well as updating password change related attributes for Kerberos, Samba and/or UNIX user accounts.</p>
<p>The Samba support is written using the Samba 3.0 LDAP schema; Kerberos support is written for Heimdal using its hdb-ldap backend.</p>
<p>Additionally, a new <b>{K5KEY}</b> password hash mechanism is provided. For <b>krb5KDCEntry</b> objects that have this scheme specifier in their <i>userPassword</i> attribute, Simple Binds will be checked against the Kerberos keys of the entry. No data is needed after the <b>{K5KEY}</b> scheme specifier in the <i>userPassword</i>, it is looked up from the entry directly.</p>
 <h2>CONFIGURATION</h2>
<p>The <b>smbk5pwd</b> overlay supports the following <b>slapd.conf</b> configuration options, which should appear after the <b>overlay</b> directive:</p>
<dl> 
<dt><b>smbk5pwd-enable</b><i> &lt;module&gt;</i></dt> 
<dd>can be used to enable only the desired modules. Legal values for <i>&lt;module&gt;</i> are</dd>
</dl>
 <dl> 
<dt><b>krb5</b></dt> 
<dd>If the user has the <b>krb5KDCEntry</b> objectclass, update the <b>krb5Key</b> and <b>krb5KeyVersionNumber</b> attributes using the new password in the Password Modify operation, provided the Kerberos account is not expired. Exiration is determined by evaluating the <b>krb5ValidEnd</b> attribute.</dd> 
<dt><b>samba</b></dt> 
<dd>If the user is a <b>sambaSamAccount</b> object, synchronize the <b>sambaNTPassword</b> to the password entered in the Password Modify operation, and update <b>sambaPwdLastSet</b> accordingly.</dd> 
<dt><b>shadow</b></dt> 
<dd>Update the attribute <b>shadowLastChange</b>, if the entry has the objectclass <b>shadowAccount</b>.</dd>
</dl>
<p>By default all modules compiled in are enabled. Setting the config statement restricts the enabled modules to the ones explicitly mentioned.</p> <dl> 
<dt><b>smbk5pwd-can-change</b><i> &lt;seconds&gt;</i></dt> 
<dd>If the <b>samba</b> module is enabled and the user is a <b>sambaSamAccount</b>, update the attribute <b>sambaPwdCanChange</b> to point <i>&lt;seconds&gt;</i> into the future, essentially denying any Samba password change until then. A value of <b>0</b> disables this feature.</dd> 
<dt><b>smbk5pwd-must-change</b><i> &lt;seconds&gt;</i></dt> 
<dd>If the <b>samba</b> module is enabled and the user is a <b>sambaSamAccount</b>, update the attribute <b>sambaPwdMustChange</b> to point <i>&lt;seconds&gt;</i> into the future, essentially setting the Samba password expiration time. A value of <b>0</b> disables this feature.</dd>
</dl>
<p>Alternatively, the overlay supports table-driven configuration, and thus can be run-time loaded and configured via back-config.</p>
 <h2>EXAMPLE</h2>
<p>The layout of a slapd.d based, table-driven configuration entry looks like:</p>

<pre>        # {0}smbk5pwd, {1}mdb, config
        dn: olcOverlay={0}smbk5pwd,olcDatabase={1}mdb,cn=config
        objectClass: olcOverlayConfig
        objectClass: olcSmbK5PwdConfig
        olcOverlay: {0}smbk5pwd
        olcSmbK5PwdEnable: krb5
        olcSmbK5PwdEnable: samba
        olcSmbK5PwdMustChange: 2592000
</pre>
<p>which enables both <b>krb5</b> and <b>samba</b> modules with a Samba password expiration time of 30 days (= <b>2592000</b> seconds).</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/1-ldappasswd/">ldappasswd</a></b>(1), <b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3),</p>
<p>&quot;OpenLDAP Administrator's Guide&quot; (http://www.OpenLDAP.org/doc/admin/)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This manual page has been written by Peter Marschall based on the module's README file written by Howard Chu.</p>
<p><b>OpenLDAP</b> is developed and maintained by The OpenLDAP Project (http://www.openldap.org/). <b>OpenLDAP</b> is derived from University of Michigan LDAP 3.3 Release.</p>
