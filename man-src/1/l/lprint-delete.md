---
title: "lprint-delete(1)"
name: "lprint-delete"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lprint-delete/"
description: "lprint-delete – delete a label printer queue."
---

<p>lprint-delete – delete a label printer queue.</p> <h2>SYNOPSIS</h2>
<pre><code>lprint delete -d PRINTER
lprint delete -u PRINTER-URI</code></pre><h2>DESCRIPTION</h2>
<p>This command deletes the specified label printer queue.</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <b>lprint delete:</b></p>
<dl> 
<dt><b>-d </b><i>PRINTER</i></dt> 
<dd>Specifies the printer queue to delete.</dd> 
<dt><b>-u </b><i>PRINTER-URI</i></dt> 
<dd>Specifies an &quot;ipp:&quot; or &quot;ipps:&quot; URI for a remote printer.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lprint</b>(1), <b>lprint-add</b>(1), <b>lprint-modify</b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2021 by Michael R Sweet.</p>
