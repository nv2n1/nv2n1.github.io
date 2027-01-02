---
title: "mactelnet(1)"
name: "mactelnet"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mactelnet/"
description: "mactelnet – A tool for telneting via MAC addresses"
---

<p>mactelnet – A tool for telneting via MAC addresses</p> <h2>SYNOPSIS</h2>
<pre><code>mactelnet [options] &lt;MAC-Address|hostname&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This tool enables you to telnet other RouterOS or MAC-Telnetd enabled devices. You can connect to either a hostname or a MAC address. If specified, the hostname (identity) will be looked up via MNDP discovery.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax. A summary of options is included below.</p>
<dl> 
<dt><b>-l</b></dt> 
<dd>This will discover RouterOS or MAC-Telnetd enabled devices. It will list the MAC-address software version, and uptime of every device or machine it discovers. To exit the discovery, use <b>Control + C</b></dd> 
<dt><b>-n</b></dt> 
<dd>Do not use broadcast packets. A tad less insecure but requires root privileges. This means that ethernet packets will have the specified mac-address as the packet destination, instead of using the ethernet broadcast address.</dd> 
<dt><b>-t</b></dt> 
<dd>Amount of seconds to wait for a response on each interface. If you have several network interfaces, this is the timeout value per interface.</dd> 
<dt><b>-u</b></dt> 
<dd>Specify username. Without this option, you will need to enter the username in a interactive prompt.</dd> 
<dt><b>-p</b></dt> 
<dd>Specify password. Without this option, you will need to enter the password in a interactive prompt.</dd> 
<dt><b>-a</b></dt> 
<dd>Specify the path of the autologin configuration file. The default path for this file is ~/.mactelnet. The format for this file is standard INI file layout.</dd> 
<dt><b>-A</b></dt> 
<dd>Do not use the autologin configuration file. Interactively ask for username and password.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode.</dd> 
<dt><b>-o</b></dt> 
<dd>Do not send client public key during the authentication phase. It will force the old MD5 (pre 6.43) algorithm to be used.</dd> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mndp</b>(1), <b>mactelnetd</b>(8), <b>macping</b>(1).</p> <h2>AUTHOR</h2>
<p>mactelnet was written by Håkon Nessjøen &lt;haakon.nessjoen@gmail.com&gt;.</p>
<p>This manual page was written by Håkon Nessjøen &lt;haakon.nessjoen@gmail.com&gt;, for the Debian project (and may be used by others).</p>
