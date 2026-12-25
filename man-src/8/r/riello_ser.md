---
title: "riello_ser(8)"
name: "riello_ser"
section: "8"
letter: "r"
url: "/docs/linux/man/8-riello_ser/"
description: "riello_ser – Driver for Riello UPS Protocol UPS equipment via serial port connections"
---

<p>riello_ser – Driver for Riello UPS Protocol UPS equipment via serial port connections</p> <h2>SYNOPSIS</h2>
<p>riello_ser -h</p><p>riello_ser -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the riello_ser driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>riello_ser supports all recent Riello UPS, Aros UPS models which use the Riello UPS GPSER and SENTR protocols.</p>
<p>Older Riello UPS products are not supported.</p> <h2>EXTRA ARGUMENTS</h2>
<p>You may need to tweak some settings, depending on the make and model of your UPS (see <b>ups.conf</b>(5)):</p>
<p><b>localcalculation</b></p>
<p>When enabled, driver will calculate values of battery.runtime and battery.charge &quot;locally&quot; in the driver. This is for some Riello models which provide incorrect values in hardware readings, or none at all. This &quot;local calculation&quot; is done according to nominal battery capacity, nominal battery voltage, actual battery charge, maximum and actual UPS load.</p><p>You may want to also configure <i>default.battery.voltage.low</i> and <i>default.battery.voltage.high</i> in case the built-in default range (from 10.7V to 12.9V) does not match your hardware, or give a shot to <i>default.battery.voltage.nominal</i> (e.g. <i>24</i>) if your device does not serve that either.</p>

<p><br/>
<b>Note</b>
<br/>
Lead (PbAc) battery charge graph is not linear, so guesstimated charge value may not be perfectly accurate. However it should be good enough to determine battery actual status and roughly estimate the time it can still power the system.</p> 
<p><br/>
<b>Warning</b>
<br/>
This keyword may be deprecated in future releases of the driver, in favor of runtimecal and other settings which it requires (as seen in <b><a href="/docs/linux/man/8-nutdrv_qx/">nutdrv_qx</a></b>(8), <b><a href="/docs/linux/man/8-blazer_ser/">blazer_ser</a></b>(8) and <b><a href="/docs/linux/man/8-blazer_usb/">blazer_usb</a></b>(8) drivers).</p> <h2>AUTHOR</h2>
<p>Massimo Zampieri</p> <h2>SEE ALSO</h2> <h3>Related drivers</h3>
<p><b><a href="/docs/linux/man/8-riello_usb/">riello_usb</a></b>(8)</p> <h3>The core driver</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
