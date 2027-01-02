---
title: "lprint-cancel(1)"
name: "lprint-cancel"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lprint-cancel/"
description: "lprint-cancel – cancel one or more print jobs."
---

<p>lprint-cancel – cancel one or more print jobs.</p> <h2>SYNOPSIS</h2>
<pre><code>lprint cancel [ -d PRINTER ] [ -u PRINTER-URI ] [ -j JOB-ID ]
lprint cancel [ -d PRINTER ] [ -u PRINTER-URI ] -a</code></pre><h2>DESCRIPTION</h2>
<p>This command cancels one or more print jobs. In the first form, the currently printing job or the specified job is canceled. In the second form, all print jobs are canceled.</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <b>lprint cancel:</b></p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Cancel all print jobs.</dd> 
<dt><b>-d </b><i>PRINTER</i></dt> 
<dd>Specifies the name of the printer queue. If not specified, the default printer is used.</dd> 
<dt><b>-j </b><i>JOB-ID</i></dt> 
<dd>Specifies the print job number.</dd> 
<dt><b>-u </b><i>PRINTER-URI</i></dt> 
<dd>Specifies an &quot;ipp:&quot; or &quot;ipps:&quot; URI for a remote printer.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lprint-default</b>(1), <b>lprint-jobs</b>(1), <b>lprint-submit</b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2021 by Michael R Sweet.</p>
