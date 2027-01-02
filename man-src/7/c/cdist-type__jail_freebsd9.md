---
title: "cdist-type__jail_freebsd9(7)"
name: "cdist-type__jail_freebsd9"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__jail_freebsd9/"
description: "cdist-type__jail_freebsd9 – Manage FreeBSD jails"
---

<p>cdist-type__jail_freebsd9 – Manage FreeBSD jails</p> <h2>DESCRIPTION</h2>
<p>This type is used on FreeBSD &lt;= 9.x to manage jails.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;.</dd> 
<dt><b>jailbase</b></dt> 
<dd>The location of the .tgz archive containing the base fs for your jails.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>The name of the jail. Default is to use the object_id as the jail name.</dd> 
<dt><b>ip</b></dt> 
<dd>The ifconfig style IP/netmask combination to use for the jail guest. If the state parameter is &quot;present,&quot; this parameter is required.</dd> 
<dt><b>hostname</b></dt> 
<dd>The FQDN to use for the jail guest. Defaults to the name parameter.</dd> 
<dt><b>interface</b></dt> 
<dd>The name of the physical interface on the jail server to bind the jail to. Defaults to the first interface found in the output of ifconfig -l.</dd> 
<dt><b>devfs-ruleset</b></dt> 
<dd>The name of the devfs ruleset to associate with the jail. Defaults to &quot;jailrules.&quot; This ruleset must be copied to the server via another type. To use this option, devfs-enable must be &quot;true.&quot;</dd> 
<dt><b>jaildir</b></dt> 
<dd>The location on the remote server to use for hosting jail filesystems. Defaults to /usr/jail.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>stopped</b></dt> 
<dd>Do not start the jail</dd> 
<dt><b>devfs-disable</b></dt> 
<dd>Whether to disallow devfs mounting within the jail</dd> 
<dt><b>onboot</b></dt> 
<dd>Whether to add the jail to rc.conf's jail_list variable.</dd>
</dl><h2>CAVEATS</h2>
<p>This type does not currently support modification of jail options. If, for example a jail needs to have its IP address or netmask changed, the jail must be removed then re-added with the correct IP address/netmask or the appropriate line (jail_&lt;name&gt;_ip=&quot;...&quot;) modified within rc.conf through some alternate means.</p> <h2>MESSAGES</h2> <dl> 
<dt><b>start</b></dt> 
<dd>The jail was started</dd> 
<dt><b>stop</b></dt> 
<dd>The jail was stopped</dd> 
<dt><b>create:</b></dt> 
<dd>The jail was created</dd> 
<dt><b>delete</b></dt> 
<dd>The jail was deleted</dd> 
<dt><b>onboot</b></dt> 
<dd>The jail was configured to start on boot</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Create a jail called www
__jail_freebsd9 www --state present --ip &quot;192.168.1.2&quot; --jailbase /my/jail/base.tgz
# Remove the jail called www
__jail_freebsd9 www --state absent --jailbase /my/jail/base.tgz
# The jail www should not be started
__jail_freebsd9 www --state present --stopped \
   --ip &quot;192.168.1.2 netmask 255.255.255.0&quot; \
   --jailbase /my/jail/base.tgz
# Use the name variable explicitly
__jail_freebsd9 thisjail --state present --name www \
   --ip &quot;192.168.1.2&quot; \
   --jailbase /my/jail/base.tgz
# Go nuts
__jail_freebsd9 lotsofoptions --state present --name testjail \
   --ip &quot;192.168.1.100 netmask 255.255.255.0&quot; \
   --hostname &quot;testjail.example.com&quot; --interface &quot;em0&quot; \
   --onboot --jailbase /my/jail/base.tgz --jaildir /jails
</pre>
<h2>SEE ALSO</h2>
<p><b>jail</b>(8)</p> <h2>AUTHORS</h2>
<p>Jake Guffey &lt;&lt;jake.guffey--@--eprotex.com&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012-2016 Jake Guffey. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
