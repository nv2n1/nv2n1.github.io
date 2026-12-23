---
title: "proc_ide(5)"
name: "proc_ide"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_ide/"
description: "/proc/ide/ – IDE channels and attached devices"
---

<p>/proc/ide/ – IDE channels and attached devices</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/ide</i></dt> 
<dd>This directory exists on systems with the IDE bus. There are directories for each IDE channel and attached device. Files include:</dd>
<dd><pre>cache              buffer size in KB
capacity           number of sectors
driver             driver version
geometry           physical and logical geometry
identify           in hexadecimal
media              media type
model              manufacturer's model number
settings           drive settings
smart_thresholds   IDE disk management thresholds (in hex)
smart_values       IDE disk management values (in hex)
    </pre> </dd> 
 
<dd>The <b><a href="/docs/linux/man/8-hdparm/">hdparm</a></b>(8) utility provides access to this information in a friendly format.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
