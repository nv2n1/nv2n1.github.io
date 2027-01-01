---
title: "ow_temp(4)"
name: "ow_temp"
section: "4"
letter: "o"
url: "/docs/linux/man/4-ow_temp/"
description: "ow_temp – Dallas Semiconductor 1-Wire Temperature sensor"
---

<p><code>ow_temp</code> – Dallas Semiconductor 1-Wire Temperature sensor</p> <h2>SYNOPSIS</h2>
<pre><code>device ow_temp</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ow_temp</code> module supports many of the 1-Wire temperature sensors.</p>
<p>The sensor is read periodically and the results returned via a sysctl(3) as described below.</p> <h2>HARDWARE</h2>
<p>These temperature sensors are supported by the <code>ow_temp</code> driver:</p>
<dl> 
<dt>DS1820</dt> 
<dd>1-Wire Digital Thermometer</dd> 
<dt>DS18S20</dt> 
<dd>High-Precision 1-Wire Digital Thermometer</dd> 
<dt>DS18B20</dt> 
<dd>Programmable Resolution 1-Wire Digital Thermometer</dd> 
<dt>DS1822</dt> 
<dd>Econo 1-Wire Digital Thermometer</dd> 
<dt>DS1825</dt> 
<dd>Programmable Resolution 1-Wire Digital Thermometer with 4-bit ID</dd> 
<dt>MAX31820</dt> 
<dd>1-Wire, Parasite-Power, Ambient Temperature Sensor</dd>
</dl>
<p>The driver supports Family codes 0x10, 0x22, 0x28, and 0x3b.</p> <h2>SYSCTL</h2>
<p>The <code>ow_temp</code> driver reports data via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) entries in the device's node in the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) tree:</p>
<dl> 
<dt>temperature</dt> 
<dd>The last temperature read, in milli-Kelvin.</dd> 
<dt>badcrc</dt> 
<dd>The number of CRC errors in reading the temperature form the device. Some CRC errors are to be expected. High rates of CRC errors, however, generally indicate a noisy environment, cabling issues, or too many devices on the bus.</dd> 
<dt>badread</dt> 
<dd>The number of times a non-CRC error was encountered reading the temperature from the card. This type of error is very rare.</dd> 
<dt>reading_interval</dt> 
<dd>The time, in ticks, between successive reads of the sensor.</dd> 
<dt>parasite</dt> 
<dd>This item is non-zero when the device is connected using its parasitic power mode. It can also indicate a wiring error.</dd>
</dl>
<p>Temperatures are reported in milli-Kelvin, even though the absolute accuracy is around 0.2 degrees for the good devices and around 1 degree for cheaper devices. The devices report in steps of 0.0625 degrees. The driver preserves the precision of the device's measurements in its <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) reports. These devices often have a much higher relative accuracy and repeatability than their absolute accuracy. This makes them well suited for control loops that strive for stability and become possible if the full precision is preserved.</p> <h2>SEE ALSO</h2>
<p>ow(4), owc(4), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8), owll(9), own(9)</p> <h2>LEGAL</h2>
<p>1-Wire is a registered trademark of Maxim Integrated Products, Inc.</p> <h2>HISTORY</h2>
<p>The <code>ow_temp</code> driver first appeared in FreeBSD 11.0.</p> <h2>AUTHORS</h2>
<p>The <code>ow_temp</code> device driver and this manual page were written by Warner Losh.</p> <h2>BUGS</h2>
<p>The parasitic mode of the devices does not work. It requires support from the owc(4) driver that is unimplemented.</p>
<p>The ID bits from the <i>DS1825</i> are not recognized or reported.</p>
<p>The type of the device is not reported via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8).</p>
<p>Alarm mode is not supported. It is not possible to set the low and high alarm temperatures.</p>
<p>There is no way to write to the EEPROM.</p>
<p>“Convert Temperature” requests are sent directly to the device. There is no way to use the broadcast ability of the 1-Wire bus to do all the conversions in parallel.</p>
<p>It is not possible to set the precision on those devices that support it.</p>
<p>The time to convert is fixed at 1 second, even though some devices are faster.</p>
<p>There is no character device to supply a stream of readings to a program. Programs interested in the temperature must poll the sysctl to get the temperature.</p>
