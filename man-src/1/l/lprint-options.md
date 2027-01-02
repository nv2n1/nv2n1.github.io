---
title: "lprint-options(1)"
name: "lprint-options"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lprint-options/"
description: "lprint-options – get the supported options for a printer queue."
---

<p>lprint-options – get the supported options for a printer queue.</p> <h2>SYNOPSIS</h2>
<pre><code>lprint options [ -d PRINTER ] [ -u PRINTER-URI ]</code></pre><h2>DESCRIPTION</h2>
<p>This command gets the supported options for a printer queue.</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <b>lprint default:</b></p>
<dl> 
<dt><b>-d </b><i>PRINTER</i></dt> 
<dd>Specifies the new default printer queue.</dd> 
<dt><b>-u </b><i>PRINTER-URI</i></dt> 
<dd>Specifies an &quot;ipp:&quot; or &quot;ipps:&quot; URI for a remote printer.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lprint</b>(1), <b>lprint-add</b>(1), <b>lprint-modify</b>(1), <b>lprint-printers</b>(1), <b>lprint-submit</b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2021 by Michael R Sweet.</p>
