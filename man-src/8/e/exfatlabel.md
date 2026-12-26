---
title: "exfatlabel(8)"
name: "exfatlabel"
section: "8"
letter: "e"
url: "/docs/linux/man/8-exfatlabel/"
description: "exfatlabel – Get or Set volume label or volume serial of an exFAT filesystem"
---

<p>exfatlabel – Get or Set volume label or volume serial of an exFAT filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>exfatlabel [ -i ] [ -V ] device [ label_string or serial_value ]
exfatlabel -V</code></pre><h2>DESCRIPTION</h2>
<p><b>exfatlabel</b> Print or set volume label of an existing exFAT filesystem.</p>
<p>If there is a <i>label_string</i> in the argument of exfatlabel, it will be written to the volume label field on a given device. If not, exfatlabel will just print it after reading the volume label field from the given device. If -i or --volume-serial is given, it will switch to volume serial mode.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i --volume-serial</b></dt> 
<dd>Switch to volume serial mode.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints the version number and exits.</dd>
</dl>
