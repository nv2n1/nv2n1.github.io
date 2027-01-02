---
title: "bumblebeed(8)"
name: "bumblebeed"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bumblebeed/"
description: "bumblebeed – bumblebee daemon"
---

<p>bumblebeed – bumblebee daemon</p> <h2>SYNOPSIS</h2>
<pre><code>bumblebeed [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Daemon for controlling the discrete nVidia video card on Optimus systems.</p>
<dl> 
<dt><b>-D</b>, <b>--daemon</b></dt> 
<dd>run daemonized (backgrounded). Implies <b>--use-syslog</b></dd> 
<dt><b>-x</b>, <b>--xconf</b> FILE</dt> 
<dd>xorg.conf file to use</dd> 
<dt><b>--xconfdir</b> DIR</dt> 
<dd>xorg.conf.d directory to use</dd> 
<dt><b>-g</b>, <b>--group</b> GROUP</dt> 
<dd>allow GROUP to communicate with the daemon</dd> 
<dt><b>--driver</b> DRIVER</dt> 
<dd>the driver to use for the nvidia card. Valid values are nouveau and nvidia. This option also effects the driver section that will be used from the configuration file</dd> 
<dt><b>-m</b>, <b>--module-path</b> PATH</dt> 
<dd>ModulePath to use for Xorg (only useful for nvidia)</dd> 
<dt><b>-k</b>, <b>--driver-module</b> NAME</dt> 
<dd>Name of kernel module to be loaded if different from the driver</dd> 
<dt><b>--pm-method</b> METHOD</dt> 
<dd>method to use for disabling the discrete video card, valid values are auto, bbswitch, switcheroo and none. auto selects a sensible method, bbswitch (kernel module) is available for nvidia and nouveau drivers, switcheroo (vga_switcheroo) is usually for nouveau and radeon drivers and none disables PM completely</dd> 
<dt><b>--pidfile</b> FILE</dt> 
<dd>file in which the process ID is written. An empty value disables cretion of a pidfile. Note that the file must not already exist</dd> 
<dt><b>--use-syslog</b></dt> 
<dd>redirect all messages to syslog</dd> 
<dt><b>-q</b>, <b>--quiet</b>, <b>--silent</b></dt> 
<dd>suppresses all logging messages</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the verbosity level of log messages. It can be specified up to two times (or five if <b>--quiet</b> is used)</dd> 
<dt><b>--debug</b></dt> 
<dd>show all logging messages by setting the verbosity level to the maximum</dd> 
<dt><b>-C</b>, <b>--config</b> FILE</dt> 
<dd>retrieve settings for Bumblebee from FILE</dd> 
<dt><b>-d</b>, <b>--display</b> VDISPLAY</dt> 
<dd>start the Bumblebee X server on VDISPLAY. Do not confuse this option with the DISPLAY environment variable</dd> 
<dt><b>-l</b>, <b>--ldpath</b> PATH</dt> 
<dd>libraries like nvidia_drv.so are searched in PATH (useful for the nvidia driver)</dd> 
<dt><b>-s</b>, <b>--socket</b> FILENAME</dt> 
<dd>use FILENAME for communication with the daemon</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs on &lt;http://Bumblebee-Project.org/issues&gt; <br/> Bumblebee homepage: &lt;http://Bumblebee-Project.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011 The Bumblebee Project License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
