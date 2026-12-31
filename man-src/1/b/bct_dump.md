---

title: "bct_dump(1)"
name: "bct_dump"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bct_dump/"
description: "bct_dump – tegra BCT disassembly tool"
---

<p>bct_dump – tegra BCT disassembly tool</p> <h2>SYNOPSIS</h2>
<pre><code>bct_dump bctfile</code></pre><h2>DESCRIPTION</h2>
<p>This program is used to take a binary Tegra Boot Configuration Table (BCT) and disassemble it into a text format suitable to be compiled with <a href="/docs/linux/man/1-cbootimage/">cbootimage</a>(1).</p>
 <h3>Platforms supported</h3>
<ul> <li><b>Tegra20</b></li> <li><b>Tegra30</b></li> <li><b>Tegra114</b></li> <li><b>Tegra124</b></li> <li><b>Tegra132</b></li> <li><b>Tegra210</b>  </li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b><i>bctfile</i></b></dt> 
<dd>Specify the BCT file to disassemble  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To disassemble the BCT file for a Tegra124 Jetson-TK1:</p>

<pre>$ bct_dump PM375_Hynix_2GB_H5TC4G63AFR_RDA_924MHz.bct
Version       = 0x00400001;
BlockSize     = 0x00004000;
PageSize      = 0x00000200;
PartitionSize = 0x01000000;
OdmData       = 0x800d8000;
JtagCtrl      = 0x00000000;
ChipUid       = 0x00000000000000000000000000000000;
# Bootloader used       = 0;
# Bootloaders max       = 4;
# BCT size              = 8192;
 ...</pre>
 <h2>RETURN VALUE</h2>
<p>If any error occurs a non zero exit status is returned.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tegrarcm/">tegrarcm</a>(1),</b><a href="/docs/linux/man/1-cbootimage/">cbootimage</a>(1)</p>
