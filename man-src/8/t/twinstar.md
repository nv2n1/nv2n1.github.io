---
title: "twinstar(8)"
name: "twinstar"
section: "8"
letter: "t"
url: "/docs/linux/man/8-twinstar/"
description: "twinstar – Control the Twinstar feature of a Xorcom Astribank"
---

<p>twinstar – Control the Twinstar feature of a Xorcom Astribank</p> <h2>SYNOPSIS</h2>
<pre><code>twinstar {status|jump|enable-wd|disable-wd|ports}</code></pre><h2>DESCRIPTION</h2>
<p><b>twinstar</b> is a tool to control the Twinstar (dual USB port) of a Xorcom Astribank. There is a single and mandatory argument which is the command to run. That command operates on all the Astribanks connected to the system.</p>
<p>Technically all the commands are implemented using Dahdi::Xpp::Mpp which in turn uses astribank_tool. Thus using thus tool will require root permissions or otherwise read/write permissions to the USB device.</p>
<p>The twinstar may be in <i>watchdog mode</i>, which means that it will jump to the remote host if it loses contact with the local host. This can happen if the machine is powered down or hangs or even if the xpp drivers are unloaded. Which is why the standard twinstar scripts put the Astribanks in twinstar mode on startup and remove it on normal shutdown.</p>
<p>An Astribank will only jump to the other host (either if asked explicitly or by the watchdog) only if there is a different Astribank connected to the other port and running. Which is why all of this has no effect on systems that don't need this functionality.</p>
<p>The command are:</p> <h3>status</h3>
<p>Shows the current status of all Astribanks. Note that it only shows Astribanks whose current active USB port is the one connected to this computer.</p>
<p>Example output:</p>

<pre> DEVICE          PORT       WATCHDOG        POWER0     POWER1
 usb:001/010     0          on              yes        yes
 usb:001/011     0          on              yes        yes
</pre>
<p>For each Astribank on the system that has Twinstar support we get:</p>
<dl> 
<dt>Device</dt> 
<dd>The address of the device. This is the bus address, e.g. the address you see in lsusb / dahdi_hardware.</dd> 
<dt>Port</dt> 
<dd>The active USB port on the Astribank. This should be always '0' on the master and always 1 on the slave.</dd> 
<dt>Watchdog</dt> 
<dd><i>on</i> if the watchdog is triggered in the Atribank or <i>off</i> otherwise.</dd> 
<dt>Power0, Power1</dt> 
<dd>Shows which ports of this Astribank are connected to a USB port of a running computer. This only shows whether or not the USB host provides power.</dd>
</dl> <h3>ports</h3>
<p>Shows the same 'Port' column of the <b>status</b> command.</p> <h3>jump</h3>
<p>Command all the Astribanks to jump to the other port. This works regardless the watchdog mode is enabled or not. But requires that there is power on the other port.</p> <h3>enable-wd</h3>
<p>Enables watchdog mode.</p> <h3>disable-wd</h3>
<p>Disables watchdog mode.</p> <h2>FILES</h2>
<p><b>twinstar</b> mostly uses astribank_tool which in turn mostly uses USB files under /dev/bus/usb .</p>
