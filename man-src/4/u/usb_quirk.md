---
title: "usb_quirk(4)"
name: "usb_quirk"
section: "4"
letter: "u"
url: "/docs/linux/man/4-usb_quirk/"
description: "usb_quirk – USB quirks module"
---

<p><code>usb_quirk</code> – USB quirks module</p> <h2>SYNOPSIS</h2>
<p>To compile this module into the kernel, place the following line in your kernel configuration file:</p><p>device usb</p><p>Alternatively, to load the module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>usb_quirk_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>usb_quirk</code> module provides support for dynamically adding and removing quirks for USB devices with usbconfig(8).</p> <h2>General quirks:</h2>
<dl> 
<dt>UQ_AUDIO_SWAP_LR</dt> 
<dd>swap left and right channels</dd> 
<dt>UQ_AU_INP_ASYNC</dt> 
<dd>input is async despite claim of adaptive</dd> 
<dt>UQ_AU_NO_FRAC</dt> 
<dd>do not adjust for fractional samples</dd> 
<dt>UQ_AU_NO_XU</dt> 
<dd>audio device has broken extension unit</dd> 
<dt>UQ_AU_VENDOR_CLASS</dt> 
<dd>audio device uses vendor class to identify itself</dd> 
<dt>UQ_AU_SET_SPDIF_CM6206</dt> 
<dd>audio device needs special programming to enable S/PDIF audio output</dd> 
<dt>UQ_BAD_ADC</dt> 
<dd>bad audio spec version number</dd> 
<dt>UQ_BAD_AUDIO</dt> 
<dd>device claims audio class, but is not</dd> 
<dt>UQ_BROKEN_BIDIR</dt> 
<dd>printer has broken bidir mode</dd> 
<dt>UQ_BUS_POWERED</dt> 
<dd>device is bus powered, despite claim</dd> 
<dt>UQ_HID_IGNORE</dt> 
<dd>device should be ignored by hid class</dd> 
<dt>UQ_KBD_IGNORE</dt> 
<dd>device should be ignored by kbd class</dd> 
<dt>UQ_KBD_BOOTPROTO</dt> 
<dd>device should set the boot protocol</dd> 
<dt>UQ_UMS_IGNORE</dt> 
<dd>device should be ignored by ums class</dd> 
<dt>UQ_MS_BAD_CLASS</dt> 
<dd>does not identify properly</dd> 
<dt>UQ_MS_LEADING_BYTE</dt> 
<dd>mouse sends an unknown leading byte</dd> 
<dt>UQ_MS_REVZ</dt> 
<dd>mouse has Z-axis reversed</dd> 
<dt>UQ_NO_STRINGS</dt> 
<dd>string descriptors are broken</dd> 
<dt>UQ_POWER_CLAIM</dt> 
<dd>hub lies about power status</dd> 
<dt>UQ_SPUR_BUT_UP</dt> 
<dd>spurious mouse button up events</dd> 
<dt>UQ_SWAP_UNICODE</dt> 
<dd>has some Unicode strings swapped</dd> 
<dt>UQ_CFG_INDEX_1</dt> 
<dd>select configuration index 1 by default</dd> 
<dt>UQ_CFG_INDEX_2</dt> 
<dd>select configuration index 2 by default</dd> 
<dt>UQ_CFG_INDEX_3</dt> 
<dd>select configuration index 3 by default</dd> 
<dt>UQ_CFG_INDEX_4</dt> 
<dd>select configuration index 4 by default</dd> 
<dt>UQ_CFG_INDEX_0</dt> 
<dd>select configuration index 0 by default</dd> 
<dt>UQ_ASSUME_CM_OVER_DATA</dt> 
<dd>assume cm over data feature</dd> 
<dt>UQ_WMT_IGNORE</dt> 
<dd>device should be ignored by wmt driver</dd>
</dl> <h2>USB Mass Storage quirks:</h2>
<dl> 
<dt>UQ_MSC_NO_TEST_UNIT_READY</dt> 
<dd>send start/stop instead of TUR</dd> 
<dt>UQ_MSC_NO_RS_CLEAR_UA</dt> 
<dd>does not reset Unit Att.</dd> 
<dt>UQ_MSC_NO_START_STOP</dt> 
<dd>does not support start/stop</dd> 
<dt>UQ_MSC_NO_GETMAXLUN</dt> 
<dd>does not support get max LUN</dd> 
<dt>UQ_MSC_NO_INQUIRY</dt> 
<dd>fake generic inq response</dd> 
<dt>UQ_MSC_NO_INQUIRY_EVPD</dt> 
<dd>does not support inq EVPD</dd> 
<dt>UQ_MSC_NO_SYNC_CACHE</dt> 
<dd>does not support sync cache</dd> 
<dt>UQ_MSC_SHUTTLE_INIT</dt> 
<dd>requires Shuttle init sequence</dd> 
<dt>UQ_MSC_ALT_IFACE_1</dt> 
<dd>switch to alternate interface 1</dd> 
<dt>UQ_MSC_FLOPPY_SPEED</dt> 
<dd>does floppy speeds (20kb/s)</dd> 
<dt>UQ_MSC_IGNORE_RESIDUE</dt> 
<dd>gets residue wrong</dd> 
<dt>UQ_MSC_WRONG_CSWSIG</dt> 
<dd>uses wrong CSW signature</dd> 
<dt>UQ_MSC_RBC_PAD_TO_12</dt> 
<dd>pad RBC requests to 12 bytes</dd> 
<dt>UQ_MSC_READ_CAP_OFFBY1</dt> 
<dd>reports sector count, not max sec.</dd> 
<dt>UQ_MSC_FORCE_SHORT_INQ</dt> 
<dd>does not support full inq.</dd> 
<dt>UQ_MSC_FORCE_WIRE_BBB</dt> 
<dd>force BBB wire protocol</dd> 
<dt>UQ_MSC_FORCE_WIRE_CBI</dt> 
<dd>force CBI wire protocol</dd> 
<dt>UQ_MSC_FORCE_WIRE_CBI_I</dt> 
<dd>force CBI with int. wire protocol</dd> 
<dt>UQ_MSC_FORCE_PROTO_SCSI</dt> 
<dd>force SCSI command protocol</dd> 
<dt>UQ_MSC_FORCE_PROTO_ATAPI</dt> 
<dd>force ATAPI command protocol</dd> 
<dt>UQ_MSC_FORCE_PROTO_UFI</dt> 
<dd>force UFI command protocol</dd> 
<dt>UQ_MSC_FORCE_PROTO_RBC</dt> 
<dd>force RBC command protocol</dd>
</dl> <h2>3G Datacard (u3g) quirks:</h2>
<dl> 
<dt>UQ_MSC_EJECT_HUAWEI</dt> 
<dd>ejects after Huawei USB command</dd> 
<dt>UQ_MSC_EJECT_SIERRA</dt> 
<dd>ejects after Sierra USB command</dd> 
<dt>UQ_MSC_EJECT_SCSIEJECT</dt> 
<dd>ejects after SCSI eject command <code>0x1b0000000200</code></dd> 
<dt>UQ_MSC_EJECT_REZERO</dt> 
<dd>ejects after SCSI rezero command <code>0x010000000000</code></dd> 
<dt>UQ_MSC_EJECT_ZTESTOR</dt> 
<dd>ejects after ZTE SCSI command <code>0x850101011801010101010000</code></dd> 
<dt>UQ_MSC_EJECT_CMOTECH</dt> 
<dd>ejects after C-motech SCSI command <code>0xff52444556434847</code></dd> 
<dt>UQ_MSC_EJECT_WAIT</dt> 
<dd>wait for the device to eject</dd> 
<dt>UQ_MSC_EJECT_SAEL_M460</dt> 
<dd>ejects after Sael USB commands</dd> 
<dt>UQ_MSC_EJECT_HUAWEISCSI</dt> 
<dd>ejects after Huawei SCSI command <code>0x11060000000000000000000000000000</code></dd> 
<dt>UQ_MSC_EJECT_TCT</dt> 
<dd>ejects after TCT SCSI command <code>0x06f504025270</code></dd> 
<dt>UQ_MSC_DYMO_EJECT</dt> 
<dd>ejects after HID command <code>0x1b5a01</code></dd>
</dl>
<p>See /sys/dev/usb/quirk/usb_quirk.h or run &quot;usbconfig dump_quirk_names&quot; for the complete list of supported quirks.</p> <h2>LOADER TUNABLE</h2>
<p>The following tunable can be set at the loader(8) prompt before booting the kernel, or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.usb.quirk.%d</var></dt> 
<dd>The value is a string whose format is: <pre>&quot;VendorId ProductId LowRevision HighRevision UQ_QUIRK,...&quot;</pre> <p>Installs the quirks <code>UQ_QUIRK,...</code> for all USB devices matching <code>VendorId</code> and <code>ProductId</code> which have a hardware revision between and including <code>LowRevision</code> and <code>HighRevision</code>.</p> <p><code>VendorId</code>, <code>ProductId</code>, <code>LowRevision</code> and <code>HighRevision</code> are all 16 bits numbers which can be decimal or hexadecimal based.</p> <p>A maximum of 100 variables <code>hw.usb.quirk.0, .1, ..., .99</code> can be defined.</p> <p>If a matching entry is found in the kernel's internal quirks table, it is replaced by the new definition.</p> <p>Else a new entry is created given that the quirk table is not full.</p> <p>The kernel iterates over the <code>hw.usb.quirk.N</code> variables starting at <code>N = 0</code> and stops at <code>N = 99</code> or the first non-existing one.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>After attaching a <code>u3g</code> device which appears as a USB device on ugen0.3:</p> <pre>usbconfig -d ugen0.3 add_quirk UQ_MSC_EJECT_WAIT</pre> <p>Enable a Holtec/Keep Out F85 gaming keyboard on ugen1.4:</p> <pre>usbconfig -d ugen1.4 add_quirk UQ_KBD_BOOTPROTO</pre> <p>To install a quirk at boot time, place one or several lines like the following in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p> <pre>hw.usb.quirk.0=&quot;0x04d9 0xfa50 0 0xffff UQ_KBD_IGNORE&quot;</pre> <h2>SEE ALSO</h2>
<p>usbconfig(8)</p> <h2>HISTORY</h2>
<p>The <code>usb_quirk</code> module appeared in FreeBSD 8.0, and was written by Hans Petter Selasky &lt;<a href="mailto:hselasky@FreeBSD.org">hselasky@FreeBSD.org</a>&gt;. This manual page was written by Nick Hibma &lt;<a href="mailto:n_hibma@FreeBSD.org">n_hibma@FreeBSD.org</a>&gt;.</p>
