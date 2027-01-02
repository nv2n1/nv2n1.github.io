---
title: "lprint-modify(1)"
name: "lprint-modify"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lprint-modify/"
description: "lprint-modify – modify a printer queue."
---

<p>lprint-modify – modify a printer queue.</p> <h2>SYNOPSIS</h2>
<pre><code>lprint modify -d PRINTER [ -o OPTION=VALUE ]
lprint modify -u PRINTER-URI [ -o OPTION=VALUE ]</code></pre><h2>DESCRIPTION</h2>
<p>This command modifies an existing label printer queue.</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <b>lprint modify:</b></p>
<dl> 
<dt><b>-d </b><i>PRINTER-NAME</i></dt> 
<dd>Specifies the name of the print queue.</dd> 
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
<dt><b>-u </b><i>PRINTER-URI</i></dt> 
<dd>Specifies an &quot;ipp:&quot; or &quot;ipps:&quot; URI for a remote printer.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lprint</b>(1), <b>lprint-add</b>(1), <b>lprint-delete</b>(1), <b>lprint-devices</b>(1), <b>lprint-drivers</b>(1), <b>lprint-options</b>(1), <b>lprint-submit</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2024 by Michael R Sweet.</p>
