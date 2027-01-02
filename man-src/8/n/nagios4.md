---
title: "nagios4(8)"
name: "nagios4"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nagios4/"
description: "nagios4 – network/systems status monitoring daemon"
---

<p>nagios4 – network/systems status monitoring daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>nagios4 [-h] [-v] [-s] [-d] &lt;main_config_file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>nagios4</b> is a daemon program that monitors the status of various network accessible systems, devices, and more. For more information, please consult the online documentation available at http://www.nagios.org, or on your nagios server's web page.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>main_config_file</dt> 
<dd>The main configuration file. On debian systems this defaults to /etc/nagios4/nagios.cfg</dd> 
<dt><b>-h</b></dt> 
<dd>A helpful usage message</dd> 
<dt><b>-v</b></dt> 
<dd>Reads all data in the configuration files and performs a basic verification/sanity check. Always make sure you verify your config data before (re)starting Nagios.</dd> 
<dt><b>-s</b></dt> 
<dd>Shows projected/recommended check scheduling information based on the current data in the configuration files.</dd> 
<dt><b>-d</b></dt> 
<dd>Starts Nagios in daemon mode (instead of as a foreground process).  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/nagios4</dt> 
<dd>Default configuration directory for nagios4  </dd>
</dl> <h2>AUTHOR</h2>
<p>nagios4 is written and maintained by Ethan Galstad &lt;nagios@nagios.org&gt;. This manual page was written by sean finney &lt;seanius@debian.org&gt; for the Debian GNU/Linux operating system (but it may be freely used, modified, and redistributed by others).</p>
