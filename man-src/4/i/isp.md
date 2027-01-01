---
title: "isp(4)"
name: "isp"
section: "4"
letter: "i"
url: "/docs/linux/man/4-isp/"
description: "isp – Qlogic based SPI and FibreChannel SCSI Host Adapters"
---

<p><code>isp</code> – Qlogic based SPI and FibreChannel SCSI Host Adapters</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device scbus device isp device ispfw</p><p>Alternatively, to load the driver as a module at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>isp_load="YES"
ispfw_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>This driver provides access to SPI or FibreChannel SCSI devices.</p>
<p>SPI supports initiator mode for Ultra SCSI and wide mode transactions for SCSI, Ultra2 LVD (1080, 1280), and Ultra3 LVD (10160, 12160).</p>
<p>Fibre Channel supports initiator and target modes of FCP SCSI profile, utilizing Class 3 and Class 2 (2200 and later) connections. Support is available for Public and Private loops, Point-to-Point and Fabric connections.</p>
<p>FC-Tape is supported on 4Gb (2400) and newer controllers. FC-Tape is highly recommended for connections to tape drives that support it. It encompasses four elements from the T-10 FCP-4 specification:</p>
<ul> <li>Precise Delivery of Commands</li> <li>Confirmed Completion of FCP I/O Operations</li> <li>Retransmission of Unsuccessfully Transmitted IUs</li> <li>Task Retry Identification</li>
</ul>
<p>Together these features allow for link level error recovery with tape devices. Without it, an initiator cannot, for instance, tell whether a tape write command that has timed out resulted in all, part or none of the data going to the tape drive. FC-Tape is automatically enabled when connecting controller that supports it to a target that supports it. It may be disabled using configuration and hint options described below.</p> <h2>FIRMWARE</h2>
<p>Firmware loading is supported if the ispfw(4) module is loaded. It is strongly recommended that you use the firmware available from ispfw(4) as it is the most likely to have been tested with this driver.</p> <h2>HARDWARE</h2>
<p>Cards supported by the <code>isp</code> driver include:</p> <dl> 
<dt>Qlogic 1000</dt> 
<dd>Fast Wide, Ultra Fast Wide cards, Single Ended or Differential SBus cards.</dd> 
<dt>Qlogic 1020</dt> 
<dd>Fast Wide and Differential Fast Wide SCSI PCI cards.</dd> 
<dt>Qlogic 1040</dt> 
<dd>Ultra Wide and Differential Ultra Wide SCSI PCI cards. Also known as the DEC KZPBA-CA (single ended) and KZPBA-CB (HVD differential).</dd> 
<dt>Qlogic 1080</dt> 
<dd>LVD Ultra2 Wide SCSI PCI cards.</dd> 
<dt>Qlogic 10160</dt> 
<dd>LVD Ultra3 Wide SCSI PCI cards.</dd> 
<dt>Qlogic 1240</dt> 
<dd>Dual Bus Ultra Wide and Differential Ultra Wide SCSI PCI cards.</dd> 
<dt>Qlogic 1280</dt> 
<dd>Dual Bus LVD Ultra2 Wide SCSI PCI cards.</dd> 
<dt>Qlogic 12160</dt> 
<dd>Dual Bus LVD Ultra3 Wide SCSI PCI cards.</dd> 
<dt>Qlogic 210X</dt> 
<dd>Copper and Optical Fibre Channel Arbitrated Loop PCI cards (single, dual).</dd> 
<dt>Qlogic 220X</dt> 
<dd>Copper and Optical Fibre Channel Arbitrated Loop PCI cards (single, dual, quad).</dd> 
<dt>Qlogic 2300</dt> 
<dd>Optical 2Gb Fibre Channel PCI cards.</dd> 
<dt>Qlogic 2312</dt> 
<dd>Optical 2Gb Fibre Channel PCI cards.</dd> 
<dt>Qlogic 234X</dt> 
<dd>Optical 2Gb Fibre Channel PCI cards (2312 chipset, single and dual attach).</dd> 
<dt>Qlogic 2322</dt> 
<dd>Optical 2Gb Fibre Channel PCIe cards.</dd> 
<dt>Qlogic 200</dt> 
<dd>Dell branded version of the QLogic 2312.</dd> 
<dt>Qlogic 2422</dt> 
<dd>Optical 4Gb Fibre Channel PCI cards.</dd> 
<dt>Qlogic 246x (aka 2432)</dt> 
<dd>Optical 4Gb Fibre Channel PCIe cards.</dd> 
<dt>Qlogic 256x (aka 2532)</dt> 
<dd>Optical 8Gb Fibre Channel PCIe cards.</dd> 
<dt>Qlogic 267x/836x (aka 2031/8031)</dt> 
<dd>Optical 16Gb FC/FCoE PCIe cards.</dd> 
<dt>Qlogic 2690/2692/2694 (aka 2684/2692)</dt> 
<dd>Optical 16Gb Fibre Channel PCIe cards.</dd> 
<dt>Qlogic 2740/2742/2764 (aka 2722/2714)</dt> 
<dd>Optical 32Gb Fibre Channel PCIe cards.</dd>
</dl> <h2>CONFIGURATION OPTIONS</h2>
<p>Target mode support for Fibre Channel adapters may be enabled with the</p>
<p><code>options ISP_TARGET_MODE</code></p>
<p>option.</p>
<p>To disable FC-Tape, use the following configuration option:</p>
<p><code>options ISP_FCTAPE_OFF</code></p>
<p>Note that even if the ISP_FCTAPE_OFF option is used, it may be overridden by the fctape hint described below.</p> <h2>BOOT OPTIONS</h2>
<p>The following options are switchable by setting values in /boot/device.hints.</p>
<p>They are:</p>
<dl> 
<dt><var>hint.isp.</var><var>N</var><var>.msi</var></dt> 
<dd>Limit on number of Message Signaled Interrupts (MSI) to be used.</dd> 
<dt><var>hint.isp.</var><var>N</var><var>.msix</var></dt> 
<dd>Limit on number of Extended Message Signaled Interrupts (MSI-X) to be used.</dd> 
<dt><var>hint.isp.</var><var>N</var><var>.fwload_disable</var></dt> 
<dd>A hint value to disable loading of firmware ispfw(4).</dd> 
<dt><var>hint.isp.</var><var>N</var><var>.ignore_nvram</var></dt> 
<dd>A hint value to ignore board NVRAM settings for. Otherwise use NVRAM settings.</dd> 
<dt><var>hint.isp.</var><var>N</var><var>.fullduplex</var></dt> 
<dd>A hint value to set full duplex mode.</dd> 
<dt><var>hint.isp.</var><var>N</var><var>.topology</var></dt> 
<dd>A hint value to select topology of connection. Supported values are:  <dl> 
<dt><code>lport</code></dt> 
<dd>Prefer loopback and fallback to point to point.</dd> 
<dt><code>nport</code></dt> 
<dd>Prefer point to point and fallback to loopback.</dd> 
<dt><code>lport-only</code></dt> 
<dd>Loopback only.</dd> 
<dt><code>nport-only</code></dt> 
<dd>Point to point only.</dd> </dl> </dd> 
<dt><var>hint.isp.</var><var>N</var><var>.portwwn</var></dt> 
<dd>This should be the full 64 bit World Wide Port Name you would like to use, overriding the value in NVRAM for the card.</dd> 
<dt><var>hint.isp.</var><var>N</var><var>.nodewwn</var></dt> 
<dd>This should be the full 64 bit World Wide Node Name you would like to use, overriding the value in NVRAM for the card.</dd> 
<dt><var>hint.isp.</var><var>N</var><var>.iid</var></dt> 
<dd>A hint to override or set the Initiator ID or Loop ID. For Fibre Channel cards in Local Loop topologies it is <var>strongly</var> recommended that you set this value to non-zero.</dd> 
<dt><var>hint.isp.</var><var>N</var><var>.role</var></dt> 
<dd>A hint to define default role for isp instance (0 -- none, 1 -- target, 2 -- initiator, 3 -- both).</dd> 
<dt><var>hint.isp.</var><var>N</var><var>.debug</var></dt> 
<dd>A hint value for a driver debug level (see the file /usr/src/sys/dev/isp/ispvar.h for the values.</dd> 
<dt><var>hint.isp.</var><var>N</var><var>.vports</var></dt> 
<dd>A hint to create specified number of additional virtual ports.</dd> 
<dt><var>hint.isp.</var><var>N</var><var>.nofctape</var></dt> 
<dd>Set this to 1 to disable FC-Tape operation on the given isp instance.</dd> 
<dt><var>hint.isp.</var><var>N</var><var>.fctape</var></dt> 
<dd>Set this to 1 to enable FC-Tape operation on the given isp instance for targets that support it.</dd>
</dl> <h2>SYSCTL OPTIONS</h2>
<dl> 
<dt><var>dev.isp.</var><var>N</var><var>.loop_down_limit</var></dt> 
<dd>This value says how long to wait in seconds after loop has gone down before giving up and expiring all of the devices that were visible. The default is 300 seconds (5 minutes). A separate (nonadjustable) timeout is used when booting to not stop booting on lack of FC connectivity.</dd> 
<dt><var>dev.isp.</var><var>N</var><var>.gone_device_time</var></dt> 
<dd>This value says how long to wait for devices to reappear if they (temporarily) disappear due to loop or fabric events. While this timeout is running, I/O to those devices will simply be held.</dd> 
<dt><var>dev.isp.</var><var>N</var><var>.use_gff_id</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.isp.</var><var>N</var><var>.use_gft_id</var></dt> 
<dd>Setting those options to 0 allows to disable use of GFF_ID and GFT_ID SNS requests during FC fabric scan. It may be useful if switch does not implement them correctly, preventing some devices from being found. Disabling them may cause unneeded logins to ports not supporting target role or even FCP at all. The default is 1 (enabled).</dd> 
<dt><var>dev.isp.</var><var>N</var><var>.wwnn</var></dt> 
<dd>This is the readonly World Wide Node Name value for this port.</dd> 
<dt><var>dev.isp.</var><var>N</var><var>.wwpn</var></dt> 
<dd>This is the readonly World Wide Port Name value for this port.</dd>
</dl> <h2>SEE ALSO</h2>
<p>da(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ispfw(4), sa(4), scsi(4), gmultipath(8)</p> <h2>AUTHORS</h2>
<p>The <code>isp</code> driver was written by Matthew Jacob originally for NetBSD at NASA/Ames Research Center. Later improvement was done by <br/> Alexander Motin &lt;<a href="mailto:mav@FreeBSD.org">mav@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The driver currently ignores some NVRAM settings.</p>
<p>Fabric support for 2100 cards has been so problematic, and these cards are so old now that it is just not worth your time to try it.</p>
