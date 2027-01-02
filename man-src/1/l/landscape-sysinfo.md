---
title: "landscape-sysinfo(1)"
name: "landscape-sysinfo"
section: "1"
letter: "l"
url: "/docs/linux/man/1-landscape-sysinfo/"
description: "landscape-sysinfo – Display a summary of the current system status"
---

<p><b>landscape-sysinfo </b>- Display a summary of the current system status <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>landscape-sysinfo [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>landscape-sysinfo</b> is a utility that displays information about the computer it is run on. This information is displayed upon login for console users (ssh and terminal login supported) and can also be seen at anytime by just calling <b>landscape-sysinfo</b> from the command line.</p>
<p>The output of <b>landscape-sysinfo</b> can be controlled by enabling or disabling its plugins. See below how to do that.</p>
<p>If the system load is higher than the number of cores, as determined by the count of processor lines in /proc/cpuinfo, then <b>landscape-sysinfo</b> will not run at login time. This is to prevent it from potentially making a bad situation worse by interfering with what could be an administrator logging in to try to fix the problem causing the high load.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>--version</b></b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>show this help message and exit <b>-c</b> FILE, <b>--config</b>=FILE Use config from this file (any command line <i>options</i> override settings from the file) (default: '/etc/landscape/client.conf'). <b>-d</b> PATH, <b>--data-path</b>=PATH The directory to store data files in (default: '/var/lib/landscape/client/'). <b>--sysinfo-plugins</b>=PLUGIN_LIST Comma-delimited list of sysinfo plugins to use. <b>--exclude-sysinfo-plugins</b>=PLUGIN_LIST Comma-delimited list of sysinfo plugins to NOT use. This always take precedence over plugins to include.</dd>
</dl>
<p>Available plugins: Load, Disk, Memory, Temperature, Processes, LoggedInUsers, Network</p>
<p>Default plugins: Load, Disk, Memory, Temperature, Processes, LoggedInUsers, Network</p> <h2>CONFIGURATION FILE</h2>
<p>Any of the long command-line <i>options</i> can be used as a configuration directive in that configuration file, under the section [sysinfo], by replacing the hyphen (-) with an underscore (_).</p>
<p>For example, to disable the Network and Temperature plugins without having to use the command line option, the following can be added to /etc/landscape/client.conf:</p>

<pre>    [sysinfo]
    exclude_sysinfo_plugins = Temperature, Network
</pre> <h2>EXAMPLES</h2>
<p>This is the default configuration with all plugins enabled:</p>

<pre>    $ landscape-sysinfo
      System load:    0.66               Processes:             242
      Usage of /home: 72.0% of 27.50GB   Users logged in:       1
      Memory usage:   31%                IP address for wlan0:  10.0.1.6
      Swap usage:     0%                 IP address for virbr0: 192.168.122.1
      Temperature:    47 C
      =&gt; There is 1 zombie process.
</pre><p>If you want to disable the temperature and Network plugins, you could run it like this:</p>
<pre>    $ landscape-sysinfo --exclude-sysinfo-plugins=Temperature,Network
      System load: 0.3               Memory usage: 12%   Processes:       88
      Usage of /:  14.0% of 9.52GB   Swap usage:   0%    Users logged in: 1
      =&gt; There is 1 zombie process.
</pre> <h2>FILES</h2>
<p>/etc/landscape/client.conf Configuration file</p>
<p>/var/log/landscape/sysinfo.log Log file for when the tool is run as root. This file will usually be empty, unless something wrong happened. In that case, it will have more information about the problem. When a regular non-root user runs the tool, the log file is ~/.landscape/sysinfo.log.</p> <h2>SEE ALSO</h2>
<p><b>landscape-client</b>(1) <b><a href="/docs/linux/man/5-update-motd/">update-motd</a></b>(5)</p>
