---
title: "hostapd(8)"
name: "hostapd"
section: "8"
letter: "h"
url: "/docs/linux/man/8-hostapd/"
description: "hostapd – IEEE 802.11 AP, IEEE 802.1X/WPA/WPA2/EAP/RADIUS Authenticator"
---

<p>hostapd – IEEE 802.11 AP, IEEE 802.1X/WPA/WPA2/EAP/RADIUS Authenticator</p> <h2>SYNOPSIS</h2>
<pre><code>hostapd [-hdBKtv] [-P &lt;PID file&gt;] &lt;configuration file(s)&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>hostapd</b> daemon.</p>
<p><b>hostapd</b> is a user space daemon for access point and authentication servers. It implements IEEE 802.11 access point management, IEEE 802.1X/WPA/WPA2/EAP Authenticators and RADIUS authentication server. The current version supports Linux (Host AP, mac80211-based drivers) and FreeBSD (net80211).</p>
<p><b>hostapd</b> is designed to be a &quot;daemon&quot; program that runs in the background and acts as the backend component controlling authentication. <b>hostapd</b> supports separate frontend programs and an example text-based frontend, <b>hostapd_cli</b>, is included with <b>hostapd</b>.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, run <b>hostapd</b> from the command line.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show usage.</dd> 
<dt><b>-d</b></dt> 
<dd>Show more debug messages.</dd> 
<dt><b>-dd</b></dt> 
<dd>Show even more debug messages.</dd> 
<dt><b>-B</b></dt> 
<dd>Run daemon in the background.</dd> 
<dt><b>-P &lt;PID file&gt;</b></dt> 
<dd>Path to PID file.</dd> 
<dt><b>-K</b></dt> 
<dd>Include key data in debug messages.</dd> 
<dt><b>-t</b></dt> 
<dd>Include timestamps in some debug messages.</dd> 
<dt><b>-v</b></dt> 
<dd>Show hostapd version.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-hostapd_cli/">hostapd_cli</a></b>(1).</p> <h2>AUTHOR</h2>
<p>hostapd was written by Jouni Malinen &lt;j@w1.fi&gt;.</p>
<p>This manual page was written by Faidon Liambotis &lt;faidon@cube.gr&gt;, for the Debian project (but may be used by others).</p>
