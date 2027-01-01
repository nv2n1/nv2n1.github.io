---
title: "udl(4)"
name: "udl"
section: "4"
letter: "u"
url: "/docs/linux/man/4-udl/"
description: "udl – DisplayLink DL-120 / DL-160 USB display devices"
---

<p><code>udl</code> – DisplayLink DL-120 / DL-160 USB display devices</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device udl</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>udl_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>udl</code> driver supports USB display devices based on the DisplayLink DL-120 / DL-160 graphic chip.</p> <h2>HARDWARE</h2>
<p>The following devices should work:</p>
 <dl> 
<dt>Century Corp. Japan Plus One LCD-8000U</dt> <dd style="width: auto;"> </dd> 
<dt>Century Corp. Japan Plus One LCD-4300U</dt> <dd style="width: auto;"> </dd> 
<dt>DisplayLink USB to DVI</dt> <dd style="width: auto;"> </dd> 
<dt>ForwardVideo EasyCAP008 USB to DVI</dt> <dd style="width: auto;"> </dd> 
<dt>HP USB 2.0 Docking Station (FQ834)</dt> <dd style="width: auto;"> </dd> 
<dt>HP USB Graphics Adapter (NL571)</dt> <dd style="width: auto;"> </dd> 
<dt>IOGEAR USB 2.0 External DVI (GUC2020)</dt> <dd style="width: auto;"> </dd> 
<dt>Koenig CMP-USBVGA10 and CMP-USBVGA11</dt> <dd style="width: auto;"> </dd> 
<dt>Lenovo 45K5296 USB to DVI</dt> <dd style="width: auto;"> </dd> 
<dt>Lenovo ThinkVision LT1421</dt> <dd style="width: auto;"> </dd> 
<dt>Lilliput UM-70</dt> <dd style="width: auto;"> </dd> 
<dt>Nanovision MiMo UM-710 and UM-740</dt> <dd style="width: auto;"> </dd> 
<dt>Rextron VCUD60 USB to DVI</dt> <dd style="width: auto;"> </dd> 
<dt>Samsung LD220</dt> <dd style="width: auto;"> </dd> 
<dt>StarTech CONV-USB2DVI</dt> <dd style="width: auto;"> </dd> 
<dt>Sunweit USB to DVI</dt> <dd style="width: auto;"> </dd> 
<dt>Unitek Y-2240 USB to DVI</dt> <dd style="width: auto;"> </dd> 
<dt>VideoHome NBdock1920</dt> <dd style="width: auto;"> </dd> 
<dt>i-tec USB 2.0 Docking Station (USBDVIDOCK)</dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p>usb(4)</p>
