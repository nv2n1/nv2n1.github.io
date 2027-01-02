---
title: "dleyna-renderer-service.conf(5)"
name: "dleyna-renderer-service-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dleyna-renderer-service-conf/"
description: "dleyna-renderer-service.conf – Configuration file for dleyna-renderer-service"
---

<p>dleyna-renderer-service.conf - Configuration file for dleyna-renderer-service</p> <h2>SYNOPSIS</h2>
<ul> <li><b>/etc/dleyna-renderer-service.conf</b></li> <li><b>$XDG_CONFIG_HOME/dleyna-renderer-service.conf</b></li>
</ul><h2>DESCRIPTION</h2> <p>The <b>dleyna-renderer-service</b> program provides the <i>com.intel.dleyna-renderer</i> name on the session message bus. It is a service for discovering and manipulating DLNA Digial Media Renderers (or DMRs).</p><p>Users or administrators should never need to start this daemon as it will be automatically started by dbus-daemon whenever a process sends a D-Bus message to the <i>com.intel.dleyna-renderer</i> name on the session bus.</p>
<p>This file can be used to configure the behavior of the <b>dleyna-renderer-service</b> program</p>
<h2>FILE FORMAT</h2> <p>The configuration file format is the so-called key file (sort of ini-style) format. It consists of sections (or groups) of key-value Lines beginning with a '#' and blank lines are considered comments. Sections are started by a header line containing the section enclosed in '[' and ']', and ended implicitly by the start of the next section or the end of the file. Each key-value pair must be contained in a section.</p><h2>GENERAL SECTION</h2> <dl> 
<dt><b>connector-name=dbus</b></dt> 
<dd>The name of the inter-process communication method to be used. The only supported value is <i>dbus</i></dd> 
<dt><b>never-quit=false|true</b></dt> 
<dd>Whether the process should stay alive forever or quit when the last client disconnects. The default value is <i>false</i>.</dd> 
<dt><b>port</b></dt> 
<dd>Source port for Simple Service Discovery Protocol (or SSDP) messages. The default value is <i>0</i> which means that a random available port will be used.</dd> 
<dt><b>push-host-port</b></dt> 
<dd>Port for push host file server. The default value is <i>0</i> which means that a random available port will be used.</dd>
</dl>
<h2>LOG SECTION</h2> <dl> 
<dt><b>log-type=0|1|2</b></dt> 
<dd>The logging method to be used. Three technologies are supported. 0 for syslog, 1 for GLib, and 2 for file. The default value is <i>0</i>.</dd> 
<dt><b>log-level=0|1|2|...|8</b></dt> 
<dd>Comma-separated list of logging levels. The levels are 1 for critical, 2 for error, 3 for warning, 4 for message, 5 for info and 6 for debug. 0 excludes all levels, 7 is a combination of critical, error and info, and 8 includes all levels. <p>The default value is <i>7</i>.</p> </dd>
</dl>
<h2>NETF SECTION</h2> <dl> 
<dt><b>netf-enabled=true|false</b></dt> 
<dd>Whether network filtering should be enabled or not. The default values is <i>false</i>.</dd> 
<dt><b>netf-list</b></dt> 
<dd>Comma-separated list of interface names, service set identifiers (or SSIDs), and Internet Protocol (or IP) addresses. If network filtering is requested but the list is empty, then filtering remains disabled. <p>The list is empty by default.</p> </dd>
</dl>
<h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the upstream bug tracker at &lt;https://gitlab.gnome.org/World/dLeyna/issues&gt;</p> <h2>SEE ALSO</h2> <p>dleyna-renderer-service(1)</p>
