---
title: "asem(8)"
name: "asem"
section: "8"
letter: "a"
url: "/docs/linux/man/8-asem/"
description: "asem – Driver for UPS in ASEM PB1300"
---

<p>asem – Driver for UPS in ASEM PB1300</p> <h2>SYNOPSIS</h2>
<p>asem -h</p><p>asem -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the asem driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>The <b>asem</b> driver supports the UPS in ASEM PB1300 embedded PCs. Likely other I2C devices from the same manufacturer will work too, since this is a &quot;custom&quot; charger.</p>
<p>Seems that there are two versions of the charger. Older one is based on Max1667, newer one is a custom solution. Both are on I2C address <b>0x09</b>. To be compatible with both versions, the driver just reads <b>bit 15</b> of address <b>0x13</b> which yields online/on battery status.</p>
<p>Battery monitor is a BQ2060 at address <b>0x0B</b>.</p> <h2>EXTRA ARGUMENTS</h2>
<p>The required parameter for this driver is the I2C bus name:</p>
<p><b>port</b>=<i>dev-node</i></p>
<p>On the Asem PB1300, this should be /dev/i2c-7 for the i801 SMBUS adapter.</p>
<p>This driver also supports the following optional settings:</p>
<p><b>lb</b>=<i>num</i></p>
<p>Set the low battery threshold to <i>num</i> volts.</p>
<p><b>hb</b>=<i>num</i></p>
<p>Set the high battery threshold to <i>num</i> volts.</p> <h2>INSTALLATION</h2>
<p>This driver is specific to the Linux I2C API, and requires the libi2c-dev library and headers from lm_sensors project, or its equivalent, to compile.</p>
<p>Beware that the SystemIO memory used by the I2C controller is reserved by ACPI. If only a native I2C driver (e.g. i2c_i801, as of 3.5.X Linux kernels) is available, then you’ll need to relax the ACPI resources check. For example, you can boot with the acpi_enforce_resources=lax option.</p> <h2>KNOWN ISSUES AND BUGS</h2>
<p>The driver shutdown function is not implemented, so other arrangements must be made to turn off the UPS.</p> <h2>AUTHOR</h2>
<p>Giuseppe Corbelli &lt;giuseppe.corbelli@copanitalia.com&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>•PB1300 specifications: http://www.asem.it/en/products/industrial-automation/box-pcs/performance/pb1300/</p>

<p>•BQ2060 datasheet: http://www.ti.com/lit/ds/symlink/bq2060.pdf</p>

<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
