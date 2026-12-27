---
title: "privoxy(8)"
name: "privoxy"
section: "8"
letter: "p"
url: "/docs/linux/man/8-privoxy/"
description: "privoxy – Privacy Enhancing Proxy"
---

<p>privoxy – Privacy Enhancing Proxy</p> <h2>SYNOPSIS</h2>
<pre><code>privoxy [--chroot ] [--config-test ] [--help ] [--no-daemon ] [--pidfile pidfile ] [--pre-chroot-nslookup hostname ] [--user user[.group] ] [--version ] [configfile ]</code></pre><h2>OPTIONS</h2>
<p><b>Privoxy</b> may be invoked with the following command line options:</p>
<dl> 
<dt><b>--chroot</b></dt> 
<dd>Before changing to the user ID given in the --user option, chroot to that user's home directory, i.e. make the kernel pretend to the <b>Privoxy</b> process that the directory tree starts there. If set up carefully, this can limit the impact of possible vulnerabilities in <b>Privoxy</b> to the files contained in that hierarchy.</dd> 
<dt><b>--config-test</b></dt> 
<dd>Exit after loading the configuration files before binding to the listen address. The exit code signals whether or not the configuration files have been successfully loaded. <p>If the exit code is 1, at least one of the configuration files is invalid, if it is 0, all the configuration files have been successfully loaded (but may still contain errors that can currently only be detected at run time).</p> <p>This option doesn't affect the log setting, combination with &quot;--no-daemon&quot; is recommended if a configured log file shouldn't be used.</p> </dd> 
<dt><b>--help</b></dt> 
<dd>Print brief usage info and exit.</dd> 
<dt><b>--no-daemon</b></dt> 
<dd>Don't become a daemon, i.e. don't fork and become process group leader, don't detach from controlling tty, and do all logging there.</dd> 
<dt><b>--pidfile </b><i>pidfile</i><b></b></dt> 
<dd>On startup, write the process ID to <i>pidfile</i>. Delete the <i>pidfile</i> on exit. Failure to create or delete the <i>pidfile</i> is non-fatal. If no <b>--pidfile</b> option is given, no PID file will be used.</dd> 
<dt><b>--pre-chroot-nslookup </b><i>hostname</i><b></b></dt> 
<dd>Initialize the resolver library using <i>hostname</i> before chroot'ing. On some systems this reduces the number of files that must be copied into the chroot tree.</dd> 
<dt><b>--user </b><i>user[.group]</i><b></b></dt> 
<dd>After (optionally) writing the PID file, assume the user ID of <i>user</i> and the GID of <i>group</i>, or, if the optional <i>group</i> was not given, the default group of <i>user</i>. Exit if the privileges are not sufficient to do so.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version info and exit.</dd>
</dl>
<p>If the <i>configfile</i> is not specified on the command line, <b>Privoxy</b> will look for a file named <i>config</i> in the current directory. If no <i>configfile</i> is found, <b>Privoxy</b> will fail to start.</p> <h2>DESCRIPTION</h2>
<p>Privoxy is a non-caching web proxy with advanced filtering capabilities for enhancing privacy, modifying web page data and HTTP headers, controlling access, and removing ads and other obnoxious Internet junk. Privoxy has a flexible configuration and can be customized to suit individual needs and tastes. It has application for both stand-alone systems and multi-user networks.</p>
<p>Privoxy is Free Software and licensed under the GNU GPLv2 or later.</p>
<p>Privoxy is an associated project of Software in the Public Interest (SPI).</p>
<p>Helping hands and donations are welcome:</p>
<dl> 
<dt>•</dt> 
<dd>https://www.privoxy.org/participate</dd> 
<dt>•</dt> 
<dd>https://www.privoxy.org/donate</dd>
</dl> <h2>INSTALLATION AND USAGE</h2>
<p>Browsers can either be individually configured to use <b>Privoxy</b> as a HTTP proxy (recommended), or <b>Privoxy</b> can be combined with a packet filter to build an intercepting proxy (see <i>config</i>). The default setting is for localhost, on port 8118 (configurable in the main config file). To set the HTTP proxy in Firefox, go through: <b>Tools</b>; <b>Options</b>; <b>General</b>; <b>Connection Settings</b>; <b>Manual Proxy Configuration</b>.</p>
<p>For Internet Explorer, go through: <b>Tools</b>; <b>Internet Properties</b>; <b>Connections</b>; <b>LAN Settings</b>.</p>
<p>The Secure (SSL) Proxy should also be set to the same values, otherwise https: URLs will not be proxied. Note: <b>Privoxy</b> can only proxy HTTP and HTTPS traffic. Do not try it with FTP or other protocols. HTTPS presents some limitations, and not all features will work with HTTPS connections.</p>
<p>For other browsers, check the documentation.</p> <h2>CONFIGURATION</h2>
<p><b>Privoxy</b> can be configured with the various configuration files. The default configuration files are: <i>config</i>, <i>default.filter</i>, <i>default.action</i> and <i>default.action</i>. <i>user.action</i> should be used for locally defined exceptions to the default rules in <i>match-all.action</i> and <i>default.action</i>, and <i>user.filter</i> for locally defined filters. These are well commented. On Unix and Unix-like systems, these are located in <i>/etc/privoxy/</i> by default.</p>
<p><b>Privoxy</b> uses the concept of <b>actions</b> in order to manipulate the data stream between the browser and remote sites. There are various actions available with specific functions for such things as blocking web sites, managing cookies, etc. These actions can be invoked individually or combined, and used against individual URLs, or groups of URLs that can be defined using wildcards and regular expressions. The result is that the user has greatly enhanced control and freedom.</p>
<p>The actions list (ad blocks, etc) can also be configured with your web browser at http://config.privoxy.org/ (assuming the configuration allows it). <b>Privoxy's</b> configuration parameters can also be viewed at the same page. In addition, <b>Privoxy</b> can be toggled on/off. This is an internal page, and does not require Internet access.</p>
<p>See the <i>User Manual</i> for a detailed explanation of installation, general usage, all configuration options, new features and notes on upgrading.</p> <h2>FILES</h2>
<pre> <i>/usr/sbin/privoxy</i>
 <i>/etc/privoxy/config</i>
 <i>/etc/privoxy/match-all.action</i>
 <i>/etc/privoxy/default.action</i>
 <i>/etc/privoxy/user.action</i>
 <i>/etc/privoxy/default.filter</i>
 <i>/etc/privoxy/user.filter</i>
 <i>/etc/privoxy/trust</i>
 <i>/etc/privoxy/templates/*</i>
 <i>/var/log/privoxy/logfile</i></pre>
<p>Various other files should be included, but may vary depending on platform and build configuration. Additional documentation should be included in the local documentation directory.</p> <h2>SIGNALS</h2>
<p><b>Privoxy</b> terminates on the <b>SIGINT</b> and <b>SIGTERM</b> signals. Log rotation scripts may cause a re-opening of the logfile by sending a <b>SIGHUP</b> to <b>Privoxy</b>. Note that unlike other daemons, <b>Privoxy</b> does not need to be made aware of config file changes by <b>SIGHUP</b> -- it will detect them automatically. Signals other than the ones listed above aren't explicitly handled and result in the default action defined by the operating system.</p> <h2>NOTES</h2>
<p>Please see the <i>User Manual</i> on how to contact the developers, for feature requests, reporting problems, and other questions.</p> <h2>SEE ALSO</h2>
<p>Other references and sites of interest to <b>Privoxy</b> users:</p>
<p>https://www.privoxy.org/, the <b>Privoxy</b> Home page.</p>
<p>https://www.privoxy.org/faq/, the <b>Privoxy</b> FAQ.</p>
<p>https://www.privoxy.org/developer-manual/, the <b>Privoxy</b> developer manual.</p>
<p>https://sourceforge.net/projects/ijbswa/, the Project Page for <b>Privoxy</b> on SourceForge.</p>
<p>http://config.privoxy.org/, the web-based user interface. <b>Privoxy</b> must be running for this to work. Shortcut: http://p.p/</p>
<p>https://sourceforge.net/p/ijbswa/actionsfile-feedback/, to submit ``misses'' and other configuration related suggestions to the developers.</p> <h2>DEVELOPMENT TEAM</h2>
<pre> Fabian Keil, lead developer
 David Schmidt
 Lee Rian
 Roland Rosenfeld
 Ian Silvester</pre> <h2>COPYRIGHT AND LICENSE</h2> <h3>COPYRIGHT</h3>
<p>Copyright (C) 2001-2026 by Privoxy Developers &lt;privoxy-devel@lists.privoxy.org&gt;</p>
<p>Some source code is based on code Copyright (C) 1997 by Anonymous Coders and Junkbusters, Inc.</p> <h3>LICENSE</h3>
<p><b>Privoxy</b> is free software; you can redistribute and/or modify its source code under the terms of the <i>GNU General Public License</i> as published by the Free Software Foundation, either version 2 of the license, or (at your option) any later version.</p>
<p>The same is true for <b>Privoxy</b> binaries unless they are linked with a mbed TLS or OpenSSL version that is licensed under the Apache 2.0 license or against a wolfSSL version that is licensed under the GPL 3 in which case you can redistribute and/or modify the <b>Privoxy</b> binaries under the terms of the <i>GNU General Public License</i> as published by the Free Software Foundation, either version 3 of the license, or (at your option) any later version.</p>
<p><b>Privoxy</b> is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the <i>license</i> for details.</p>
