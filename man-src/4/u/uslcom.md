---
title: "uslcom(4)"
name: "uslcom"
section: "4"
letter: "u"
url: "/docs/linux/man/4-uslcom/"
description: "uslcom – Silicon Laboratories CP2101/CP2102/CP2103/CP2104/CP2105 based USB serial adapter"
---

<p><code>uslcom</code> – Silicon Laboratories CP2101/CP2102/CP2103/CP2104/CP2105 based USB serial adapter</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device usb device ucom device uslcom</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>uslcom_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>uslcom</code> driver supports Silicon Laboratories CP2101/CP2102/CP2103/CP2104/CP2105 based USB serial adapters.</p>
<p>The datasheets for the CP2101/CP2102/CP2103 list the maximum supported baud rate as 921,600. Empirical testing has shown that the rates 1,228,800 and 1,843,200 also work, at least on some hardware, so the driver allows setting those rates.</p> <h2>HARDWARE</h2>
<p>The following devices should work with the <code>uslcom</code> driver:</p>

<ul> <li>AC-Services CAN, CIS-IBUS, IBUS and OBD interfaces</li> <li>Aerocomm Radio</li> <li>AKTACOM ACE-1001 cable</li> <li>AMBER Wireless AMB2560</li> <li>Arkham DS-101 Adapter</li> <li>Argussoft ISP</li> <li>Arygon Technologies Mifare RFID Reader</li> <li>AVIT Research USB-TTL interface</li> <li>B&amp;G H3000 Data Cable</li> <li>Balluff RFID reader</li> <li>Baltech card reader</li> <li>BEI USB VCP Sensor</li> <li>Burnside Telecom Desktop Mobile</li> <li>chip45.com Crumb128 module</li> <li>Clipsal 5000CT2, 5500PACA, 5500PCU, 560884, 5800PC, C5000CT2 and L51xx C-Bus Home Automation products</li> <li>Commander 2 EDGE(GSM) Modem</li> <li>Cygnal Fasttrax GPS and Debug adapter</li> <li>DataApex MultiCOM USB to RS232 converter</li> <li>Degree Controls USB adapter</li> <li>DekTec DTA Plus VHF/UHF Booster</li> <li>Dell DW700 GPS Receiver</li> <li>Digianswer ZigBee/802.15.4 MAC</li> <li>Dynastream ANT Development kits</li> <li>Elan USBcount50, USBscope50, USBpulse100 and USBwave12</li> <li>ELV USB-I2C interface</li> <li>EMS C1007 HF RFID controller</li> <li>Festo CPX-USB and CMSP interfaces</li> <li>Gemalto Prox-PU/CU contactless card reader</li> <li>Helicomm IP-Link 1220-DVM</li> <li>IMS USB-RS422 adapter</li> <li>Infinity GPS-MIC-1 Radio Monophone</li> <li>INSYS Modem</li> <li>IRZ SG-10 and MC35pu GSM/GPRS Modems</li> <li>Jablotron PC-60B</li> <li>Kamstrup M-Bus Master MultiPort 250D and Optical Eye/3 wire utility meter interfaces</li> <li>Kyocera GPS</li> <li>Link Instruments MS-019 and MS-028 Oscilloscope/Logic Analyzer/Pattern Generators</li> <li>Lipowsky Baby-JTAG, Baby-LIN and HARP-1</li> <li>MEI CashFlow SC and Series 2000 cash acceptors</li> <li>MJS USB-TOSLINK Adapter</li> <li>MobiData GPRS USB Modems</li> <li>MSD DashHawk</li> <li>Multiplex RC adapter</li> <li>Optris MSpro LT Thermometer</li> <li>Owen AC4 USB-RS485 converter</li> <li>Pirelli DP-L10 SIP phone</li> <li>PLX CA-42 Phone cable</li> <li>Pololu USB to Serial</li> <li>Procyon AVS Mind Machine</li> <li>Renesas RX-Stick for RX610</li> <li>Siemens MC60 Cable</li> <li>Silicon Laboratories generic CP2101/CP2102/CP2103/CP2104/CP2105 chips</li> <li>Software Bisque Paramount ME</li> <li>SPORTident BSM7-D USB</li> <li>Suunto Sports Instrument</li> <li>Syntech CipherLab USB Barcode Scanner</li> <li>T-Com TC 300 SIP phone</li> <li>Tams Master Easy Control</li> <li>Telegesis ETRX2USB</li> <li>Timewave HamLinkUSB</li> <li>Tracient RFID Reader</li> <li>Track Systems Traqmate</li> <li>Vaisala USB Instrument cable</li> <li>VStabi Controller</li> <li>WAGO 750-923 USB Service Cable</li> <li>WaveSense Jazz Blood Glucose Meter</li> <li>WIENER Plein &amp; Baus CML Data Logger, RCM Remote, and PL512 and MPOD PSUs</li> <li>WMR RIGblaster Plug&amp;Play and RIGtalk RT1</li> <li>Zephyr Bioharness</li>
</ul> <h2>FILES</h2>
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
<p>The <code>uslcom</code> device driver first appeared in OpenBSD 4.0. The first FreeBSD release to include it was FreeBSD 7.1.</p> <h2>AUTHORS</h2>
<p>The <code>uslcom</code> driver was written by Jonathan Gray &lt;<a href="mailto:jsg@openbsd.org">jsg@openbsd.org</a>&gt;.</p>
