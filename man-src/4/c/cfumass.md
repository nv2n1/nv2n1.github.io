---
title: "cfumass(4)"
name: "cfumass"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cfumass/"
description: "cfumass – USB device side support for Mass Storage Class Transport"
---

<p><code>cfumass</code> – USB device side support for Mass Storage Class Transport</p> <h2>SYNOPSIS</h2>
<p>This driver can be compiled into the kernel by placing these lines in the kernel configuration file:</p><p>device usb device usb_template device ctl device cfumass</p><p>The driver module can also be loaded at boot by adding this line to <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>cfumass_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>cfumass</code> driver provides device side support for emulating an USB mass storage device compliant with the USB Mass Storage Class Bulk-Only (BBB) Transport specification, implemented as a ctl(4) frontend driver.</p>
<p>To use <code>cfumass</code>:</p>
<ul> <li>cfumass(4) must be loaded as a module or compiled into the kernel.</li> <li>The USB Mass Storage template must be chosen by setting the <var>hw.usb.template</var> sysctl to 0.</li> <li>The USB OTG port must be working in USB device-side mode. This happens automatically upon connection to a USB host.</li> <li>There must be a ctl(4) LUN configured for the cfumass port.</li>
</ul>
<p>Upon loading, the driver creates a ctl(4) port named cfumass, presenting the first LUN mapped for that port - usually LUN 0 - to the USB host. See ctl.conf(5) and ctld(8) for details on configuring the LUN. See the <code>cfumass_enable</code> and <code>cfumass_dir</code> <a href="/docs/linux/man/8-rc/">rc</a>(8) variables in rc.conf(5) for an automated way to configure it at boot.</p> <h2>SYSCTL VARIABLES</h2>
<p>These variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>hw.usb.cfumass.debug</var></dt> 
<dd>Verbosity level for log messages from the <code>cfumass</code> driver. Set to 0 to disable logging or 1 to warn about potential problems. Larger values enable debugging output. Defaults to 1.</dd> 
<dt><var>hw.usb.cfumass.ignore_stop</var></dt> 
<dd>Ignore START STOP UNIT SCSI commands with START and LOEJ bits cleared. Some initiators send that command to stop the target when the user attempts to gracefully eject the drive, but fail to start it when the drive is reconnected. Set to 0 to handle the command in a standards-compliant way, 1 to ignore it and log a warning, or 2 to ignore it silently. Defaults to 1.</dd> 
<dt><var>hw.usb.cfumass.max_lun</var></dt> 
<dd>Max LUN number to report to the initiator (USB host). Must be between 0 and 15. Some initiators incorrectly handle values larger than 0. Defaults to 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ctl(4), umass(4), usb(4), usb_template(4), ctl.conf(5), ctld(8)</p> <h2>HISTORY</h2>
<p>The <code>cfumass</code> driver first appeared in FreeBSD 11.1.</p> <h2>AUTHORS</h2>
<p>The <code>cfumass</code> driver was developed by Edward Tomasz Napierala &lt;<a href="mailto:trasz@FreeBSD.org">trasz@FreeBSD.org</a>&gt; under sponsorship from the FreeBSD Foundation.</p>
