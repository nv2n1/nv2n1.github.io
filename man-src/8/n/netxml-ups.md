---
title: "netxml-ups(8)"
name: "netxml-ups"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netxml-ups/"
description: "netxml-ups – Driver for Eaton / MGE Network Management Card / Proxy (XML/HTTP Protocol) equipment"
---

<p>netxml-ups – Driver for Eaton / MGE Network Management Card / Proxy (XML/HTTP Protocol) equipment</p> <h2>SYNOPSIS</h2>
<p>netxml-ups -h</p><p>netxml-ups -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the netxml-ups driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>netxml-ups supports all recent Eaton / MGE models which use a Network Management Card or Proxy (MGE XML/HTTP protocol based). This applies to both Eaton (previously MGE Office Protection Systems) and to MGE UPS SYSTEMS. Supported card and proxy models are:</p>

<p>•NMC Minislot (Ref 66102, firmware EA or newer),</p>

<p>•SNMP/Web Minislot card (Ref 66244)</p>

<p>•NMC Transverse (Ref 66074),</p>

<p>•NMC &amp; Modbus/JBus (Ref 66103),</p>

<p>•Network Management Proxy,</p>

<p>•ePDU Monitored (newer version).</p>
<p>Older models, such as SNMP card (Ref 66062 and Ref 66045), use the SNMP protocol and should use the <b><a href="/docs/linux/man/8-snmp-ups/">snmp-ups</a></b>(8) driver with the mibs=mge parameter.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b><a href="/docs/linux/man/5-ups-conf/">ups.conf</a></b>(5):</p>
<p><b>timeout</b>=<i>value</i></p>
<p>The timeout for connecting to and reading from the UPS. Defaults to 5 seconds. Don’t change this value unless you know exactly what you’re doing.</p><p>This value <b>must never</b> be higher than half the MAXAGE value specified in <b><a href="/docs/linux/man/5-upsd-conf/">upsd.conf</a></b>(5), otherwise you run the risk that <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) declares the driver stale while it is waiting for a connection to timeout.</p> <p><b>subscribe</b></p>
<p>Connect to the NMC in subscribed mode. This allows to receive notifications and alarms more quickly, beside from the standard polling requests.</p>
<p><b>login</b>=<i>value</i></p>
<p>Set the login value for authenticated mode. This feature also needs the <b>password</b> argument, and allows value settings in the card. This feature is not used yet.</p>
<p><b>password</b>=<i>value</i></p>
<p>Set the password value, needed with the login for authenticated mode. This feature is not used yet.</p>
<p><b>shutdown_duration</b>=<i>value</i></p>
<p>Set the shutdown duration of the operating system, in seconds. This represents the amount of time needed by the system to operate a clean shutdown. Defaults to 120 seconds.</p>
<p><b>shutdown_timer</b>=<i>value</i></p>
<p>Set the shutdown timer, in seconds. After <i>value</i> seconds running on battery, the local system will receive a notification to shut down. Defaults to &quot;none&quot; (disabled).</p>
<p><b>do_convert_deci</b></p>
<p>If this flag value is present, the driver assumes you have a very old MGE networked UPS (or rather an old network management card firmware) which serves certain measurements spelled 10x too big in the XML markup.</p><p>Originally such measurements were decimated by the driver — but this is wrong for newer, more sane, devices — so this behavior was deprecated and is now disabled by default. Enabling this flag in configuration of a particular driver instance restores the old behavior for those measurements.</p> <h2>IMPLEMENTATION</h2>
<p>The hostname of the networked UPS is specified with the port value in ups.conf, i.e.:</p>
 <pre>[mgexml]
        driver = netxml-ups
        port = http://netxml-ups.example.com:80</pre> <p>Specifying the method to connect to the UPS (http, https) is mandatory. If the port is equal to the default for the method specified (80 for http, 443 for https) it may be omitted.</p>
<p>In order not to overload older NMCs by polling them too frequently, it is recommended to increase the &quot;pollinterval&quot; (see <b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)) and <b><a href="/docs/linux/man/5-ups-conf/">ups.conf</a></b>(5)) to at least 5 seconds.</p> <h2>KNOWN ISSUES</h2> <h3>HTTP(S) proxies</h3>
<p>Don’t connect to the UPS through a proxy. Although it would be trivial to add support for proxies, this is not recommended and don’t ask for it. Not only because it will prevent the driver to make a persistent connection to the UPS, but also it adds an additional failure mode. If the proxy goes down (for whatever reason), the driver will no longer be able to reach the UPS.</p> <h3>Using host names for UPS NMC</h3>
<p>An UPS network management card may be assigned a fixed/static IP address or a dynamic one (e.g. by DHCP) in your network. Due to this, you may want or have to use a dynamic naming service to access the UPS. Note that this may become a problem specifically during large outages and shutdowns, when your DHCP/DNS server might already go down while the driver needs to resolve the name involved (especially during late-shutdown hooks, when a new instance of the driver program might start just to tell the UPS to power off or to power-cycle).</p>
<p>It may be wise to ensure your OS name service client can cache the UPS name sufficiently long, or to use fixed IP addressing (and an entry in /etc/hosts for good measure, so you only have one spot to eventually re-configure this).</p> <h2>AUTHORS</h2>
<p>Arjen de Korte &lt;adkorte-guest@alioth.debian.org&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
