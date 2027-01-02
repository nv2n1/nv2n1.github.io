---
title: "dtoverlay(1)"
name: "dtoverlay"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dtoverlay/"
description: "dtoverlay – load a device-tree overlay"
---

<p>dtoverlay – load a device-tree overlay</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dtoverlay</code></td> <td>[<b>-d</b> <i>dir</i>] [<b>-p</b> <i>string</i>] [<b>-v</b>] [<b>-D</b>] [<b>-r</b>] [<b>-R</b>] [<b>-l</b>] [<b>-a</b>] [<i>overlay</i> [<i>param=val</i>...]]</td> </tr>
</table><table> <tr> <td><code>dtoverlay</code></td> <td><b>-h</b> [<i>overlay</i> [<i>param</i>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>dtoverlay</b> is a command line utility for manipulating the system's runtime device-tree by adding or removing overlays. It can also customize the base device-tree or overlays by setting parameters within them. See <b>[DTREE]</b> for more information.</p>
<p>By default, without the <b>-r</b> or <b>-R</b> options, the application adds the specified overlay. Manipulation of active device-tree overlays usually requires root privileges.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Lists all defined device-tree overlays, placing a &quot;*&quot; next to those that are currently loaded.</dd> 
<dt><b>-d</b> <i>dir</i></dt> 
<dd>Specifies an alternate location path from which to load overlays. The utility defaults to &quot;/boot/overlays&quot; or &quot;/flash/overlays&quot;.</dd> 
<dt><b>-D</b></dt> 
<dd>Dry-run; prepares the specified overlay but doesn't apply it. The resulting prepared overlay is saved as &quot;dry-run.dtbo&quot;.</dd> 
<dt><b>-h</b>[<i>overlay</i>]<b>[<i>param</i>]</b></dt> 
<dd>If given without <i>overlay</i> or <i>param</i> displays help on the application overall. If <i>overlay</i> is specified, prints help on that overlay. Finally, if <i>param</i> is also specified, prints help on that parameter of the overlay. To query parameters on the base overlay, specify &quot;dtparam&quot; as the <i>overlay</i>.</dd> 
<dt><b>-l</b></dt> 
<dd>Lists all currently loaded device-tree overlays, in the order they were loaded. This also specifies the index of each overlay.</dd> 
<dt><b>-p</b> <i>string</i></dt> 
<dd>Override the platform's &quot;compatible&quot; string, normally read from &quot;/proc/device-tree/compatible&quot;. This is used with the overlay map to determine which platform-specific overlay to read (if necessary).</dd> 
<dt><b>-r</b></dt> 
<dd>Remove overlay. With this option, the utility will remove the specified overlay. If no overlay is given, the last overlay loaded will be removed. Overlays can be specified by name or by index.</dd> 
<dt><b>-R</b></dt> 
<dd>Remove the specified overlay, and all subsequent overlays that were loaded after it. If no overlay is given, all overlays will be removed. Overlays can be specified by name or by index.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose operation; the utility will produce more output.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>sudo dtoverlay w1-gpio</b></dt> 
<dd>Load the w1-gpio overlay (to enable Dallas 1-Wire on GPIO4). Note that root privileges are usually required for manipulating the device-tree overlays (hence, sudo in the example).</dd> 
<dt><b>dtoverlay -l</b></dt> 
<dd>Show the loaded overlays.</dd> 
<dt><b>sudo dtoverlay -r</b></dt> 
<dd>Remove the last loaded overlay.</dd> 
<dt><b>sudo dtoverlay gpio-shutdown gpio_pin=7 active_low=0 gpio_pull=down</b></dt> 
<dd>Load the gpio-shutdown overlay specifying that it should pull GPIO7 down and monitor it for a rising edge to initiate shutdown.</dd> 
<dt><b>dtoverlay -h gpio-shutdown</b></dt> 
<dd>Display help for the gpio-shutdown overlay</dd> 
<dt><b>sudo dtoverlay -r gpio-shutdown</b></dt> 
<dd>Remove the gpio-shutdown overlay, wherever it is in the load order.</dd>
</dl> <h2>HOOKS</h2>
<p><b>dtoverlay</b> attempts to call two executables (shell scripts by default) during its operation: <b>dtoverlay-pre</b> prior to making device-tree modifications, and <b>dtoverlay-post</b> afterwards. Each executable is optional and will be ignored if not present.</p> <h2>SEE ALSO</h2>
<p><b>dtparam</b>(1), <b>dtmerge</b>(1), <b>[DTREE]</b></p> <h2>REFERENCES</h2>
<dl> 
<dt><b>[DTREE]</b></dt> 
<dd>https://www.raspberrypi.com/documentation/computers/configuration.html#part3.5.1</dd>
</dl>
