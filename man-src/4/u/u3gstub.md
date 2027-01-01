---
title: "u3gstub(4)"
name: "u3gstub"
section: "4"
letter: "u"
url: "/docs/linux/man/4-u3gstub/"
description: "u3g – USB support for 3G datacards"
---

<p><code>u3g</code> – USB support for 3G datacards</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device usb device ucom device u3g</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>u3g_load="YES"</code></pre><p>If neither of the above is done, the driver will automatically be loaded by devd(8) when the device is connected.</p><h2>DESCRIPTION</h2>
<p>The <code>u3g</code> driver provides support for the multiple USB-to-serial interfaces exposed by many 3G USB/PCCard modems.</p>
<p>The device is accessed through the ucom(4) driver which makes it behave like a <a href="/docs/linux/man/4-tty/">tty</a>(4).</p> <h2>HARDWARE</h2>
<p>The <code>u3g</code> driver supports the following adapters:</p>

<ul> <li>Option GT 3G Fusion, GT Fusion Quad, etc. (only 3G part, not WLAN)</li> <li>Option GT 3G, GT 3G Quad, etc.</li> <li>Vodafone Mobile Connect Card 3G</li> <li>Vodafone Mobile Broadband K3772-Z</li> <li>Qualcomm Inc. CDMA MSM</li> <li>Huawei B190, E180v, E220 ('&lt;Huawei Mobile&gt;')</li> <li>Novatel U740, MC950D, X950D, etc.</li> <li>Sierra MC875U, MC8775U, etc.</li>
</ul>
<p>(See /sys/dev/usb/serial/u3g.c for the complete list of supported cards for each vendor mentioned above.)</p>
<p>The supported 3G cards provide the necessary modem port for ppp, or mpd connections as well as extra ports (depending on the specific device) to provide other functions (additional command port, diagnostic port, SIM toolkit port).</p>
<p>In some of these devices a mass storage device supported by the umass(4) driver is present which contains Windows and Mac OS X drivers. The device starts up in disk mode (TruInstall, ZeroCD, etc.) and requires additional commands to switch it to modem mode. If your device is not switching automatically, please try to add quirks. See usbconfig(8) and usb_quirk(4).</p> <h2>FILES</h2>
<dl> 
<dt>/dev/ttyU*.*</dt> 
<dd>for callin ports</dd> 
<dt>/dev/ttyU*.*.init</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/ttyU*.*.lock</dt> 
<dd>corresponding callin initial-state and lock-state devices  </dd> 
<dt>/dev/cuaU*.*</dt> 
<dd>for callout ports</dd> 
<dt>/dev/cuaU*.*.init</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/cuaU*.*.lock</dt> 
<dd>corresponding callout initial-state and lock-state devices</dd>
</dl> <h2>EXAMPLES</h2>
<p>Connect to the Internet using the default configuration:</p> <pre>ppp -background u3g</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-tty/">tty</a>(4), ucom(4), usb(4), usb_quirk(4), devd(8), ppp(8), usbconfig(8)</p> <h2>HISTORY</h2>
<p>The <code>u3g</code> driver appeared in FreeBSD 7.2, is based on the uark(4) driver, and written by Andrea Guzzo &lt;<a href="mailto:aguzzo@anywi.com">aguzzo@anywi.com</a>&gt; in September 2008.</p> <h2>AUTHORS</h2>
<p>The <code>u3g</code> driver was written by Andrea Guzzo &lt;<a href="mailto:aguzzo@anywi.com">aguzzo@anywi.com</a>&gt; and Nick Hibma &lt;<a href="mailto:n_hibma@FreeBSD.org">n_hibma@FreeBSD.org</a>&gt;. Hardware for testing was provided by AnyWi Technologies, Leiden, NL.</p> <h2>BUGS</h2>
<p>The automatic mode switch from disk mode to modem mode does not work unless the driver is either built into the kernel or loaded before the device is connected.</p>
