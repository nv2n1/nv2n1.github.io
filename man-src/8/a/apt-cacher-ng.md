---
title: "apt-cacher-ng(8)"
name: "apt-cacher-ng"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apt-cacher-ng/"
description: "apt-cacher-ng – caching proxy for software package downloads"
---

<p><b>apt-cacher-ng</b> - caching proxy for software package downloads</p> <h2>SYNOPSIS</h2>
<pre><code>apt-cacher-ng [-c confdir] [-h] [optname=optvalue ...]</code></pre><h2>DESCRIPTION</h2>
<p>Apt-Cacher NG is a caching proxy for software packages which are downloaded by Unix/Linux system distribution mechanisms from mirror servers accessible via HTTP.</p> <h2>OPTIONS</h2>
<p>The command-line options supported by <b>apt-cacher-ng</b> are:</p>
<dl> 
<dt><b>-c</b> <i>confdir</i></dt> 
<dd>Scan the specified configuration directory and interpret configuration files found there.</dd> 
<dt><b>-h</b></dt> 
<dd>Short option summary</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore some non-critical configuration errors on startup. Regular operation with this switch is not recommended.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable additional verbosity in log output.</dd> 
<dt><b>-e</b></dt> 
<dd>Invoke expiration task immediately after startup. This option exists for legacy compatibility and can be dangerous to use due to filesystem permission issues (i.e. danger to cause them). Using acngtool to control such operations instead is advisable.</dd> 
<dt><i>varname=varopt</i></dt> 
<dd>The options from the configuration can be passed on the command line as key=value pairs.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Apt-Cacher NG is configured by a multi-config directory, i.e. the configuration is split into many configuration files having names with suffix <i>.conf</i> and stored in a single directory. Variables can override previously configured settings from other files, sometimes those settings are merged (depending on the variable).</p>
<p>The configuration directory is typically <i>/etc/apt-cacher-ng</i> but it can be adjusted with the -c option (see systemd service file for details or wherever the init system starts the daemon).</p>
<p>On Debian systems, there are at least three files installed by default: acng.conf (containing documented examples), security.conf (containing sensible data and only readable for special users) and zz_debconf.conf (containing popular settings which are set by the Debian Configuration mechanism).</p> <h2>SIGNALS</h2>
<p>Only few signals are handled in non-default ways.</p>
<p><b>SIGUSR1</b> closes and reopens log files.</p>
<p><b>SIGTERM</b> and <b>SIGINT</b> close log files and stop the daemon.</p> <h2>MORE INFORMATION</h2>
<p>For more information on Apt-Cacher NG, read the User Manual which can be found either in the doc/pdf directory of the software source package or installed in the documentation directory of apt-cacher-ng by your distribution.</p>
