---
title: "smbldap-userdel(8)"
name: "smbldap-userdel"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smbldap-userdel/"
description: "smbldap-userdel – Delete a user account and related files"
---

<p>smbldap-userdel – Delete a user account and related files</p> <h2>SYNOPSIS</h2>
<pre><code>smbldap-userdel [-r] login</code></pre><h2>DESCRIPTION</h2>
<p>The smbldap-userdel command modifies the system account files, deleting all entries that refer to user defined in &quot;login&quot;. The named user must exist.</p>
<p>-r Files in the user's home directory will be removed along with the home directory itself. Files located in other file systems will have to be searched for and deleted manually.</p> <h2>SEE ALSO</h2>
<p><b>userdel</b>(1)</p>
