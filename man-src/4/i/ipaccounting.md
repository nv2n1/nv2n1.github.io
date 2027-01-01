---
title: "ipaccounting(4)"
name: "ipaccounting"
section: "4"
letter: "i"
url: "/docs/linux/man/4-ipaccounting/"
description: "ipfw – IP packet filter and traffic accounting"
---

<p><code>ipfw</code> – IP packet filter and traffic accounting</p> <h2>SYNOPSIS</h2>
<p>To compile the driver into the kernel, place the following option in the kernel configuration file:</p><p>options IPFIREWALL</p><p>Other related kernel options which may also be useful are:</p><p>options IPFIREWALL_DEFAULT_TO_ACCEPT options IPFIREWALL_VERBOSE options IPFIREWALL_VERBOSE_LIMIT=100</p><p>To load the driver as a module at boot time, add the following line into the <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5) file:</p><pre><code>ipfw_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ipfw</code> system facility allows filtering, redirecting, and other operations on IP packets travelling through network interfaces.</p>
<p>The default behavior of <code>ipfw</code> is to block all incoming and outgoing traffic. This behavior can be modified, to allow all traffic through the <code>ipfw</code> firewall by default, by enabling the <code>IPFIREWALL_DEFAULT_TO_ACCEPT</code> kernel option. This option may be useful when configuring <code>ipfw</code> for the first time. If the default <code>ipfw</code> behavior is to allow everything, it is easier to cope with firewall-tuning mistakes which may accidentally block all traffic.</p>
<p>To enable logging of packets passing through <code>ipfw</code>, enable the <code>IPFIREWALL_VERBOSE</code> kernel option. The <code>IPFIREWALL_VERBOSE_LIMIT</code> option will prevent syslogd(8) from flooding system logs or causing local Denial of Service. This option may be set to the number of packets which will be logged on a per-entry basis before the entry is rate-limited.</p>
<p>The user interface for <code>ipfw</code> is implemented by the ipfw(8) utility, so please refer to the ipfw(8) manpage for a complete description of the <code>ipfw</code> capabilities and how to use it.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2), divert(4), ip(4), ipfw(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8), syslogd(8), pfil(9)</p>
