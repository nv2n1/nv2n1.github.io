---
title: "lprint-add(1)"
name: "lprint-add"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lprint-add/"
description: "lprint-add – add a printer queue."
---

<p>lprint-add – add a printer queue.</p> <h2>SYNOPSIS</h2>
<pre><code>lprint add [ -u SYSTEM-URI ] -d PRINTER -m DRIVER-NAME -v DEVICE-URI [ -o OPTION=VALUE ]</code></pre><h2>DESCRIPTION</h2>
<p>This command creates a label printer queue using the specified name, driver, and driver.</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <b>lprint add:</b></p>
<dl> 
<dt><b>-d </b><i>PRINTER</i></dt> 
<dd>Specifies the name of the printer queue.</dd> 
<dt><b>-m </b><i>DRIVER-NAME</i></dt> 
<dd>Specifies the name of the printer driver. See <b>lprint-drivers</b>(1) for the command to list the available printer drivers.</dd> 
<dt><b>-o </b><i>OPTION=VALUE</i></dt> 
<dd>Specifies the default value for the given option name. See <b>lprint-submit</b>(1) for a list of supported options.</dd> 
<dt><b>-o label-mode-configured</b><i>=VALUE</i></dt> 
<dd>Specifies the label printing mode: &quot;applicator&quot;, &quot;cutter&quot;, &quot;cutter-delayed&quot;, &quot;kiosk&quot;, &quot;peel-off&quot;, &quot;peel-off-prepeel&quot;, &quot;rewind&quot;, &quot;rfid&quot;, or &quot;tear-off&quot;.</dd> 
<dt><b>-o label-tear-offset-configured</b><i>=NNNin</i></dt> 
 
<dt><b>-o label-tear-offset-configured</b><i>=NNNmm</i></dt> 
<dd>Specifies the label tear-off offset in inches (&quot;NNNin&quot;) or millimeters (&quot;NNNmm&quot;).</dd> 
<dt><b>-o printer-darkness</b><i>=NNN</i></dt> 
<dd>Specifies the base darkness setting for all print jobs as a percentage. 0 represents the lightest printing while 100 represents the darkest printing.</dd> 
<dt><b>-o printer-geo-location=geo:</b><i>=LATLON</i></dt> 
<dd>Specifies the geographic location of the printer as a &quot;geo:&quot; URI.</dd> 
<dt><b>-o printer-location</b><i>=LOCATION</i></dt> 
<dd>Specifies the human-readable location, for example &quot;Rack 42&quot;.</dd> 
<dt><b>-o printer-organization</b><i>=ORGANIZATION</i></dt> 
<dd>Specifies the organization name, for example &quot;Acme, Inc.&quot;.</dd> 
<dt><b>-o printer-organizational-unit</b><i>=UNIT</i></dt> 
<dd>Specifies the organizational unit, for example &quot;Shipping Department&quot;.</dd> 
<dt><b>-u </b><i>SYSTEM-URI</i></dt> 
<dd>Specifies a remote LPrint server to use. The &quot;SYSTEM-URI&quot; is of the form &quot;ipps://HOSTNAME:PORT/ipp/system&quot;.</dd> 
<dt><b>-v </b><i>DEVICE-URI</i></dt> 
<dd>Specifies the device for the printer queue. The value can be a socket: URI such as &quot;socket://11.22.33.44&quot; or a usb: URI as listed by the <b>lprint-devices</b>(1) command.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lprint</b>(1), <b>lprint-delete</b>(1), <b>lprint-devices</b>(1), <b>lprint-drivers</b>(1), <b>lprint-modify</b>(1), <b>lprint-options</b>(1), <b>lprint-submit</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2021 by Michael R Sweet.</p>
