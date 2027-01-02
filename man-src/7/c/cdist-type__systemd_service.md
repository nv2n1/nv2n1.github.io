---
title: "cdist-type__systemd_service(7)"
name: "cdist-type__systemd_service"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__systemd_service/"
description: "cdist-type__systemd_service – Controls a systemd service state"
---

<p>cdist-type__systemd_service – Controls a systemd service state</p> <h2>DESCRIPTION</h2>
<p>This type controls systemd services to define a state of the service, or an action like reloading or restarting. It is useful to reload a service after configuration applied or shutdown one service.</p>
<p>The activation or deactivation is out of scope. Look for the <b>cdist-type__systemd_util</b>(7) type instead.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>String which will used as name instead of the object id.</dd> 
<dt><b>state</b></dt> 
<dd>The state which the service should be in:</dd>
</dl> <dl> 
<dt><b>running</b></dt> 
<dd>Service should run (default)</dd> 
<dt><b>stopped</b></dt> 
<dd>Service should be stopped</dd>
</dl>
<dl> 
<dt><b>action</b></dt> 
<dd>Executes an action on on the service. It will only execute it if the service keeps the state <b>running</b>. There are following actions, where:</dd>
</dl> <dl> 
<dt><b>reload</b></dt> 
<dd>Reloads the service</dd> 
<dt><b>restart</b></dt> 
<dd>Restarts the service</dd>
</dl>
<h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>if-required</b></dt> 
<dd>Only execute the action if at minimum one required type outputs a message to <b>$__messages_out</b>. Through this, the action should only executed if a dependency did something. The action will not executed if no dependencies given.</dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>start</b></dt> 
<dd>Started the service</dd> 
<dt><b>stop</b></dt> 
<dd>Stopped the service</dd> 
<dt><b>restart</b></dt> 
<dd>Restarted the service</dd> 
<dt><b>reload</b></dt> 
<dd>Reloaded the service</dd>
</dl><h2>ABORTS</h2>
<p>Aborts in following cases:</p>
<p>systemd or the service does not exist</p> <h2>EXAMPLES</h2> 
<pre># service must run
__systemd_service nginx
# service must stopped
__systemd_service sshd \
    --state stopped
# restart the service
__systemd_service apache2 \
    --action restart
# makes sure the service exist with an alternative name
__systemd_service foo \
    --name sshd
# reload the service for a modified configuration file
# only reloads the service if the file really changed
require=&quot;__file/etc/foo.conf&quot; __systemd_service foo \
    --action reload --if-required
</pre>
<h2>AUTHORS</h2>
<p>Matthias Stecher &lt;matthiasstecher at gmx.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020 Matthias Stecher. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
