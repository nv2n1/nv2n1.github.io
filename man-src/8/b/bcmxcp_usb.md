---
title: "bcmxcp_usb(8)"
name: "bcmxcp_usb"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bcmxcp_usb/"
description: "bcmxcp_usb – Experimental driver for UPSes supporting the BCM/XCP protocol over USB"
---

<p>bcmxcp_usb – Experimental driver for UPSes supporting the BCM/XCP protocol over USB</p> <h2>SYNOPSIS</h2>
<p>bcmxcp_usb -h</p><p>bcmxcp_usb -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the bcmxcp_usb driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><p>Note</p><p>This driver is a variant of the serial driver <a href="/docs/linux/man/8-bcmxcp/">bcmxcp</a>(8) and uses the same core code.</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver should recognize all BCM/XCP-compatible UPSes that are connected via USB. It has been developed and tested on Powerware PW3501 hardware. It also has been tested on PW5110 hardware.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b>ups.conf</b>(5).</p>
<p><b>shutdown_delay =</b> <i>delay</i></p>
<p>The number of seconds that the UPS should wait between receiving the shutdown command and actually shutting off.</p>

<p><br/>
<b>Note</b></p><p>This driver does not currently support USB-matching settings common to other drivers, such as <b>vendor</b>, <b>vendorid</b>, <b>product</b>, <b>productid</b>, <b>serial</b>, <b>device</b> or <b>bus</b>.</p>
 <h2>DEFAULT VALUES FOR THE EXTRA ARGUMENTS</h2>
<p><b>shutdown_delay =</b><i>120</i></p> <h2>INSTANT COMMANDS</h2>
<p>This driver supports the following Instant Commands:</p>
<p><b>shutdown.return</b></p>
<p>Turn off the load and return when power is back.</p>
<p><b>shutdown.stayoff</b></p>
<p>Turn off the load and remain off.</p>
<p><b>test.battery.start</b></p>
<p>Start a battery test.</p> <h2>TODO LIST</h2>
<p><b>Report UPS alarm status</b></p>
<p>BCM/XCP supports reporting a wide range of UPS alarm conditions.</p>
<p><b>Report UPS statistics information</b></p>
<p>BCM/XCP supports reporting of UPS statistics data.</p> <h2>EXPERIMENTAL DRIVER</h2>
<p>This driver has been tagged experimental, even if it has been reported to be stable. Thus it is not suitable for production systems and it may be not built by default. This is mainly due to the fact that it is a new driver.</p> <h2>INSTALLATION</h2>
<p>This driver may be not built by default. You can require building it by using ./configure --with-usb=yes (note that it will also install other USB drivers), or ./configure --with-drivers=bcmxcp_usb. Either way, you would need libusb-dev (libraries and headers package) or equivalent for other platforms.</p>
<p>You also need to install manually the hotplug files (libhidups and libhid.usermap), generally in etc/hotplug/usb/, to address the permission settings problem. Lastly note that the libhidups file must have execution flag set (ie using chmod +x ...).</p> <h2>IMPLEMENTATION</h2>
<p>bcmxcp_usb only supports 1 UPS at this time. You can put the &quot;auto&quot; value for port in ups.conf, i.e.:</p>
 <pre>[pw3105]
        driver = bcmxcp_usb
        port = auto</pre> <h2>KNOWN ISSUES AND BUGS</h2> <h3>Got EPERM: Operation not permitted upon driver startup&quot;&quot;</h3>
<p>You have forgotten to install the hotplug files, as explained in the INSTALLATION section above. Don’t forget to restart hotplug so that it applies these changes.</p> <h2>AUTHORS</h2>
<p>•Tore Ørpetveit &lt;tore@orpetveit.net&gt;</p>

<p>•Wolfgang Ocker &lt;weo@weo1.de&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
