---
title: "powerman-pdu(8)"
name: "powerman-pdu"
section: "8"
letter: "p"
url: "/docs/linux/man/8-powerman-pdu/"
description: "powerman-pdu – Driver for Powerman PDU"
---

<p>powerman-pdu – Driver for Powerman PDU</p> <h2>SYNOPSIS</h2>
<p>powerman-pdu -h</p><p>powerman-pdu -a PDU_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the powerman-pdu driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver supports a wide range of PDUs through the Powerman project.</p>
<p>This includes various models from APC, Baytech, Cyclades, but also support IPMI and various blade management modules from HP, IBM and Sun.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver doesn’t support any optional settings.</p> <h2>INSTALLATION</h2>
<p>This driver may be not built by default. You can build it by installing prerequisites and using configure --with-powerman=yes.</p> <h2>UPS COMMANDS</h2>
<p>The following instant commands (see <b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8)) are available for each outlet of the PDU, with <b>X</b> standing for the outlet number:</p>
<p><b>outlet.X.load.on</b></p>
<p>Power on the outlet.</p>
<p><b>outlet.X.load.off</b></p>
<p>Power off the outlet.</p>
<p><b>outlet.X.load.cycle</b></p>
<p>Cycle the outlet (power off then power on, possibly with a delay).</p> <h2>IMPLEMENTATION</h2>
<p>The hostname of the Powerman server is specified using the &quot;port&quot; value in <b>ups.conf</b>, i.e.:</p>
 <pre>[pdu]
        driver = powerman-pdu
        port = host.example.com:port</pre> <p>The port used to reach <i>powermand</i> is optional if the default port is used.</p> <h2>KNOWN ISSUES</h2>
<p>In the current NUT version as of this writing (2.4.1), ups.status is still exposed, with the value &quot;WAIT&quot;. Some other values from the ups collection are also exposed.</p> <h3>Using host names for UPS NMC</h3>
<p>An UPS network management card may be assigned a fixed/static IP address or a dynamic one (e.g. by DHCP) in your network. Due to this, you may want or have to use a dynamic naming service to access the UPS. Note that this may become a problem specifically during large outages and shutdowns, when your DHCP/DNS server might already go down while the driver needs to resolve the name involved (especially during late-shutdown hooks, when a new instance of the driver program might start just to tell the UPS to power off or to power-cycle).</p>
<p>It may be wise to ensure your OS name service client can cache the UPS name sufficiently long, or to use fixed IP addressing (and an entry in /etc/hosts for good measure, so you only have one spot to eventually re-configure this).</p> <h2>AUTHOR</h2>
<p>Arnaud Quette &lt;arnaud.quette@gmail.com&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

<p>•The PowerMan home page: https://github.com/chaos/powerman</p>
