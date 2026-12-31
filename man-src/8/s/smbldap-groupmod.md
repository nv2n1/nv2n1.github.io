---
title: "smbldap-groupmod(8)"
name: "smbldap-groupmod"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smbldap-groupmod/"
description: "smbldap-groupmod – Modify a group"
---

<p>smbldap-groupmod – Modify a group</p> <h2>SYNOPSIS</h2>
<pre><code>smbldap-groupmod [-g gid [-o]] [-a] [-r rid] [-s sid] [-t group type] [-n group_name ] [-m members(,)] [-x members (,)] group</code></pre><h2>DESCRIPTION</h2>
<p>The smbldap-groupmod command modifies the system account files to reflect the changes that are specified on the command line. The options which apply to the smbldap-groupmod command are</p>
<p>-g gid The numerical value of the group's ID. This value must be unique, unless the -o option is used. The value must be non negative. Any files which the old group ID is the file roup ID must have the file group ID changed manually.</p>
<p>-n group_name <br/> The name of the group will be changed from group to group_name.</p>
<p>-m members <br/> The members to be added to the group in comma-delimeted form.</p>
<p>-x members <br/> The members to be removed from the group in comma-delimted form.</p>
<p>-a <br/> add an automatic Security ID for the group (SID).</p>
<p>-s sid <br/> set the group SID. <br/> The SID must be unique and defined with the domain Security ID ($SID) like sid=$SID-rid where rid is the group rid.</p>
<p>-r rid <br/> set the group rid. <br/> The SID is then calculated as sid=$SID-rid where $SID is the domain Security ID.</p>
<p>-t group type <br/> set the NT Group type for the new group. Available values are 2 (domain group), 4 (local group) and 5 (builtin group). The default group type is 2.</p> <h2>EXAMPLES</h2>
<p>smbldap-groupmod -g 253 development This will change the GID of the 'development' group to '253'.</p>
<p>smbldap-groupmod -n Idiots Managers This will change the name of the 'Managers' group to 'Idiots'.</p>
<p>smbldap-groupmod -m &quot;jdoe,jsmith&quot; &quot;Domain Admins&quot; This will add 'jdoe' and 'jsmith' to the 'Domain Admins' group.</p>
<p>smbldap-groupmod -x &quot;jdoe,jsmith&quot; &quot;Domain Admins&quot; This will remove 'jdoe' and 'jsmith' from the 'Domain Admins' group.</p> <h2>SEE ALSO</h2>
<p><b>groupmod</b>(1)</p>
