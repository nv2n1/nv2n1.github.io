---
title: "lvmpolld(8)"
name: "lvmpolld"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lvmpolld/"
description: "lvmpolld – LVM poll daemon"
---

<p>lvmpolld – LVM poll daemon</p> <h2>SYNOPSIS</h2>
<p>lvmpolld [-l|--log all|wire|debug] [-p|--pidfile pidfile_path] [-s|--socket socket_path] [-B|--binary lvm_binary_path] [-t|--timeout timeout_value] [-f|--foreground] [-h|--help] [-V|--version]</p><p>lvmpolld [--dump]</p><h2>DESCRIPTION</h2>
<p>lvmpolld is polling daemon for LVM. The daemon receives requests for polling of already initialised operations originating in LVM2 command line tool. The requests for polling originate in the <b>lvconvert</b>, <b>pvmove</b>, <b>lvchange</b> or <b>vgchange</b> LVM2 commands.</p>
<p>The purpose of lvmpolld is to reduce the number of spawned background processes per otherwise unique polling operation. There should be only one. It also eliminates the possibility of unsolicited termination of background process by external factors.</p>
<p>lvmpolld is used by LVM only if it is enabled in <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5) by specifying the <b>global/use_lvmpolld</b> setting. If this is not defined in the LVM configuration explicitly then default setting is used instead (see the output of <b>lvmconfig --type default global/use_lvmpolld</b> command).</p> <h2>OPTIONS</h2>
<p>To run the daemon in a test environment both the pidfile_path and the socket_path should be changed from the defaults.</p>
<dl> 
<dt><b>-f</b>|<b>--foreground</b></dt> 
<dd>Don't fork, but run in the foreground.</dd> 
<dt><b>-h</b>|<b>--help</b></dt> 
<dd>Show help information.</dd> 
<dt><b>-l</b>|<b>--log</b> <b>all</b>|<b>wire</b>|<b>debug</b></dt> 
<dd>Select the type of log messages to generate. Messages are logged by syslog. Additionally, when <b>-f</b> is given they are also sent to standard error. There are two classes of messages: wire and debug. Selecting '<b>all</b>' supplies both and is equivalent to a comma-separated list <b>-l wire,debug</b>.</dd> 
<dt><b>-p</b>|<b>--pidfile</b> <b><i>pidfile_path</i></b></dt> 
<dd>Path to the pidfile. This overrides both the built-in default (<i>/run/lvmpolld.pid</i>) and the environment variable <b>LVM_LVMPOLLD_PIDFILE</b>. This file is used to prevent more than one instance of the daemon running simultaneously.</dd> 
<dt><b>-s</b>|<b>--socket</b> <b><i>socket_path</i></b></dt> 
<dd>Path to the socket file. This overrides both the built-in default (<i>/run/lvm/lvmpolld.socket</i>) and the environment variable <b>LVM_LVMPOLLD_SOCKET</b>.</dd> 
<dt><b>-t</b>|<b>--timeout</b> <b><i>timeout_value</i></b></dt> 
<dd>The daemon may shutdown after being idle for the given time (in seconds). When the option is omitted or the value given is zero the daemon never shutdowns on idle.</dd> 
<dt><b>-B</b>|<b>--binary</b> <b><i>lvm_binary_path</i></b></dt> 
<dd>Optional path to alternative LVM binary (default: <i>/usr/bin/lvm</i>). Use for testing purposes only.</dd> 
<dt><b>-V</b>|<b>--version</b></dt> 
<dd>Display the version of lvmpolld daemon.</dd> 
<dt><b>--dump</b></dt> 
<dd>Contact the running lvmpolld daemon to obtain the complete state and print it out in a raw format.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>LVM_LVMPOLLD_PIDFILE</b></dt> 
<dd>Path for the pid file.</dd> 
<dt><b>LVM_LVMPOLLD_SOCKET</b></dt> 
<dd>Path for the socket file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5)</p>
