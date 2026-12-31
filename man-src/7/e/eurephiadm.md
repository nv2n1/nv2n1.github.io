---
title: "eurephiadm(7)"
name: "eurephiadm"
section: "7"
letter: "e"
url: "/docs/linux/man/7-eurephiadm/"
description: "eurephiadm – eurephia administration utility"
---

<p>eurephiadm – eurephia administration utility</p> <h2>SYNOPSIS</h2>
<pre><code>eurephiadm &lt;command&gt; [-h|--help] [-V|--version] [&lt;global options&gt;] [-l|--log &lt;filename&gt;] [-L|--log-level &lt;log level&gt;] [&lt;command arguments&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>eurephiadm</b> is a generic command line tool for administering and configuring the eurephia plug-in for OpenVPN.</p> <h2>COMMANDS</h2>
<p>Available commands in <b>eurephiadm</b></p>
<dl> 
<dt><b>help</b> [&lt;command&gt;]</dt> 
<dd>This help screen if no arguments are given. If a command is given, the help screen for that command is provided.</dd> 
<dt><b>logout</b></dt> 
<dd>Logout from an active eurephiadm session. Most of the operations in eurephiadm requires the user to authenticate him/herself. The session will then be active for a predefined amount of time, not requiring new authentications. The user will have to authenticate him/herself again if the session timesout or the <b>logout</b> command is used.</dd> 
<dt><b>users</b> [&lt;arguments&gt;]</dt> 
<dd>User management module. Lists, adds, removes, activates, deactivates and shows user account information for each eurephia user.</dd> 
<dt><b>lastlog</b></dt> 
<dd>Query the eurephia lastlog. This log contains information about OpenVPN session authenticated via eurephia.</dd> 
<dt><b>attempts</b> [&lt;arguments&gt;]</dt> 
<dd>Show or reset registered failed login attempts registrations.</dd> 
<dt><b>blacklist</b> [&lt;arguments&gt;]</dt> 
<dd>Show, add or delete blacklisted user accounts, certificates or IP addresses.</dd> 
<dt><b>certs</b> [&lt;arguments&gt;]</dt> 
<dd>SSL Certificate management for eurephia authentication.</dd> 
<dt><b>usercerts</b> [&lt;arguments&gt;]</dt> 
<dd>Manages the relations between eurephia user accounts and certificates. This combination is called a user access, and defines which access level the authenticated eurephia user will have to the network.</dd> 
<dt><b>fwprofiles</b> [&lt;arguments&gt;]</dt> 
<dd>Firewall profile management. Add, list or delete (iptables) profiles available for eurephia in the operating system. This feature is only available if eurephiadm was compiled with firewall support.</dd> 
<dt><b>adminaccess</b> [&lt;arguments&gt;]</dt> 
<dd>Manages eurephia user accesses to administration utilities like <b>eurephiadm</b>.</dd> 
<dt><b>show-config</b></dt> 
<dd>List all config settings set in the database and in the <b>~/.eurephia/eurephiadm.cfg</b> file.</dd> 
<dt><b>show-configfile</b></dt> 
<dd>Similar to the <b>show-config</b> command, but lists only the parsed settings in the <b>~/.eurephia/eurephiadm.cfg</b> file.</dd> 
<dt><b>config</b> [&lt;arguments&gt;]</dt> 
<dd>Add, delete or show eurephia configuration settings stored in the database.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.eurephia/eurephiadm.cfg</b></dt> 
<dd>Default configuration file which defines the database driver and the needed database parameters.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file is a simple key-value based text file, where keys and values are separated by an equal sign (&quot;=&quot;). All text coming after a hash (&quot;#&quot;) will be ignored and considered as comments. The variables eurephiadm uses are:</p>
<dl> 
<dt><b>database_driver</b></dt> 
<dd>Contains a full path to the database driver eurephiadm need to use.</dd> 
<dt><b>database_params</b></dt> 
<dd>All database arguments the database driver requires must be set here. See the man page for the corresponding database driver for more information about valid options.</dd> 
<dt><b>log</b></dt> 
<dd>Defines how to log. If a file name is given, logging will be sent to this log file. Other valid values are:</dd>
<dd><b>stderr:</b> or <b>stdout:</b> <br/> Logging will go directly to stderr or stdout</dd> 
 
<dd><b>syslog:[local0..local7 | daemon | authpriv]</b> <br/> Logging will be sent to syslog. The default syslog destination is daemon<b>.</b></dd></dl>
<dl> 
<dt><b>log_level</b></dt> 
<dd>Sets the log verbosity. Normally the values will be from 0 to 10, where 0 is as little logging as possible and 10 is very verbose. If eurephiadm or the database driver is compiled with debug logging, values up to 50 will be valid.</dd> 
<dt><b>username</b></dt> 
<dd><b>eurephiadm</b> will always be asking for a user name when logging into the administration application. By setting this variable, you will set a default user name eurephiadm will use when logging in and it will only ask for a password directly.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>EUREPHIA_DIR</b></dt> 
<dd>The <b>eurephiadm</b> utility looks for a configuration file by default in <b>~/.eurephia/eurephiadm.cfg</b>. This directory can be overridden by setting the <b>EUREPHIA_DIR</b> environment variable, and eurephiadm will use the <b>eurephiadm.cfg</b> file in this directory instead.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-eurephiadm-users/">eurephiadm-users</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm-lastlog/">eurephiadm-lastlog</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm-attempts/">eurephiadm-attempts</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm-blacklist/">eurephiadm-blacklist</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm-certs/">eurephiadm-certs</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm-usercerts/">eurephiadm-usercerts</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm-fwprofiles/">eurephiadm-fwprofiles</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm-adminaccess/">eurephiadm-adminaccess</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm-config/">eurephiadm-config</a></b>(7), <b><a href="/docs/linux/man/7-edb-sqlite/">edb-sqlite</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008-2012 David Sommerseth &lt;dazo@users.sourceforge.net&gt;</p>
