---
title: "ipwatchd(8)"
name: "ipwatchd"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipwatchd/"
description: "ipwatchd – IP conflict detection tool for Linux"
---

<p>ipwatchd – IP conflict detection tool for Linux</p> <h2>SYNOPSIS</h2>
<pre><code>ipwatchd --config config_file [--debug] [--test]
ipwatchd --version
ipwatchd --help</code></pre><h2>DESCRIPTION</h2>
<p>IPwatchD is a simple daemon that analyses all incoming ARP packets in order to detect IP conflicts.</p>
<p>Default configuration file uses &quot;automatic configuration mode&quot; with &quot;passive protection mode&quot; and it should be the best option for most systems.</p>
<p>Configuration mode applies to the daemon instance and it specifies how the list of network interfaces that should be monitored will be obtained. In <b>automatic</b> configuration mode IPwatchD detects all network interfaces automatically and sets passive protection mode for them. In <b>manual</b> configuration mode it is up to the system administrator to specify list of interfaces and protection modes in configuration file.</p>
<p>Protection mode specifies the action that will be performed when IP conflict is detected. In <b>active</b> protection mode IPwatchD protects your host before IP takeover by answering gratuitous ARP requests received from conflicting system. In <b>passive</b> protection mode it just records information about IP conflict through standard syslog interface.</p>
<p>IPwatchD also supports execution of user defined scripts. See <b>ipwatchd.conf</b>(5) and <b>ipwatchd-script</b>(1) for more details.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-c --config</b></dt> 
<dd>Specifies path to configuration file.</dd> 
<dt><b>-d --debug</b></dt> 
<dd>Enables debug mode. Debug information are recorded through syslog with &quot;daemon&quot; facility and &quot;debug&quot; priority.</dd> 
<dt><b>-t --test</b></dt> 
<dd>Enables testing mode that is useful only for debugging. In this mode every received ARP packet is considered to be conflicting.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Prints program version to standard output.</dd> 
<dt><b>-h --help</b></dt> 
<dd>Prints short help information to standard output.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>See <b>ipwatchd.conf</b>(5) for more details.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jaroslav Imrich &lt;jariq@jariq.sk&gt;</p> <h2>SEE ALSO</h2>
<p><b>ipwatchd.conf</b>(5), <b>ipwatchd-script</b>(1)</p>
