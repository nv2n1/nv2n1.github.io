---

title: "hostapd_cli(1)"
name: "hostapd_cli"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hostapd_cli/"
description: "hostapd_cli – hostapd command-line interface"
---

<p>hostapd_cli – hostapd command-line interface</p> <h2>SYNOPSIS</h2>
<pre><code>hostapd_cli [-p&lt;path&gt;] [-i&lt;ifname&gt;] [-a&lt;path&gt;] [-hvB] [command..]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>hostapd_cli</b> utility.</p>
<p><b>hostapd_cli</b> is a command-line interface for the <b>hostapd</b> daemon.</p>
<p><b>hostapd</b> is a user space daemon for access point and authentication servers. It implements IEEE 802.11 access point management, IEEE 802.1X/WPA/WPA2/EAP Authenticators and RADIUS authentication server. For more information about <b>hostapd</b> refer to the <b><a href="/docs/linux/man/8-hostapd/">hostapd</a></b>(8) man page.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, run <b>hostapd_cli</b> from the command line.</p>
<dl> 
<dt><b>-p&lt;path&gt;</b></dt> 
<dd>Path to find control sockets. <p>Default: /var/run/hostapd</p> </dd> 
<dt><b>-i&lt;ifname&gt;</b></dt> 
<dd>Interface to listen on. <p>Default: first interface found in socket path.</p> </dd> 
<dt><b>-a&lt;path&gt;</b></dt> 
<dd>Run in daemon mode executing the action file based on events from hostapd.</dd> 
<dt><b>-B</b></dt> 
<dd>Run a daemon in the background.</dd> 
<dt><b>-h</b></dt> 
<dd>Show usage.</dd> 
<dt><b>-v</b></dt> 
<dd>Show hostapd_cli version.</dd>
</dl> <h2>COMMANDS</h2>
<p>A summary of commands is included below. For a complete description, run <b>hostapd_cli</b> from the command line.</p>
<dl> 
<dt><b>mib</b></dt> 
<dd>Get MIB variables (dot1x, dot11, radius).</dd> 
<dt><b>sta &lt;addr&gt;</b></dt> 
<dd>Get MIB variables for one station.</dd> 
<dt><b>all_sta</b></dt> 
<dd>Get MIB variables for all stations.</dd> 
<dt><b>help</b></dt> 
<dd>Get usage help.</dd> 
<dt><b>interface [ifname]</b></dt> 
<dd>Show interfaces/select interface.</dd> 
<dt><b>level &lt;debug level&gt;</b></dt> 
<dd>Change debug level.</dd> 
<dt><b>license</b></dt> 
<dd>Show full <b>hostapd_cli</b> license.</dd> 
<dt><b>quit</b></dt> 
<dd>Exit hostapd_cli.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-hostapd/">hostapd</a></b>(8).</p> <h2>AUTHOR</h2>
<p>hostapd_cli was written by Jouni Malinen &lt;j@w1.fi&gt;.</p>
<p>This manual page was written by Faidon Liambotis &lt;faidon@cube.gr&gt;, for the Debian project (but may be used by others).</p>
