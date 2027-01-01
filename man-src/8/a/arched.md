---
title: "arched(8)"
name: "arched"
section: "8"
letter: "a"
url: "/docs/linux/man/8-arched/"
description: "arched – ARC Hosting Environment Daemon"
---

<p>arched – ARC Hosting Environment Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>arched [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>arched is the ARC Hosting Environment Daemon and is responsible for...</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--foreground</b></dt> 
<dd>run daemon in foreground</dd> 
<dt><b>-w</b>, <b>--watchdog</b></dt> 
<dd>enables watchdog which restarts stuck and failed arched (it works only in background mode)</dd> 
<dt><b>-c</b>, <b>--xml-config</b></dt> 
<dd>full path of XML config file</dd> 
<dt><b>-i</b>, <b>--ini-config</b></dt> 
<dd>full path of INI config file</dd> 
<dt><b>-d</b>, <b>--config-dump</b></dt> 
<dd>dump XML config generated from INI one</dd> 
<dt><b>-p</b>, <b>--pid-file</b></dt> 
<dd>full path of pid file</dd> 
<dt><b>-u</b>, <b>--user</b></dt> 
<dd>user name to switch after starting</dd> 
<dt><b>-g</b>, <b>--group</b></dt> 
<dd>group name to switch after starting</dd> 
<dt><b>-s</b>, <b>--schema</b></dt> 
<dd>full path of XML schema file to be used for validating configuration</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-a</b>, <b>--install</b></dt> 
<dd>install windows service (only works on windows)</dd> 
<dt><b>-r</b>, <b>--uninstall</b></dt> 
<dd>uninstall windows service (only works on windows)</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to http://bugzilla.nordugrid.org/</p>
 <h2>COPYRIGHT</h2>
<p>APACHE LICENSE Version 2.0</p>
 <h2>FILES</h2>
<p><b>/etc/arc.conf</b></p>
 <h2>AUTHOR</h2>
<p>Aleksandr Konstantinov &lt;aleks@fys.uio.no&gt;</p>
