---
title: "smbldap-groupdel(8)"
name: "smbldap-groupdel"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smbldap-groupdel/"
description: "smbldap-groupdel – Delete a group"
---

<p>smbldap-groupdel – Delete a group</p> <h2>SYNOPSIS</h2>
<pre><code>smbldap-groupdel group</code></pre><h2>DESCRIPTION</h2>
<p>The smbldap-groupdel command modifies the system account files, deleting all entries that refer to a group. The named group must exist.</p>
<p>You must manually check all filesystems to insure that no files remain with the named group as the file group ID.</p> <h2>SEE ALSO</h2>
<p><b>groupdel</b>(1)</p>
