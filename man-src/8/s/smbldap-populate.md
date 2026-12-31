---
title: "smbldap-populate(8)"
name: "smbldap-populate"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smbldap-populate/"
description: "smbldap-populate – Populate your LDAP database"
---

<p>smbldap-populate – Populate your LDAP database</p> <h2>SYNOPSIS</h2>
<pre><code>smbldap-populate [ldif-file]</code></pre><h2>DESCRIPTION</h2>
<p>The smbldap-populate command helps to populate an LDAP server by adding the necessary entries : base suffix (doesn't abort if already there), organizational units for users, groups and computers, builtin users : Administrator and guest, builtin groups (though posixAccount only, no SambaTNG support).</p>
<p>-a name Your local administrator login name (default: root)</p>
<p>-b name Your local guest login name (default: nobody)</p>
<p>-e file export an ldif file</p>
<p>-i file import an ldif file (Options -a and -b will be ignored)</p> <h2>FILES</h2>
<p>/etc/smbldap-tools/smbldap.conf : main configuration /etc/smbldap-tools/smbldap_bind.conf : credentials for binding to the directory</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-smb-conf/">smb.conf</a></b>(5)</p>
