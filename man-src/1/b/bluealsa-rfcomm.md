---
title: "bluealsa-rfcomm(1)"
name: "bluealsa-rfcomm"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluealsa-rfcomm/"
description: "bluealsa-rfcomm – a simple RFCOMM terminal for bluealsa"
---

<p>bluealsa-rfcomm - a simple RFCOMM terminal for bluealsa</p> <h2>SYNOPSIS</h2>
<pre><code>bluealsa-rfcomm [OPTION]... DEVICE-PATH</code></pre><h2>DESCRIPTION</h2>
<p><b>bluealsa-rfcomm</b> provides access to HSP/HFP RFCOMM terminal for connected Bluetooth device specified by the <i>DEVICE-PATH</i>. The <i>DEVICE-PATH</i> can be either a Bluetooth device D-Bus path defined by BlueZ (org.bluez) or BlueALSA (org.bluealsa) service.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>Output a usage message and exit.</dd> 
<dt><b>-V<b>,</b><b> --version</b></b></dt> 
<dd>Output the version number and exit.</dd> 
<dt><b>-B</b><i> NAME,<b></b></i><b><b> --dbus</b><b>=</b></b><i><b>NAME</b></i></dt> 
<dd>BlueALSA service name suffix. For more information see <b>--dbus</b> option of <b>bluealsa(8)</b> service daemon.</dd> 
<dt><b>-p<b>,</b><b> --properties</b></b></dt> 
<dd>Print the properties of the given <i>DEVICE-PATH</i></dd>
</dl><h2>EXAMPLES</h2> 
<pre>bluealsa-rfcomm /org/bluealsa/hci0/dev_1C_48_F9_9D_81_5C
1C:48:F9:9D:81:5C&gt; RING
&gt; AT+IPHONEACCEV=2,1,6,2,0
&gt; AT+CKPD=200
disconnected
</pre>
<h2>COPYRIGHT</h2>
<p>Copyright (c) 2016-2023 Arkadiusz Bokowy.</p>
<p>The bluez-alsa project is licensed under the terms of the MIT license.</p> <h2>SEE ALSO</h2>
<p><b>bluealsa-aplay(1)</b> <b>bluealsa(8)</b></p> <dl> 
<dt><b>Project web site</b></dt> 
<dd>&lt;https://github.com/arkq/bluez-alsa&gt;</dd>
</dl>
