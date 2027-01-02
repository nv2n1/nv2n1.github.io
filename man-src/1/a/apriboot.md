---
title: "apriboot(1)"
name: "apriboot"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apriboot/"
description: "apriboot – rewrite disc boot sector, converting between Apricot and PCDOS"
---

<p>apriboot – rewrite disc boot sector, converting between Apricot and PCDOS</p> <h2>SYNOPSIS</h2>
<pre><code>apriboot [-format FORMAT] [-type TYPE] [-side SIDE] [-comp COMP] [-retry COUNT] [-pcdos] [-apricot] DISKIMAGE [DSKIMAGE...]</code></pre><h2>DESCRIPTION</h2>
<p>Apriboot rewrites the boot sector of the selected disc (or image), converting it between standard PCDOS format and the format used by the Apricot PC / Xi / F-series computers.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-type TYPE</b></dt> 
<dd>Determines which driver is to be used.</dd> 
<dt><b>-retry COUNT</b></dt> 
<dd>Set the number of times to attempt to read the disc in case of error.  </dd> 
<dt><b>-comp COMP</b></dt> 
<dd>Select the compression method used on the source disc image file (has no effect when reading a floppy disc).</dd> 
<dt><b>-side SIDE</b></dt> 
<dd>Determines which side (0 or 1) of the disc (image) is to be identified.  </dd> 
<dt><b>-format FORMAT</b></dt> 
<dd>Selects a fixed format. Should not be necessary.  </dd> 
<dt><b>-apricot</b></dt> 
<dd>Forces the program to convert to Apricot format; if the boot sector is already in Apricot format, does nothing.  </dd> 
<dt><b>-pcdos</b></dt> 
<dd>Forces the program to convert to PCDOS format; if the boot sector is already in PCDOS format, does nothing. If neither <b>-pcdos</b> nor <b>-apricot</b> is supplied, the boot sector will be set to the opposite of whatever is currently in use.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>dsktrans(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
