---
title: "connman(8)"
name: "connman"
section: "8"
letter: "c"
url: "/docs/linux/man/8-connman/"
description: "ConnMan – network management daemon"
---

<p>ConnMan – network management daemon</p> <h2>SYNOPSIS</h2>
<p>connmand [--version|--help]</p><p>connmand [-c file] [-d [file[,...]]] [-i interface[,...]] [-I interface[,...]] [-W driver[,...]] [-p plugin[,...]] [-P plugin[,...]] [-n] [-r]</p><h2>DESCRIPTION</h2>
<p>The <i>ConnMan</i> provides a daemon for managing internet connections within devices running the Linux operating system. The Connection Manager is designed to be slim and to use as few resources as possible. It is a fully modular system that can be extended, through plug-ins, to support all kinds of wired or wireless technologies. Also, configuration methods, like DHCP and domain name resolving, are implemented using plug-ins. The plug-in approach allows for easy adaption and modification for various use cases.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the ConnMan software version and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print ConnMan's available options and exit.</dd> 
<dt><b>-c </b><i>file, <b>--config=</b></i><b><b></b><i>file</i></b></dt> 
<dd>Specify configuration file to set up various settings for ConnMan. If not specified, the default value of <i>/etc/connman/main.conf</i> is used. See <b><a href="/docs/linux/man/5-connman-conf/">connman.conf</a></b>(5) for more information on configuration file. The use of config file is optional and sane default values are used if config file is missing.</dd> 
<dt><b>-d </b>[<b><i>file</i></b><i>[,...]], </i><b><i>--debug</i></b><i>[=</i><b><i></i><i>file</i></b><i>[,...]]</i></dt> 
<dd>Sets how much information ConnMan sends to the log destination (usually syslog's &quot;daemon&quot; facility). If the file options are omitted, then debugging information from all the source files are printed. If file options are present, then only debug prints from that source file are printed. Example:</dd>
</dl>
<p> <br/> connmand --debug=src/service.c,plugins/wifi.c</p>
<dl> 
<dt><b>-i <i>interface</i></b><i></i>[,...], <b>--device=</b><i>interface</i><b><i></i>[,...]</b></dt> 
<dd>Only manage these network interfaces. By default all network interfaces are managed.</dd> 
<dt><b>-I <i>interface</i></b><i></i>[,...], <b>--nodevice=</b><i>interface</i><b><i></i>[,...]</b></dt> 
<dd>Never manage these network interfaces. The option can be a pattern containing &quot;*&quot; and &quot;?&quot; characters.</dd> 
<dt><b>-p </b><i>plugin</i><b>[,...], <b>--plugin=</b></b><i><b>plugin</b></i><b><b></b>[,...]</b></dt> 
<dd>Load these plugins only. The option can be a pattern containing &quot;*&quot; and &quot;?&quot; characters.</dd> 
<dt><b>-P </b><i>plugin</i><b>[,...], <b>--noplugin=</b></b><i><b>plugin</b></i><b><b></b>[,...]</b></dt> 
<dd>Never load these plugins. The option can be a pattern containing &quot;*&quot; and &quot;?&quot; characters.</dd> 
<dt><b>-W </b><i>driver</i><b>[,...], <b>--wifi=</b></b><i><b>driver</b></i><b><b></b>[,...]</b></dt> 
<dd>Wifi driver that WiFi/Supplicant should use. If this flag is omitted, then the value &quot;nl80211,wext&quot; is used by default.</dd> 
<dt><b>-n</b>, <b>--nobacktrace</b></dt> 
<dd>Don't print out backtrace information.</dd> 
<dt><b>-n</b>, <b>--nodaemon</b></dt> 
<dd>Do not daemonize. This is useful for debugging, and directs log output to the controlling terminal in addition to syslog.</dd> 
<dt><b>-r</b>, <b>--nodnsproxy</b></dt> 
<dd>Do not act as a DNS proxy or support external DNS resolving. Depending on how ConnMan is compiled, it will by default direct all DNS traffic to itself by setting nameserver to 127.0.0.1 in <b><a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a></b>(5) file or leave DNS management to an external entity, such as systemd-resolved. If this is not desired and you want that all programs call directly some DNS server, then you can use the <b>--nodnsproxy</b> option. ConnMan then figures out the DNS server and search domain on startup and sets them in <b><a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a></b>(5). If this option is used, then ConnMan is not able to cache the DNS queries because the DNS traffic is not going through ConnMan and that can cause some extra network traffic.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>connmanctl</b>(1),<b> connman.conf</b>(5),<b> connman-service.config</b>(5),<b></b><b> connman-vpn</b>(8)</p>
