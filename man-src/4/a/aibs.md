---
title: "aibs(4)"
name: "aibs"
section: "4"
letter: "a"
url: "/docs/linux/man/4-aibs/"
description: "aibs – ASUSTeK AI Booster ACPI ATK0110 voltage, temperature and fan sensor"
---

<p><code>aibs</code> – ASUSTeK AI Booster ACPI ATK0110 voltage, temperature and fan sensor</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device aibs</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>aibs_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>aibs</code> driver provides support for the voltage, temperature and fan sensors available through the ATK0110 ASOC ACPI device on ASUSTeK motherboards. The number of sensors of each type, as well as the description of each sensor, varies according to the motherboard.</p>
<p>The driver supports an arbitrary set of sensors, provides descriptions regarding what each sensor is used for, and reports the current values as well as the supposed range specifications of each sensor's input as defined by the motherboard manufacturer through ACPI.</p>
<p>The range specifications are as follows:</p>
<ul> <li>Voltage sensors have a lower and an upper range specification.</li> <li>Temperature sensors have two upper specifications.</li> <li>Fan sensors may either have only the lower specification, or, depending on the DSDT, one lower and one upper specification.</li>
</ul>
<p>Sensor readings and the range specifications are made available through the sysctl(3) interface, and can be monitored with <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8). For example, on an ASUS V3-P5G965 barebone:</p> <pre>&gt; sysctl dev.aibs.0.{volt,temp,fan}
dev.aibs.0.volt.0: 1192 850 1600
dev.aibs.0.volt.1: 3312 2970 3630
dev.aibs.0.volt.2: 5017 4500 5500
dev.aibs.0.volt.3: 12302 10200 13800
dev.aibs.0.temp.0: 28.0C 80.0C 95.0C
dev.aibs.0.temp.1: 55.0C 60.0C 95.0C
dev.aibs.0.fan.0: 878 600 7200
dev.aibs.0.fan.1: 0 700 7200

&gt; sysctl -d dev.aibs.0.{volt,temp,fan}
dev.aibs.0.volt:
dev.aibs.0.volt.0: Vcore Voltage
dev.aibs.0.volt.1:  +3.3 Voltage
dev.aibs.0.volt.2:  +5 Voltage
dev.aibs.0.volt.3:  +12 Voltage
dev.aibs.0.temp:
dev.aibs.0.temp.0: CPU Temperature
dev.aibs.0.temp.1: MB Temperature
dev.aibs.0.fan:
dev.aibs.0.fan.0: CPU FAN Speed
dev.aibs.0.fan.1: CHASSIS FAN Speed</pre> <p>Generally, sensors provided by the <code>aibs</code> driver may also be supported by certain other drivers or utilities that access the ISA / LPC or I2C / SMBus devices directly. The precise collection of <code>aibs</code> sensors is comprised of the sensors specifically utilised in the motherboard design, which may be supported through a combination of one or more physical hardware monitoring chips.</p>
<p>The <code>aibs</code> driver, however, provides the following advantages when compared to the native hardware monitoring drivers or other utilities:</p>
<ul> <li>Sensor values from <code>aibs</code> are expected to be more reliable. For example, voltage sensors in many hardware monitoring chips can only sense voltage from 0 to 2 or 4 volts, and the excessive voltage is removed by the resistors, which may vary with the motherboard and with the voltage that is being sensed. In <code>aibs</code>, the required resistor factors are provided by the motherboard manufacturer through ACPI; in the native drivers, the resistor factors are encoded into the driver based on the chip manufacturer's recommendations. In essence, sensor values from <code>aibs</code> are very likely to be identical to the readings from the Hardware Monitor screen in the BIOS.</li> <li>Sensor descriptions from <code>aibs</code> are more likely to match the markings on the motherboard.</li> <li>Sensor range specifications are supported by <code>aibs</code>. The range specification is reported for each individual sensor as suggested by the motherboard manufacturer. For example, the threshold for the CPU temperature sensor is likely to be significantly higher than that for the chassis temperature sensor.</li> <li>Support for newer chips in <code>aibs</code>. Newer chips may miss a native driver, but should be supported through <code>aibs</code> regardless.</li>
</ul> <h2>SEE ALSO</h2>
<p>sysctl(3), acpi(4), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>aibs</code> driver first appeared in OpenBSD 4.7, DragonFly 2.5, NetBSD 6.0 and FreeBSD 9.0.</p>
<p>An earlier version of the driver, <code>acpi_aiboost</code>, first appeared in FreeBSD 7.0 and NetBSD 5.0.</p> <h2>AUTHORS</h2>
<p>The <code>aibs</code> driver was written for OpenBSD, DragonFly, NetBSD and FreeBSD by Constantine A. Murenin &lt;<a href="mailto:cnst@FreeBSD.org">cnst@FreeBSD.org</a>&gt;, Raouf Boutaba Research Group, David R. Cheriton School of Computer Science, University of Waterloo.</p>
<p>An earlier version of the driver, named <code>acpi_aiboost</code>, was written for FreeBSD by Takanori Watanabe.</p>
