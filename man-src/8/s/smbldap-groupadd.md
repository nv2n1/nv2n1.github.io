---
title: "smbldap-groupadd(8)"
name: "smbldap-groupadd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smbldap-groupadd/"
description: "smbldap-groupadd – Create a new group"
---

<p>smbldap-groupadd – Create a new group</p> <h2>SYNOPSIS</h2>
<pre><code>smbldap-groupadd [-g gid ] [-a] [-o] [-r rid] [-s sid] [-t group type] [-p] group</code></pre><h2>DESCRIPTION</h2>
<p>The smbldap-groupadd command creates a new group account using the values specified on the command line and the default values from the configuration file. The new group will be entered into the system files as needed. Available options are :</p>
<p>-g gid <br/> The numerical value of the group's ID. This value must be <br/> unique, unless the -o option is used. The value must be non- <br/> negative. The default is to use the smallest ID value greater <br/> than 1000 and greater than every other group.</p>
<p>-a <br/> add an automatic Security ID for the group (SID).</p>
<p>-b <br/> the group is also a AIX group</p>
<p>-o <br/> gid is not unique</p>
<p>-p <br/> print the gidNumber to stdout</p>
<p>-s sid <br/> set the group SID. <br/> The SID must be unique and defined with the domain Security ID <br/> ($SID) like sid=$SID-rid where rid is the group rid.</p>
<p>-r rid <br/> set the group rid. <br/> The SID is then calculated as sid=$SID-rid where $SID is the <br/> domain Security ID.</p>
<p>-t group type <br/> set the NT Group type for the new group. Available values are <br/> 2 (domain group), 4 (local group) and 5 (builtin group). <br/> The default group type is 2.</p> <h2>SEE ALSO</h2>
<p><b>groupadd</b>(1)</p>
