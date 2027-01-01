---
title: "pmspcv(4)"
name: "pmspcv"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pmspcv/"
description: "pms – PMC-Sierra PM8001/8081/8088/8089/8074/8076/8077 SAS/SATA HBA Controller driver"
---

<p><code>pms</code> – PMC-Sierra PM8001/8081/8088/8089/8074/8076/8077 SAS/SATA HBA Controller driver</p> <h2>SYNOPSIS</h2>
<p>To compile the driver into the kernel, place the following line in the kernel configuration file:</p><p>device pmspcv</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>pmspcv_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>pms</code> driver provides support for the PMC-Sierra PM8001/8081/8088/8089/8074/8076/8077 range of SAS/SATA HBA controllers.</p> <h2>HARDWARE</h2>
<p>The <code>pms</code> driver supports the following hardware:</p>

<ul> <li>Tachyon TS Fibre Channel Card</li> <li>Tachyon TL Fibre Channel Card</li> <li>Tachyon XL2 Fibre Channel Card</li> <li>Tachyon DX2 Fibre Channel Card</li> <li>Tachyon DX2+ Fibre Channel Card</li> <li>Tachyon DX4+ Fibre Channel Card</li> <li>Tachyon QX2 Fibre Channel Card</li> <li>Tachyon QX4 Fibre Channel Card</li> <li>Tachyon DE4 Fibre Channel Card</li> <li>Tachyon QE4 Fibre Channel Card</li> <li>Tachyon XL10 Fibre Channel Card</li> <li>PMC Sierra SPC SAS-SATA Card</li> <li>PMC Sierra SPC-V SAS-SATA Card</li> <li>PMC Sierra SPC-VE SAS-SATA Card</li> <li>PMC Sierra SPC-V 16 Port SAS-SATA Card</li> <li>PMC Sierra SPC-VE 16 Port SAS-SATA Card</li> <li>PMC Sierra SPC-V SAS-SATA Card 12Gig</li> <li>PMC Sierra SPC-VE SAS-SATA Card 12Gig</li> <li>PMC Sierra SPC-V 16 Port SAS-SATA Card 12Gig</li> <li>PMC Sierra SPC-VE 16 Port SAS-SATA Card 12Gig</li> <li>Adaptec Hialeah 4/8 Port SAS-SATA HBA Card 6Gig</li> <li>Adaptec Hialeah 4/8 Port SAS-SATA RAID Card 6Gig</li> <li>Adaptec Hialeah 8/16 Port SAS-SATA HBA Card 6Gig</li> <li>Adaptec Hialeah 8/16 Port SAS-SATA RAID Card 6Gig</li> <li>Adaptec Hialeah 8/16 Port SAS-SATA HBA Encryption Card 6Gig</li> <li>Adaptec Hialeah 8/16 Port SAS-SATA RAID Encryption Card 6Gig</li> <li>Adaptec Delray 8 Port SAS-SATA HBA Card 12Gig</li> <li>Adaptec Delray 8 Port SAS-SATA HBA Encryption Card 12Gig</li> <li>Adaptec Delray 16 Port SAS-SATA HBA Card 12Gig</li> <li>Adaptec Delray 16 Port SAS-SATA HBA Encryption Card 12Gig</li>
</ul> <h2>SEE ALSO</h2>
<p>cam(4), camcontrol(8)</p> <h2>HISTORY</h2>
<p>The <code>pms</code> device driver first appeared in FreeBSD 10.2.</p>
