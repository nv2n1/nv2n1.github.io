---
title: "svsetup(8)"
name: "svsetup"
section: "8"
letter: "s"
url: "/docs/linux/man/8-svsetup/"
description: "svsetup – Service setup tool for daemontools"
---

<p>svsetup – Service setup tool for daemontools</p> <h2>SYNOPSIS</h2>
<pre><code>svsetup [OPTION]... CMD SERVICE</code></pre><h2>DESCRIPTION</h2>
<p>Service setup tool for daemontools</p>
<dl> 
<dt><b>-u</b> USER</dt> 
<dd>Specify service user name (Default: root)</dd> 
<dt><b>-l</b> USER</dt> 
<dd>Specify log user name (Default: root)</dd> 
<dt><b>-n</b></dt> 
<dd>Do not setup logging with multilog</dd> 
<dt><b>-e</b> ETCDIR</dt> 
<dd>Specify cfg directory (Default: <i>/etc/sv/SERVICE</i>)</dd> 
<dt><b>-L</b> LOGDIR</dt> 
<dd>Specify log directory (Default: <i>/var/log/sv/SERVICE</i>)</dd> 
<dt><b>-s</b> SERVICEDIR</dt> 
<dd>Specify service directory (Default: automatically</dd>
<dd>detected)</dd></dl>
<dl> 
<dt><b>-d</b></dt> 
<dd>Delete service user on removal</dd> 
<dt><b>-D</b></dt> 
<dd>Delete log user on removal</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and exit</dd> 
<dt>CMD</dt> 
<dd>Specifies action to perform:</dd> 
<dt>CREATE</dt> 
<dd>Create new service</dd> 
<dt>REMOVE</dt> 
<dd>Delete existing service</dd> 
<dt>ENABLE</dt> 
<dd>Enable service</dd> 
<dt>DISABLE</dt> 
<dd>Disable service</dd> 
<dt>SERVICE</dt> 
<dd>Specifies the service name</dd>
</dl>
<p>NOTE: If you REMOVE a service and specify a service user (with <b>-u</b>) and/or a log user (with <b>-l</b>) these users (except root) are removed, too, if you also specify the option <b>-d</b> and/or <b>-D</b>! This happens without any confirmation requests and the users are deleted even if they were not created by svsetup!</p>
<p>If you create a new service a default run script is created. If there is already a run script in ETCDIR this existing runscript is used instead.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Klaus Reimer &lt;k@ailis.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2011 by Klaus Reimer <br/> This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
