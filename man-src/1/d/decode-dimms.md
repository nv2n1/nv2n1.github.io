---
title: "decode-dimms(1)"
name: "decode-dimms"
section: "1"
letter: "d"
url: "/docs/linux/man/1-decode-dimms/"
description: "decode-dimms – decode the information found in memory module SPD EEPROMs"
---

<p>decode-dimms – decode the information found in memory module SPD EEPROMs</p> <h2>SYNOPSIS</h2>
<pre><code>decode-dimms [-c] [-f [-b]] [-x|-X file [files..]]
decode-dimms -h</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of the <b>decode-dimms</b> tool is to decode the information found in memory module SPD EEPROMs. The SPD data is read either from the running system or dump files. In the former case, the tool requires a kernel module to be loaded: eeprom, at24 or ee1004 (for DDR4 SDRAM.)</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>-f, --format</b></dt> 
<dd>Print nice html output</dd> 
<dt><b>-b, --bodyonly</b></dt> 
<dd>Don't print html header (useful for postprocessing the output)</dd> 
<dt><b>--side-by-side</b></dt> 
<dd>Display all DIMMs side-by-side if possible</dd> 
<dt><b>--merge-cells</b></dt> 
<dd>Merge neighbour cells with identical values (side-by-side output only, default)</dd> 
<dt><b>--no-merge-cells</b></dt> 
<dd>Don't merge neighbour cells with identical values (side-by-side output only)</dd> 
<dt><b>-c, --checksum</b></dt> 
<dd>Decode completely even if checksum fails</dd> 
<dt><b>-x</b></dt> 
<dd>Read data from hexdump files</dd> 
<dt><b>-X</b></dt> 
<dd>Same as -x except treat multibyte hex data as little endian</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display the usage summary</dd>
</dl> <h2>BUGS</h2>
<p>To report bugs or send fixes, please write to the Linux I2C mailing list &lt;linux-i2c@vger.kernel.org&gt; with Cc to the current maintainer: Jean Delvare &lt;jdelvare@suse.de&gt;.</p> <h2>SEE ALSO</h2>
<p><b>decode-vaio</b>(1)</p> <h2>AUTHORS</h2>
<p>Philip Edelbrock, Christian Zuckschwerdt, Burkart Lingner, Jean Delvare</p>
