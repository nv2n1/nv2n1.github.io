---
title: "uplcom(4)"
name: "uplcom"
section: "4"
letter: "u"
url: "/docs/linux/man/4-uplcom/"
description: "uplcom – USB support for Prolific PL-2303/2303X/2303HX serial adapters driver"
---

<p><code>uplcom</code> – USB support for Prolific PL-2303/2303X/2303HX serial adapters driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device usb device ucom device uplcom</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>uplcom_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>uplcom</code> driver provides support for various serial adapters based on the Prolific PL-2303, PL-2303X and PL-2303HX USB-to-RS232 Bridge chips.</p>
<p>The device is accessed through the ucom(4) driver which makes it behave like a <a href="/docs/linux/man/4-tty/">tty</a>(4).</p> <h2>HARDWARE</h2>
<p>The <code>uplcom</code> driver supports the following devices and adapters:</p>

<ul> <li>ADLINK ND-6530 USB-Serial Adapter</li> <li>Alcatel One Touch 535/735 Phone</li> <li>Alcor AU9720 USB-RS232 Serial Adapter</li> <li>AlDiga AL-11U Modem</li> <li>Alltronix ACM003U00 Modem</li> <li>Anchor Serial adapter</li> <li>ATEN UC-232A</li> <li>BAFO BF-800 and BF-810</li> <li>Belkin F5U257</li> <li>BenQ S81 Phone</li> <li>Corega CG-USBRS232R Serial Adapter</li> <li>Cressi Edy (Seiko) Diving Computer</li> <li>ELECOM UC-SGT Serial Adapter</li> <li>HAL Corporation Crossam2+USB IR commander</li> <li>Hama USB RS-232 Serial Adapter</li> <li>Hamlet exaggerate XURS232</li> <li>HP LD220 Point-Of-Sale (POS) Display</li> <li>IOGEAR UC-232A</li> <li>I/O DATA USB-RSAQ, USB-RSAQ2, USB-RSAQ3 and USB-RSAQ5</li> <li>iTegno WM1080A GSM/GFPRS Modem</li> <li>iTegno WM2080A CDMA Modem</li> <li>Leadtek 9531 GPS</li> <li>Micromax 610U Modem</li> <li>Microsoft Palm 700WX</li> <li>Mobile Action MA-620 Infrared Adapter</li> <li>Motorola Cables</li> <li>Nokia CA-42 Cable</li> <li>OTI DKU-5 cable</li> <li>Panasonic TY-TP50P6-S flat screen</li> <li>PLX CA-42 Phone Cable</li> <li>PLANEX USB-RS232 URS-03</li> <li>Prolific Generic USB-Serial Adapters</li> <li>Prolific Pharos USB-Serial Adapter</li> <li>RATOC REX-USB60</li> <li>Radio Shack USB Serial Cable</li> <li>Sagem USB-Serial Adapter</li> <li>Samsung I330 Phone Cradle</li> <li>Sandberg USB to Serial Link (model number 133-08)</li> <li>Sanwa KB-USB2 Multimeter cable</li> <li>Siemens/BenQ EF81, SX1, X65 and X75 Mobile Phones</li> <li>Sitecom USB-Serial Adapter</li> <li>SMART Technologies USB-Serial Adapter</li> <li>Sony QN3 Phone Cable</li> <li>Sony Ericsson Datapilot</li> <li>Sony Ericsson DCU-10 and DCU-11 (Susteen) USB Cables</li> <li>SOURCENEXT KeikaiDenwa 8 (with and without charger)</li> <li>Speed Dragon USB-Serial Cable</li> <li>Syntech CPT-8001C Barcode Scanner</li> <li>TDK UHA6400 and UPA9664 USB-PHS Adapters</li> <li>TRENDnet USB to Serial Converter (TU-S9)</li> <li>Tripp-Lite U209-000-R USB-Serial Adapter</li> <li>UIC HCR331 Magnetic Stripe Card Reader</li> <li>UIC MSR206 Magnetic Stripe Card Reader</li> <li>Willcom W-SIM DD PHS terminal.(WS002IN)</li> <li>YC-Cable USB-Serial Adapter</li> <li>Zeagle N2iTion3 Diving Computer</li>
</ul> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>hw.usb.uplcom.debug</var></dt> 
<dd>Debug output level, where 0 is debugging disabled and larger values increase debug message verbosity. Default is 0.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/ttyU*</dt> 
<dd>for callin ports</dd> 
<dt>/dev/ttyU*.init</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/ttyU*.lock</dt> 
<dd>corresponding callin initial-state and lock-state devices  </dd> 
<dt>/dev/cuaU*</dt> 
<dd>for callout ports</dd> 
<dt>/dev/cuaU*.init</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/cuaU*.lock</dt> 
<dd>corresponding callout initial-state and lock-state devices</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-tty/">tty</a>(4), ucom(4), usb(4)</p> <h2>HISTORY</h2>
<p>The <code>uplcom</code> driver appeared in NetBSD 1.6. This manual page was adopted from NetBSD by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt; in April 2002.</p>
