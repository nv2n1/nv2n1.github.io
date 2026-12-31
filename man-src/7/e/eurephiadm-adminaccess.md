---
title: "eurephiadm-adminaccess(7)"
name: "eurephiadm-adminaccess"
section: "7"
letter: "e"
url: "/docs/linux/man/7-eurephiadm-adminaccess/"
description: "eurephiadm-adminaccess – Access control for eurephia administration features"
---

<p><b>eurephiadm-adminaccess - Access control for eurephia administration features</b></p> <h2>DESCRIPTION</h2>
<p>The <b>eurephiadm adminaccess</b> is used to grant eurephia users access to the different administration modules in eurephia.</p>
<p>Available modes for the <b>adminaccess</b> command are:</p>
<dl> 
<dt><b>-G</b> | <b>--grant</b></dt> 
<dd>Grant a specific access level to a user</dd> 
<dt><b>-R</b> | <b>--revoke</b></dt> 
<dd>Revoke access levels</dd> 
<dt><b>-l</b> | <b>--list</b></dt> 
<dd>List all granted accesses</dd>
</dl>
<p><b>-h</b> | <b>--help</b> &lt;mode&gt; Help about a specific mode</p> <h2>LIST MODE</h2>
<p>The list mode will show the granted user access levels</p>
<dl> 
<dt><b>-i</b> | <b>--uid</b></dt> 
<dd>User account ID</dd> 
<dt><b>-u</b> | <b>--username</b></dt> 
<dd>User name</dd> 
<dt><b>-I</b> | <b>--interface</b></dt> 
<dd>Which interfaces to show (default &quot;C&quot;)</dd>
</dl>
<p><b>-a</b> | <b>--access-level</b> Which access level to show</p> <h2>GRANT MODE</h2>
<p>The grant mode will grant a user access to a specified access level.</p>
<dl> 
<dt><b>-i</b> | <b>--uid</b></dt> 
<dd>User account ID</dd> 
<dt><b>-I</b> | <b>--interface</b></dt> 
<dd>Grant access through which interface (default &quot;C&quot;)</dd>
</dl>
<p><b>-a</b> | <b>--access-level</b> Which access level to grant access to</p> <h2>REVOKE MODE</h2>
<p>The revoke mode will remove an access from the desired user accounts.</p>
<dl> 
<dt><b>-i</b> | <b>--uid</b></dt> 
<dd>User account ID</dd> 
<dt><b>-I</b> | <b>--interface</b></dt> 
<dd>Revoke access from interface (default &quot;C&quot;)</dd>
</dl>
<p><b>-a</b> | <b>--access-level</b> Which access level to revoke access from</p> <h2>ACCESS LEVELS</h2>
<dl> 
<dt><b>attempts</b></dt> 
<dd>This access level grants access to the <b>eurephiadm attempts</b> command. The attempts command can list, reset or delete login attempts records in the database.</dd> 
<dt><b>blacklist</b></dt> 
<dd>This is similar to the attempts access. It provides access to the <b>eurphiadm blacklist</b> command, where you can list, add or delete blacklisted usernames, certificate digests or IP addresses.</dd> 
<dt><b>certadmin</b></dt> 
<dd>This level is needed to use the <b>eurephiadm certs</b> command. This commands provides you access to list, add or delete certificate information which the eurephia plug-in will use during the authentication process.</dd> 
<dt><b>config</b></dt> 
<dd>This level grants access to the <b>eurephiadm config</b> and <b>eurephiadm show-config</b> commands. The latter command will list out both the <b>eurephiadm</b> config file and all configuration parameters in the database. The <b>config</b> command is used to set or delete configuration parameters in the database.</dd> 
<dt><b>fwprofiles</b></dt> 
<dd>This access level is needed to list, add or delete firewall profiles eurephia which may use.</dd> 
<dt><b>useradmin</b></dt> 
<dd>This provides access to the <b>eurephiadm users</b> and <b>eurephiadm usercerts</b> commands, which is used to create or delete user accounts and link the user accounts together with a certificate and a firewall access profile.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-eurephiadm/">eurephiadm</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008-2012 David Sommerseth &lt;dazo@users.sourceforge.net&gt;</p>
