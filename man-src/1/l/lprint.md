---
title: "lprint(1)"
name: "lprint"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lprint/"
description: "lprint – a label printer application"
---

<p>lprint – a label printer application</p> <h2>SYNOPSIS</h2>
<pre><code>lprint [ SUB-COMMAND ] [ OPTIONS ] [ FILES ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lprint</b> is a label printer application that can be run standalone or as a dedicated IPP Everywhere network service. <b>lprint</b> supports printing PNG images, Apple/PWG raster files, and printer-specific label files to USB and network label printers. If no sub-command is specified, &quot;submit&quot; is assumed.</p> <h2>SUB-COMMANDS</h2>
<p>The following sub-commands are recognized by <b>lprint:</b></p>
<dl> 
<dt>add</dt> 
<dd>Add a printer queue.</dd> 
<dt>cancel</dt> 
<dd>Cancel one or more print jobs.</dd> 
<dt>default</dt> 
<dd>Set the default printer queue.</dd> 
<dt>delete</dt> 
<dd>Delete a printer queue.</dd> 
<dt>devices</dt> 
<dd>List connected printers.</dd> 
<dt>drivers</dt> 
<dd>List the supported drivers.</dd> 
<dt>jobs</dt> 
<dd>List pending print jobs.</dd> 
<dt>modify</dt> 
<dd>Modify a printer queue.</dd> 
<dt>options</dt> 
<dd>List supported options.</dd> 
<dt>printers</dt> 
<dd>List the printer queues.</dd> 
<dt>server</dt> 
<dd>Start a server.</dd> 
<dt>shutdown</dt> 
<dd>Shutdown a running server.</dd> 
<dt>status</dt> 
<dd>Show the status of a printer or all printers.</dd> 
<dt>submit</dt> 
<dd>Submit a file for printing.</dd>
</dl> <h2>SEE ALSO</h2>
<p>https://www.msweet.org/lprint <br/> <b>lprint-add</b>(1), <b>lprint-cancel</b>(1), <b>lprint-default</b>(1), <b>lprint-delete</b>(1), <b>lprint-devices</b>(1), <b>lprint-drivers</b>(1), <b>lprint-jobs</b>(1), <b>lprint-modify</b>(1), <b>lprint-options</b>(1), <b>lprint-printers</b>(1), <b>lprint-server</b>(1), <b>lprint-shutdown</b>(1), <b>lprint-status</b>(1), <b>lprint-submit</b>(1), <b>lprint.conf</b>(5)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2021 by Michael R Sweet.</p>
