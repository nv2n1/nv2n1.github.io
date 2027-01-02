---
title: "plchostd(1)"
name: "plchostd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plchostd/"
description: "plchostd – Qualcomm Atheros PLC Host Daemon"
---

<p>plchostd – Qualcomm Atheros PLC Host Daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>plchostd [options] -N nvmfile -P pibfile</code></pre><h2>DESCRIPTION</h2>
<p>Wait for VS_HST_ACTION.IND messages from a local device and service them as described in the Qualcomm Atheros Firmware Technical Reference Manual for powerline devices. Unlike programs <b>int6khost</b> and <b>int64host</b>, this program uses operating system features available on POSIX, Unix, BSD and Linux systems but not available on Microsoft or VxWorks systems.</p>

<p>To use the program, connect a flash-less device to the host via ethernet then start this program with the correct filenames. The program will automatically respond to device requests to download memory configuration, firmware and/or parameters and upload firmware or and/or parameters under device control. See the Qualcomm Atheros Firmware Technical Reference Manual for more information.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this interface and only reponses received via this interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>N </b><i>nvmfile</i></dt> 
<dd>The file containing the firmware chain used to boot and flash the device. The file must exist and have a valid NVM file format or it will be rejected. No assumptions are made based on filename and no filename conventions are enforced. The program will not over-write this file. This option and argument are required.  </dd> 
<dt>-<b>n </b><i>filename</i></dt> 
<dd>Use this file to store firmware uploaded from the local device. The file need not exist but an error will occur if it cannot be created or written. If firmware is uploaded to this file, it is used for subsequent firmware downloads unless the device requests a factory reset. In that case, the file specified by option -<b>N</b> is used. This option and argument are optional. If omitted then the default filename <b>host.pib</b> will be used.  </dd> 
<dt>-<b>P </b><i>pibfile</i></dt> 
<dd>The file containing the parameter chain used to boot and flash the device. The file must exist and have a valid PIB file format or it will be rejected. No assumptions are made based on filename and no filename conventions are enforced. The program will not over-write this file. This option and argument are required.  </dd> 
<dt>-<b>p </b><i>filename</i></dt> 
<dd>Use this file to store parameters uploaded from the local device. The file need not exist but an error will occur if it cannot be created or written. Once parameters are uploaded to this file, it is used for subsequent parameter downloads unless the device requests a factory reset. In that case, the file specified by option -<b>P</b> is used. This option and argument are optional. If omitted then the default filename <b>host.nvm</b> will be used.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppress status messages on stderr.  </dd> 
<dt>-<b>s </b><i>pathname</i></dt> 
<dd>The server socket pathname. Automatically open this Unix socket and post event information to it for the benefit of other host processes.  </dd> 
<dt>-<b>S </b><i>filename</i></dt> 
<dd>The file containing the softloader chain used to flash the device. The presence of this file causes the device to be flashed once it has booted. The file must exist and have a valid PIB file format or it will be rejected. No assumptions are made based on filename and no filename conventions are enforced. The program will not over-write this file. This option and argument are required.  </dd> 
<dt>-<b>t </b><i>timeout</i></dt> 
<dd>Read timeout in milliseconds. Values range from 0 through UINT_MAX. This is the maximum time allowed for a response. The default is shown in brackets on the program menu.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print additional information on stdout. In particular, this option will print incoming and outgoing Ethernet frames on stdout.  </dd> 
<dt>-<b>w </b><i>wakeup</i></dt> 
<dd>Wakeup time in seconds. If no VS_HST_ACTION.IND message is received within this time period then the process will wakeup and perform periodic functions such as posting network topography to the server socket specified by option <b>-s</b>.  </dd> 
<dt>-<b>?</b>, --<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>, --<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<p>None.</p>
 <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual for more information.</p>
 <h2>EXAMPLES</h2>
<p>The following example starts the host server. The -<b>N</b> and -<b>P</b> options are always required. Option order is not important. Control does not return to the console until the program is terminated by the user using CTRL-C or another command line interrupt.</p>

<p> <br/> # plchostd -N test.nvm -P test.pib -n temp.nvm -p temp.pib</p>

<p>The next example does the same but spawns the program as an independent process and returns control to the console. In this case, that process must be terminated or killed using an appropriate command such ad <b>kill</b>.</p>

<p> <br/> # plchostd -N test.nvm -P test.pib -n temp.nvm -p temp.pib -d</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message Entry structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>int64host</b>(<b>1</b>), <b>int6k</b>(<b>1</b>), <b>int6kboot</b>(<b>1</b>), <b>int6khost</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
