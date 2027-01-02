---
title: "shibd(8)"
name: "shibd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-shibd/"
description: "shibd – Shibboleth daemon"
---

<p>shibd – Shibboleth daemon</p> <h2>SYNOPSIS</h2>
<pre><code>shibd [-tfFvh] [-c config] [-d prefix] [-p pidfile] [-w seconds] [-x catalog]</code></pre><h2>DESCRIPTION</h2>
<p><b>shibd</b> is the Shibboleth daemon. It handles attribute requests from the Apache Shibboleth module and should run in conjunction with it.</p> <h2>OPTIONS</h2>
<p><b>shibd</b> takes the following command-line options.</p>
<dl> 
<dt><b>-c</b> <i>pathname</i></dt> 
<dd>Specifies the pathname of <b>shibd</b>'s configuration file. Defaults to /etc/shibboleth/shibboleth2.xml or the value of the SHIBSP_CONFIG environment variable, if it is set.</dd> 
<dt><b>-d</b> <i>pathname</i></dt> 
<dd>Installation prefix. Defaults to /usr.</dd> 
<dt><b>-F</b></dt> 
<dd>Stay in the foreground. Normally, <b>shibd</b> backgrounds itself after starting up.</dd> 
<dt><b>-f</b></dt> 
<dd>Force removal of listener socket.</dd> 
<dt><b>-h</b></dt> 
<dd>Prints out a brief summary of the shibboleth options.</dd> 
<dt><b>-p</b> <i>pathname</i></dt> 
<dd>Specifies the pathname to use to write out the shibboleth PID file.</dd> 
<dt><b>-w</b> <i>seconds</i></dt> 
<dd>Seconds to wait for the background <b>shibd</b> to start up before the foreground process returns. If not set, the default value is three seconds.</dd> 
<dt><b>-t</b></dt> 
<dd>Validates the general correctness of the configuration. Not all problems can be detected this way, but the chance of successful startup is high if the checking process does not log any errors.</dd> 
<dt><b>-v</b></dt> 
<dd>Prints out the version string.</dd> 
<dt><b>-x</b> <i>pathname</i></dt> 
<dd>Specifies the XML schema catalog to use. Defaults to <i>/usr/share/xml/shibboleth/catalog.xml</i>.</dd>
</dl> <h2>AUTHORS</h2>
<p>shibd is part of the Internet 2 Shibboleth project written by Scott Cantor &lt;cantor.2@osu.edu&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2005, 2006 Internet2/MACE</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of the Apache 2.0 License &lt;http://www.apache.org/licenses&gt;.</p>
