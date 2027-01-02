---
title: "lprint-jobs(1)"
name: "lprint-jobs"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lprint-jobs/"
description: "lprint-jobs – list pending print jobs."
---

<p>lprint-jobs – list pending print jobs.</p> <h2>SYNOPSIS</h2>
<pre><code>lprint jobs [ -d PRINTER ] [ -u PRINTER-URI ]</code></pre><h2>DESCRIPTION</h2>
<p>This command lists pending print jobs. If not specified, print jobs submitted to the default printer are listed.</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <b>lprint jobs:</b></p>
<dl> 
<dt><b>-d </b><i>PRINTER</i></dt> 
<dd>Specifies the printer queue to list.</dd> 
<dt><b>-u </b><i>PRINTER-URI</i></dt> 
<dd>Specifies an &quot;ipp:&quot; or &quot;ipps:&quot; URI for a remote printer.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lprint</b>(1), <b>lprint-cancel</b>(1), <b>lprint-default</b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2021 by Michael R Sweet.</p>
