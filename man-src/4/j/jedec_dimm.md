---
title: "jedec_dimm(4)"
name: "jedec_dimm"
section: "4"
letter: "j"
url: "/docs/linux/man/4-jedec_dimm/"
description: "jedec_dimm – report asset information and temperatures for JEDEC DDR3 / DDR4 DIMMs"
---

<p><code>jedec_dimm</code> – report asset information and temperatures for JEDEC DDR3 / DDR4 DIMMs</p> <h2>SYNOPSIS</h2>
<p>device jedec_dimm device smbus</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>jedec_dimm_load="YES"</code></pre><p>Addressing information must be manually specified in /boot/device.hints:</p><pre><code>hint.jedec_dimm.0.at="smbus0"
hint.jedec_dimm.0.addr="0xa0"
hint.jedec_dimm.0.slotid="Silkscreen"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>jedec_dimm</code> driver reports asset information (Part Number, Serial Number) encoded in the “Serial Presence Detect” (SPD) data on JEDEC DDR3 and DDR4 DIMMs. It also calculates and reports the memory capacity of the DIMM, in megabytes. If the DIMM includes a “Thermal Sensor On DIMM” (TSOD), the temperature is also reported.</p>
<p>The <code>jedec_dimm</code> driver accesses the SPD and TSOD over the smbus(4).</p>
<p>The data is reported via a <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) interface; all values are read-only:</p>
<dl> 
<dt><var>dev.jedec_dimm.X.%desc</var></dt> 
<dd>a string description of the DIMM, including TSOD and slotid info if present.</dd> 
<dt><var>dev.jedec_dimm.X.capacity</var></dt> 
<dd>the DIMM's memory capacity, in megabytes</dd> 
<dt><var>dev.jedec_dimm.X.part</var></dt> 
<dd>the manufacturer's part number of the DIMM</dd> 
<dt><var>dev.jedec_dimm.X.serial</var></dt> 
<dd>the manufacturer's serial number of the DIMM</dd> 
<dt><var>dev.jedec_dimm.X.slotid</var></dt> 
<dd>a copy of the corresponding hint, if set</dd> 
<dt><var>dev.jedec_dimm.X.temp</var></dt> 
<dd>if a TSOD is present, the reported temperature</dd> 
<dt><var>dev.jedec_dimm.X.type</var></dt> 
<dd>the DIMM type (DDR3 or DDR4)</dd>
</dl>
<p>These values are configurable for <code>jedec_dimm</code> via device.hints(5):</p>
<dl> 
<dt><var>hint.jedec_dimm.X.at</var></dt> 
<dd>the smbus(4) to which the DIMM is connected</dd> 
<dt><var>hint.jedec_dimm.X.addr</var></dt> 
<dd>the SMBus address of the SPD. JEDEC specifies that the four most-significant bits of the address are the “Device Type Identifier” (DTI), and that the DTI of the SPD is 0xa. Since the least-significant bit of an SMBus address is the read/write bit, and is always written as 0, that means the four least-significant bits of the address must be even.</dd> 
<dt><var>hint.jedec_dimm.X.slotid</var></dt> 
<dd>optional slot identifier. If populated with the DIMM slot name silkscreened on the motherboard, this provides a mapping between the DIMM slot name and the DIMM serial number. That mapping is useful for detailed asset tracking, and makes it easier to physically locate a specific DIMM when doing a replacement. This is useful when assembling multiple identical systems, as might be done by a system vendor. The mapping between bus/address and DIMM slot must first be determined, either through motherboard documentation or trial-and-error.</dd>
</dl>
<p>If the DIMMs are on an I2C bus behind an iicbus(4) controller, then the iicsmb(4) bridge driver can be used to attach the smbus(4).</p> <h2>EXAMPLES</h2>
<p>Consider two DDR4 DIMMs with the following hints:</p> <pre>hint.jedec_dimm.0.at=&quot;smbus0&quot;
hint.jedec_dimm.0.addr=&quot;0xa0&quot;
hint.jedec_dimm.0.slotid=&quot;A1&quot;

hint.jedec_dimm.6.at=&quot;smbus1&quot;
hint.jedec_dimm.6.addr=&quot;0xa8&quot;</pre> <p>Their <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) output (sorted):</p> <pre>dev.jedec_dimm.0.%desc: DDR4 DIMM w/ Atmel TSOD (A1)
dev.jedec_dimm.0.%driver: jedec_dimm
dev.jedec_dimm.0.%location: addr=0xa0
dev.jedec_dimm.0.%parent: smbus0
dev.jedec_dimm.0.%pnpinfo:
dev.jedec_dimm.0.capacity: 16384
dev.jedec_dimm.0.part: 36ASF2G72PZ-2G1A2
dev.jedec_dimm.0.serial: 0ea815de
dev.jedec_dimm.0.slotid: A1
dev.jedec_dimm.0.temp: 32.7C
dev.jedec_dimm.0.type: DDR4

dev.jedec_dimm.6.%desc: DDR4 DIMM w/ TSE2004av compliant TSOD
dev.jedec_dimm.6.%driver: jedec_dimm
dev.jedec_dimm.6.%location: addr=0xa8
dev.jedec_dimm.6.%parent: smbus1
dev.jedec_dimm.6.%pnpinfo:
dev.jedec_dimm.6.capacity: 8192
dev.jedec_dimm.6.part: VRA9MR8B2H1603
dev.jedec_dimm.6.serial: 0c4c46ad
dev.jedec_dimm.6.temp: 43.1C
dev.jedec_dimm.6.type: DDR4</pre> <h2>COMPATIBILITY</h2>
<p><code>jedec_dimm</code> implements a superset of the functionality of the now-deleted jedec_ts(4). Hints for jedec_ts(4) can be mechanically converted for use with <code>jedec_dimm</code>. Two changes are required:</p>
<ol> <li>In all jedec_ts(4) hints, replace “jedec_ts” with “jedec_dimm”</li> <li>In jedec_ts(4) “addr” hints, replace the TSOD DTI “0x3” with the SPD DTI “0xa”</li>
</ol>
<p>The following <a href="/docs/linux/man/1-sed/">sed</a>(1) script will perform the necessary changes:</p> <pre>sed -i &quot;.old&quot; -e 's/jedec_ts/jedec_dimm/' \
    -e '/jedec_dimm/s/addr=&quot;0x3/addr=&quot;0xa/' /boot/device.hints</pre> <h2>SEE ALSO</h2>
<p>iicbus(4), iicsmb(4), smbus(4), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>STANDARDS</h2>
<p><cite>(DDR3 SPD) JEDEC, Standard 21-C, Annex K.</cite></p>
<p><cite>(DDR3 TSOD) JEDEC, Standard 21-C, TSE2002av.</cite></p>
<p><cite>(DDR4 SPD) JEDEC, Standard 21-C, Annex L.</cite></p>
<p><cite>(DDR4 TSOD) JEDEC, Standard 21-C, TSE2004av.</cite></p> <h2>HISTORY</h2>
<p>The <code>jedec_dimm</code> driver first appeared in FreeBSD 12.0.</p> <h2>AUTHORS</h2>
<p>The <code>jedec_dimm</code> driver and this manual page were written by Ravi Pokala &lt;<a href="mailto:rpokala@freebsd.org">rpokala@freebsd.org</a>&gt;. They are both based in part on the now-deleted jedec_ts(4) driver and manual page, written by Andriy Gapon &lt;<a href="mailto:avg@FreeBSD.org">avg@FreeBSD.org</a>&gt;.</p>
