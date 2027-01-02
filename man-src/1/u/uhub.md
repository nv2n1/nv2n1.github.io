---
title: "uhub(1)"
name: "uhub"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uhub/"
description: "uhub – a high performance ADC peer-to-peer hub"
---

<p>uhub – a high performance ADC peer-to-peer hub</p> <h2>SYNOPSIS</h2>
<pre><code>uhub [options]</code></pre><h2>DESCRIPTION</h2>
<p>uhub is a high performance peer-to-peer hub for the ADC network. Its low memory footprint allows it to handle several thousand users on high-end servers, or a small private hub on embedded hardware.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose mode, add more -v's for higher verbosity.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode, if quiet mode is enabled no output or logs are made.</dd> 
<dt><b>-f</b></dt> 
<dd>Fork uhub to background in order to run it as a daemon.</dd> 
<dt><b>-l</b><i> logfile</i></dt> 
<dd>Log messages to the given logfile (default: stderr)</dd> 
<dt><b>-L</b></dt> 
<dd>Log messages to syslog.</dd> 
<dt><b>-c</b><i> config</i></dt> 
<dd>Specify configuration file (default: /etc/uhub/uhub.conf)</dd> 
<dt><b>-C</b></dt> 
<dd>Check configuration files and return. Will print either</dd> 
<dt><b>-s</b></dt> 
<dd>Show all configuration parameters. In a format that is compatible with the configuration files.</dd> 
<dt><b>-S</b></dt> 
<dd>Show all non-default configuration parameters.</dd> 
<dt><b>-h</b></dt> 
<dd>Show the help message.</dd> 
<dt><b>-u</b><i> user</i></dt> 
<dd>Drop privileges and run as the given user.</dd> 
<dt><b>-g</b><i> group</i></dt> 
<dd>Drop privileges and run with the given group permissions.</dd> 
<dt><b>-V</b></dt> 
<dd>Show the version number</dd>
</dl> <h2>EXAMPLES</h2>
<p>To run uhub as a daemon, and log to a file:</p>
<dl> 
<dt><b>uhub -f -l /var/log/uhub/uhub.log</b></dt> 

</dl> <h2>AUTHOR</h2>
<p>This program was written by Jan Vidar Krey &lt;janvidar@extatic.org&gt;</p> <h2>BUG REPORTS</h2>
<p>If you find a bug in uhub please report it to <b>https://github.com/janvidar/uhub/issues</b></p>
