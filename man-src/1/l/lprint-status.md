---
title: "lprint-status(1)"
name: "lprint-status"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lprint-status/"
description: "lprint-status – show the current status of a printer"
---

<p>lprint-status – show the current status of a printer</p> <h2>SYNOPSIS</h2>
<pre><code>lprint status [ -d PRINTER ] [ -u PRINTER-URI ]</code></pre><h2>DESCRIPTION</h2>
<p>This command shows the current status of a printer. If no printer is specified, the combined server state is shown.</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <b>lprint status:</b></p>
<dl> 
<dt><b>-d </b><i>PRINTER</i></dt> 
<dd>Specifies the name of a printer.</dd> 
<dt><b>-u </b><i>PRINTER-URI</i></dt> 
<dd>Specifies an &quot;ipp:&quot; or &quot;ipps:&quot; URI for a remote printer.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lprint</b>(1), <b>lprint-default</b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2021 by Michael R Sweet.</p>
