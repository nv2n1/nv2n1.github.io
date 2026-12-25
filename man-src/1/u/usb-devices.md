---

title: "usb-devices(1)"
name: "usb-devices"
section: "1"
letter: "u"
url: "/docs/linux/man/1-usb-devices/"
description: "usb-devices – print USB device details"
---

<p>usb-devices – print USB device details</p> <h2>SYNOPSIS</h2>
<pre><code>usb-devices</code></pre><h2>DESCRIPTION</h2>
<p><b>usb-devices</b> is a shell script that can be used to display details of USB buses in the system and the devices connected to them.</p>
<p>The output of the script is similar to the <i>usb/devices</i> file available either under <i>/proc/bus</i> (if usbfs is mounted), or under <i>/sys/kernel/debug</i> (if debugfs is mounted there). The script is primarily intended to be used if the file is not available.</p>
<p>In contrast to the <i>usb/devices</i> file, this script only lists <i>active</i> interfaces (those marked with a &quot;*&quot; in the <i>usb/devices</i> file) and their endpoints.</p>
<p>Be advised that there can be differences in the way information is sorted, as well as in the format of the output.</p>
 <h2>RETURN VALUE</h2>
<p>If sysfs is not mounted, a non-zero exit code is returned.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/sys/bus/usb/devices/usb*</b></dt> 
<dd>The part of the sysfs tree the script walks through to assemble the printed information.</dd> 
<dt><b>/proc/bus/usb/devices</b></dt> 
<dd>Location where the <i>usb/devices</i> file can normally be found for Linux kernels before 2.6.31, if usbfs is mounted.</dd> 
<dt><b>/sys/kernel/debug/usb/devices</b></dt> 
<dd>Location where the <i>usb/devices</i> file can normally be found for Linux kernel 2.6.31 and later, if debugfs is mounted.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lsusb/">lsusb</a></b>(8), <b>usbview</b>(8).</p>
 <h2>AUTHORS</h2>
<p>Greg Kroah-Hartman &lt;greg@kroah.com&gt;</p>
<p>Randy Dunlap &lt;rdunlap@xenotime.net&gt;</p>
<p>Frans Pop &lt;elendil@planet.nl&gt;</p>
