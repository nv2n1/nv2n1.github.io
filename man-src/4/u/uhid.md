---
title: "uhid(4)"
name: "uhid"
section: "4"
letter: "u"
url: "/docs/linux/man/4-uhid/"
description: "uhid – USB generic HID support"
---

<p><code>uhid</code> – USB generic HID support</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device uhid</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>uhid_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>uhid</code> driver provides support for all HID (Human Interface Device) interfaces in USB devices that do not have a special driver.</p>
<p>The device handles the following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls:</p>
<dl> 
<dt><code>USB_GET_REPORT_ID</code> (<var>int</var>)</dt> 
<dd>Get the report identifier used by this HID report.</dd> 
<dt><code>USB_GET_REPORT_DESC</code> (<var>struct usb_gen_descriptor</var>)</dt> 
<dd>Get the HID report descriptor. Copies a maximum of <var>ugd_maxlen</var> bytes of the report descriptor data into the memory specified by <var>ugd_data</var>. Upon return <var>ugd_actlen</var> is set to the number of bytes copied. Using this descriptor the exact layout and meaning of data to/from the device can be found. The report descriptor is delivered without any processing. <pre>struct usb_gen_descriptor {
	void   *ugd_data;
	uint16_t ugd_maxlen;
	uint16_t ugd_actlen;
	uint8_t	ugd_report_type;
	...
};</pre> </dd> 
<dt><code>USB_SET_IMMED</code> (<var>int</var>)</dt> 
<dd>Sets the device in a mode where each <a href="/docs/linux/man/2-read/">read</a>(2) will return the current value of the input report. Normally a <a href="/docs/linux/man/2-read/">read</a>(2) will only return the data that the device reports on its interrupt pipe. This call may fail if the device does not support this feature.</dd> 
<dt><code>USB_GET_REPORT</code> (<var>struct usb_gen_descriptor</var>)</dt> 
<dd>Get a report from the device without waiting for data on the interrupt pipe. Copies a maximum of <var>ugd_maxlen</var> bytes of the report data into the memory specified by <var>ugd_data</var>. Upon return <var>ugd_actlen</var> is set to the number of bytes copied. The <var>ugd_report_type</var> field indicates which report is requested. It should be <code>UHID_INPUT_REPORT</code>, <code>UHID_OUTPUT_REPORT</code>, or <code>UHID_FEATURE_REPORT</code>. This call may fail if the device does not support this feature.</dd> 
<dt><code>USB_SET_REPORT</code> (<var>struct usb_gen_descriptor</var>)</dt> 
<dd>Set a report in the device. The <var>ugd_report_type</var> field indicates which report is to be set. It should be <code>UHID_INPUT_REPORT</code>, <code>UHID_OUTPUT_REPORT</code>, or <code>UHID_FEATURE_REPORT</code>. The value of the report is specified by the <var>ugd_data</var> and the <var>ugd_maxlen</var> fields. This call may fail if the device does not support this feature.</dd>
</dl>
<p>Use <a href="/docs/linux/man/2-read/">read</a>(2) to get data from the device. Data should be read in chunks of the size prescribed by the report descriptor.</p>
<p>Use <a href="/docs/linux/man/2-write/">write</a>(2) to send data to the device. Data should be written in chunks of the size prescribed by the report descriptor.</p> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>hw.usb.uhid.debug</var></dt> 
<dd>Debug output level, where 0 is debugging disabled and larger values increase debug message verbosity. Default is 0.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/uhid?</dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p>usbhidctl(1), usb(4)</p> <h2>HISTORY</h2>
<p>The <code>uhid</code> driver appeared in NetBSD 1.4. This manual page was adopted from NetBSD by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt; in April 2002.</p>
