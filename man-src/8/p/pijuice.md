---
title: "pijuice(8)"
name: "pijuice"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pijuice/"
description: "pijuice – Driver for UPS in PiJuice HAT"
---

<p>pijuice – Driver for UPS in PiJuice HAT</p> <h2>SYNOPSIS</h2>
<p>pijuice -h</p><p>pijuice -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the pijuice driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><p>Note</p><p>This manual page was hastily adapted from related asem driver man page based on information from the original pull request, and so may not fully apply to PiJuice HAT, patches from experts are welcome.</p><h2>SUPPORTED HARDWARE</h2>
<p>The <b>pijuice</b> driver supports the portable PiJuice HAT UPS for Raspberry Pi embedded PCs.</p> <h2>EXTRA ARGUMENTS</h2>
<p>The required parameter for this driver is the I2C bus name:</p>
<p><b>port</b>=<i>dev-node</i></p>
<p>On the PiJuice HAT, this should be /dev/i2c-1.</p>
<p><br/>
<b>Note</b>
<br/>
You may want to add the driver run-time unprivileged user (e.g. nut) to the i2c group as a secondary group — typically in /etc/group (along with pijuice, if vendor CLI/GUI/automation packages are also installed), e.g. sudo usermod -a -G i2c nut. Otherwise you may have to run the driver as root.</p> <h2>INSTALLATION</h2>
<p><br/>
<b>Note</b></p><p>This section was copied from asem driver man page and may not fully apply to PiJuice HAT, patches are welcome.</p>
 <p>This driver is specific to the Linux I2C API, and requires the lm_sensors libi2c-dev or its equivalent to compile.</p>
<p>Beware that the SystemIO memory used by the I2C controller is reserved by ACPI. If only a native I2C driver (e.g. i2c_i801, as of 3.5.X Linux kernels) is available, then you’ll need to relax the ACPI resources check. For example, you can boot with the acpi_enforce_resources=lax option.</p> <h2>KNOWN ISSUES AND BUGS</h2>
<p><br/>
<b>Note</b></p><p>This section was copied from asem driver man page and may not fully apply to PiJuice HAT, patches are welcome.</p>
 <p>The driver shutdown function is not implemented, so other arrangements must be made to turn off the UPS.</p>
<p>The battery.current and input.current may be reported as negative, if it is being charged and wall power is plugged into the Pi itself (not the HAT). This reflects the direction of electric current over the GPIO pins; vendor tools like pijuice_cli or pijuice_gui also show this. The reported input.current value was seen to fluctuate and even change the sign back and forth as the battery.charge value rose from zero into tens of percents with this connectivity setup.</p>
<p>If the ups.date and ups.time look bogus, use vendor tools to set the RTC clock of the HAT (check in Alarms section).</p>
<p>The battery.temperature report may depend on capabilities of the actual battery and methods used to poll it for information. Vendor tools provide several settings for tuning this, but they don’t seem to impact what the driver reports (pull requests welcome); bogus negative values were seen.</p> <h2>AUTHORS</h2>
<p>Andrew Anderson &lt;aander07@gmail.com&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>•Initial pull requests adding this driver:</p>
<p>•https://github.com/networkupstools/nut/pull/730</p>

<p>•https://github.com/PiSupply/PiJuice/issues/124</p> 
<p>•Product home page: https://uk.pi-supply.com/products/pijuice-standard</p>

<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
