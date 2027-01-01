---
title: "mac_ntpd(4)"
name: "mac_ntpd"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mac_ntpd/"
description: "mac_ntpd – policy allowing ntpd to run as non-root user"
---

<p><code>mac_ntpd</code> – policy allowing ntpd to run as non-root user</p> <h2>SYNOPSIS</h2>
<p>To compile the ntpd policy into your kernel, place the following lines in your kernel configuration file:</p><p>options MAC options MAC_NTPD</p><p>Alternately, to load the ntpd policy module at boot time, place the following line in your kernel configuration file:</p><p>options MAC</p><p>and in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mac_ntpd_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mac_ntpd</code> policy grants any process running as user ‘ntpd’ (uid 123) the privileges needed to manipulate system time, and to (re-)bind to the privileged NTP port.</p>
<p>When <a href="/docs/linux/man/8-ntpd/">ntpd</a>(8) is started with ‘<code>-u</code> <var>&lt;user&gt;[:group]</var>’ on the command line, it performs all initializations requiring root privileges, then drops root privileges by switching to the given user id. From that point on, the only privileges it requires are the ability to manipulate system time, and the ability to re-bind a UDP socket to the NTP port (port 123) after a network interface change.</p>
<p>With the <code>mac_ntpd</code> policy active, it may also be possible to start ntpd as a non-root user, because the default ntpd options don't require any additional root privileges beyond those granted by the policy.</p> <h3>Privileges Granted</h3>
<p>The exact set of kernel privileges granted to any process running with the configured uid is:</p>
<dl> 
<dt><code>PRIV_ADJTIME</code></dt> 
 
<dt><code>PRIV_CLOCK_SETTIME</code></dt> 
 
<dt><code>PRIV_NTP_ADJTIME</code></dt> 
 
<dt><code>PRIV_NETINET_RESERVEDPORT</code></dt> 
 
<dt><code>PRIV_NETINET_REUSEPORT</code></dt> 

</dl> <h3>Runtime Configuration</h3>
<p>The following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) MIBs are available for fine-tuning this MAC policy. All <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables can also be set as loader(8) tunables in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>security.mac.ntpd.enabled</var></dt> 
<dd>Enable the <code>mac_ntpd</code> policy. (Default: 1).</dd> 
<dt><var>security.mac.ntpd.uid</var></dt> 
<dd>The numeric uid of the ntpd user. (Default: 123).</dd>
</dl> <h2>SEE ALSO</h2>
<p>mac(4), <a href="/docs/linux/man/8-ntpd/">ntpd</a>(8)</p> <h2>HISTORY</h2>
<p>MAC first appeared in FreeBSD 5.0 and <code>mac_ntpd</code> first appeared in FreeBSD 12.0.</p>
