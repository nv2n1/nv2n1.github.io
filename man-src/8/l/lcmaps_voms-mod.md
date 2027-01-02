---
title: "lcmaps_voms.mod(8)"
name: "lcmaps_voms-mod"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lcmaps_voms-mod/"
description: "lcmaps_voms.mod – LCMAPS plugin extract VOMS attributes from the certificate chain - DEPRECATED"
---

<p>lcmaps_voms.mod – LCMAPS plugin extract VOMS attributes from the certificate chain - DEPRECATED</p> <h2>SYNOPSIS</h2>
<pre><code>lcmaps_voms.mod [-vomsdir vomsdir] [-certdir certdir]</code></pre><h2>DESCRIPTION</h2>
<p>This plugin forms the link between the VOMS data found in the user grid credential (X509 certificate) and the lcmaps system. It will retrieve the VOMS data by using the VOMS API. The plugin stores the VOMS data in the LCMAPS process space, where it is accessible by other 'VOMS-aware' plugins, and should, therefore, be evaluated before the other plugins, that actually gather the local credentials based on the VOMS information (e.g. <b>lcmaps_voms_poolaccount.mod</b>(8), <b>lcmaps_voms_poolgroup.mod</b>(8) and <b>lcmaps_voms_localgroup.mod</b>(8)).</p>
 <h2>DEPRECATED</h2>
<p>This plugin is depricated. It is NOT advised to configure this plugin with an LCMAPS version newer then 1.4.0. The VOMS credentials extraction process has since that version been integrated into the core of the LCMAPS framework.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-vomsdir </b><i>vomsdir</i></dt> 
<dd>Provide the root directory for the VOMS .lsc files and/or the VOMS-host/service certificates. This is required to be able to verify the VOMS Attribute Certificates.</dd> 
<dt><b>-certdir </b><i>certdir</i></dt> 
<dd>Provide the certificate directory where the CA distribution is made available.</dd>
</dl> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>LCMAPS_MOD_SUCCESS</b></dt> 
<dd>Success.</dd> 
<dt><b>LCMAPS_MOD_FAIL</b></dt> 
<dd>Failure.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any errors to the Nikhef Grid Middleware Security Team &lt;grid-mw-security-support@nikhef.nl&gt;.</p> <h2>SEE ALSO</h2>
<p><b>lcmaps.db</b>(5), <b><a href="/docs/linux/man/3-lcmaps/">lcmaps</a></b>(3).</p> <h2>AUTHORS</h2>
<p>LCMAPS and the LCMAPS plug-ins were written by the Grid Middleware Security Team &lt;grid-mw-security@nikhef.nl&gt;.</p>
