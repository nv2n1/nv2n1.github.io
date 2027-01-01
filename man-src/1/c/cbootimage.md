---

title: "cbootimage(1)"
name: "cbootimage"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cbootimage/"
description: "cbootimage – tegra BCT compiler"
---

<p>cbootimage – tegra BCT compiler</p> <h2>SYNOPSIS</h2>
<pre><code>cbootimage [ options ] configfile [ inputimage ] outputimage</code></pre><h2>DESCRIPTION</h2>
<p>This program is used to create images suitable to place into the boot flash of a device using a Tegra SoC. There are two primary modes of operation of cbootimage:</p>

<dl> 
<dt>1</dt> 
<dd>Compile a textual representation of a BCT into a binary image.</dd> 
<dt>2</dt> 
<dd>Generate an entire boot image from a previously compiled BCT and a bootloader binary.  </dd>
</dl> <h3>Platforms supported</h3>
<ul> <li><b>Tegra20</b></li> <li><b>Tegra30</b></li> <li><b>Tegra114</b></li> <li><b>Tegra124</b></li> <li><b>Tegra132</b></li> <li><b>Tegra210</b>  </li>
</ul> <h2>COMMANDS</h2>
<dl> 
<dt><b>-gbct</b></dt> 
<dd>Generate the new bct file from the given config file.</dd> 
<dt><b>-h, --help, -?</b></dt> 
<dd>Print help text and exit.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d, --debug</b></dt> 
<dd>Output debugging information.</dd> 
<dt><b>-o<i>odm_data</i></b></dt> 
<dd>Specify the odm_data value (in hex).</dd> 
<dt><b>-t, --tegra <i>NN</i></b></dt> 
<dd>Select target device. Must be one of: 20, 30, 114, 124, 132, 210.</dd> 
<dt><b>-s, --ssoc <i>tegraNN</i></b></dt> 
<dd>Select target device. Must be one of: tegra20, tegra30, tegra114, tegra124, tegra32, tegra210.</dd> 
<dt><b>-u --update</b></dt> 
<dd>Copy input image data and update bct configs into new image file  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To generate a bct file from a text description obtained either through <a href="/docs/linux/man/1-bct_dump/">bct_dump</a>(1) or cbootimage-configs:</p>

<pre>$ cbootimage -gbct -t124 PM375_Hynix_2GB_H5TC4G63AFR_RDA_924MHz.bct.cfg PM375_Hynix_2GB_H5TC4G63AFR_RDA_924MHz.bct
New BCT file PM375_Hynix_2GB_H5TC4G63AFR_RDA_924MHz.bct has been successfully generated!</pre>
<p>To generate a boot image file including the newly generated bct:</p>
<pre>cbootimage -t124 jetson-tk1-emmc.img.cfg jetson-tk1-emmc.img
Image file jetson-tk1-emmc.img has been successfully generated!</pre>
 <h2>RETURN VALUE</h2>
<p>If any error occurs a non zero exit status is returned.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tegrarcm/">tegrarcm</a>(1),</b><a href="/docs/linux/man/1-bct_dump/">bct_dump</a>(1)</p>
