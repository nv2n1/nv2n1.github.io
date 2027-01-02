---
title: "plchost(1)"
name: "plchost"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plchost/"
description: "plchost – Qualcomm Atheros Powerline Device Host Emulator"
---

<p>plchost – Qualcomm Atheros Powerline Device Host Emulator</p>
 <h2>SYNOPSIS</h2>
<pre><code>plchost [options] -N file -P file</code></pre><h2>DESCRIPTION</h2>
<p>Wait for VS_HST_ACTION.IND messages from a local device and service them as described in the QCA Firmware Technical Reference Manual. This program can be used to demonstrate or verify proper powerline device/host interaction for flash-less devices. This implementation is not production grade and will stop dead - like a bug! - when things go wrong. Consider using the Qualcomm Atheros Embedded API for real-time, production-grade applications.</p>

<p>Host emulation applies to flash-less device designs where a local host processor provides the persistent storage. The local host can provide a wide range of intelligent storage functions for a device but this program offers one. Options -<b>N</b> and -<b>P</b> name existing files that store the factory default runtime firmware and parameters, respectively. Options -<b>n</b> and -<b>p</b> name scratch files that will store user firmware and parameters, respectively. This is similiar to the standard Atheros NVRAM scheme but is not the same.</p>

<p>To use the program, connect a flash-less device to the host via ethernet then start this program with the correct filenames. The program will automatically respond to device requests to download memory configuration, firmware and/or parameters and upload firmware or and/or parameters under device control. See the Qualcomm Atheros Firmware Technical Reference Manual for more information.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>F</b>[<b>F</b>]</dt> 
<dd>Flash NVRAM once downloaded firmware has started. The same firmware and PIB are downloaded, again, using VS_WR_MOD and written to NVRAM using VS_MOD_NVM. Adding a second <b>F</b> here or another -<b>F</b> anywhere on the command line will perform a forced flash. When no NVRAM is present, normal and force flash cause the device to upload to the host. When blank or corrupted NVRAM is present, forced flash writes to NVRAM. This operation will fail when no NVRAM is present.  </dd> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>N </b><i>filename</i></dt> 
<dd>Use this fIle to download firmware when requested by the local device. The file must exist and have a valid NVM file format or it will be rejected. No assumptions are made based on filename and no filename conventions are enforced. The program will not over-write this file. This option and argument are required.  </dd> 
<dt>-<b>n </b><i>filename</i></dt> 
<dd>Use this file to store firmware uploaded from the local device. The file need not exist but an error will occur if it cannot be created or written. If firmware is uploaded to this file, it is used for subsequent firmware downloads unless the device requests a factory reset. In that case, the file specified by option -<b>N</b> is used. This option and argument are optional. If omitted then the default filename <b>user.pib</b> will be used.  </dd> 
<dt>-<b>P </b><i>filename</i></dt> 
<dd>Use this file to download parameters when requested by the local device. The file must exist and have a valid PIB file format or it will be rejected. No assumptions are made based on filename and no filename conventions are enforced. The program will not over-write this file. This option and argument are required.  </dd> 
<dt>-<b>p </b><i>filename</i></dt> 
<dd>Use this file to store parameters uploaded from the local device. The file need not exist but an error will occur if it cannot be created or written. Once parameters are uploaded to this file, it is used for subsequent parameter downloads unless the device requests a factory reset. In that case, the file specified by option -<b>P</b> is used. This option and argument are optional. If omitted then the default filename <b>user.nvm</b> will be used.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppress status messages on stderr.  </dd> 
<dt>-<b>S</b><i>filename</i></dt> 
<dd>Use this file to download the softloader when requested by the local device. The file must exist and have a valid NVM file format or it will be rejected. No assumptions are made based on filename and no filename conventions are enforced. The program will not over-write this file. This option and argument are required.  </dd> 
<dt>-<b>t </b><i>milliseconds</i></dt> 
<dd>Read timeout in milliseconds. Values range from 0 through UINT_MAX. This is the maximum time allowed for a response. The default is shown in brackets on the program menu.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print additional information on stdout. In particular, this option will print incoming and outgoing Ethernet frames on stdout.  </dd> 
<dt>-<b>?</b>, --<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>, --<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<p>None.</p>
 <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual for more information.</p>
 <h2>EXAMPLES</h2>
<p>The following command starts the host emulator. The -<b>N</b> and -<b>P</b> options are always required. Their order is not important.</p>

<p> <br/> # plchost -N test.nvm -P test.pib -n temp.nvm -p temp.pib <br/> eth1 00:B0:52:00:00:01 Waiting for Host Action Requests</p>
<p> <br/> eth1 00:B0:52:00:00:01 Host Action Request is (4) configure memory. <br/> eth1 00:B0:52:00:00:01 Write Memory (00000040:15752) <br/> eth1 00:B0:52:00:00:01 Wrote mac-release-X.nvm <br/> eth1 00:B0:52:00:00:01 Started BootLoader</p>
<p> <br/> eth1 00:B0:52:00:00:01 Host Action Request is (0) initialize device. <br/> eth1 00:B0:52:00:00:01 Write Memory (00000040:15752) <br/> eth1 00:B0:52:00:00:01 Wrote mac-release-X.nvm <br/> eth1 00:B0:52:00:00:01 Started BootLoader <br/> eth1 00:B0:52:00:00:01 Write Memory (00204000:1013952) <br/> eth1 00:B0:52:00:00:01 Wrote mac-release-X.nvm <br/> eth1 00:B0:52:00:00:01 Write Memory (01F00000:11400) <br/> eth1 00:B0:52:00:00:01 Wrote AR7400-WallAdapter-HomePlugAV_NorthAmerica.pib <br/> eth1 00:B0:52:00:00:03 Started INT7400-MAC-0-0-1008-00-63-20100227-AUTO-D</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message Entry structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>ampboot</b>(<b>1</b>), <b>amptool</b>(<b>1</b>),</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
