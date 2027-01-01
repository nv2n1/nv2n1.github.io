---
title: "arcmsr(4)"
name: "arcmsr"
section: "4"
letter: "a"
url: "/docs/linux/man/4-arcmsr/"
description: "arcmsr – Areca RAID Controller driver"
---

<p><code>arcmsr</code> – Areca RAID Controller driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device scbus device da device arcmsr</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>arcmsr_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>arcmsr</code> driver provides support for the Areca ARC-11xx, ARC-12xx, ARC-13xx, ARC-16xx and ARC-18xx series of SAS and SATA RAID controllers. These controllers feature RAID-0, 1, 3, 5, 6, and 10 and JBOD acceleration for up to 16 SATA drives. RAID level and stripe level migration, online capacity expansion, hot insertion/removal, automatic failover and rebuild, and SMART are also supported. Access to the arrays is provided via the SCSI CAM /dev/da? device nodes. A management interface is also present via the /dev/arcmsr? device node. Management tools for i386 and amd64 are available from Areca.</p> <h2>HARDWARE</h2>
<p>The <code>arcmsr</code> driver supports the following cards:</p>

<ul> <li>ARC-1110</li> <li>ARC-1120</li> <li>ARC-1130</li> <li>ARC-1160</li> <li>ARC-1170</li> <li>ARC-1110ML</li> <li>ARC-1120ML</li> <li>ARC-1130ML</li> <li>ARC-1160ML</li> <li>ARC-1200</li> <li>ARC-1201</li> <li>ARC-1203</li> <li>ARC-1210</li> <li>ARC-1212</li> <li>ARC-1213</li> <li>ARC-1214</li> <li>ARC-1216</li> <li>ARC-1220</li> <li>ARC-1222</li> <li>ARC-1223</li> <li>ARC-1224</li> <li>ARC-1226</li> <li>ARC-1230</li> <li>ARC-1231</li> <li>ARC-1260</li> <li>ARC-1261</li> <li>ARC-1270</li> <li>ARC-1280</li> <li>ARC-1210ML</li> <li>ARC-1220ML</li> <li>ARC-1231ML</li> <li>ARC-1261ML</li> <li>ARC-1280ML</li> <li>ARC-1380</li> <li>ARC-1381</li> <li>ARC-1680</li> <li>ARC-1681</li> <li>ARC-1880</li> <li>ARC-1882</li> <li>ARC-1883</li> <li>ARC-1884</li>
</ul> <h2>FILES</h2>
<dl> 
<dt>/dev/da?</dt> 
<dd>Array block device</dd> 
<dt>/dev/arcmsr?</dt> 
<dd>Management interface</dd>
</dl> <h2>SEE ALSO</h2>
<p>da(4), scbus(4)</p> <h2>HISTORY</h2>
<p>The <code>arcmsr</code> driver first appeared in FreeBSD 5.4.</p> <h2>AUTHORS</h2>
<p>The driver was written by Erich Chen &lt;<a href="mailto:erich@areca.com.tw">erich@areca.com.tw</a>&gt;.</p> <h2>BUGS</h2>
<p>The driver has been tested on i386 and amd64. It likely requires additional work to function on big-endian architectures.</p>
