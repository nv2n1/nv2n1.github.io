---

title: "gtf(1)"
name: "gtf"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtf/"
description: "gtf – calculate VESA GTF mode lines"
---

<p>gtf – calculate VESA GTF mode lines</p> <h2>SYNOPSIS</h2>
<pre><code>gtf h-resolution v-resolution refresh [-v|--verbose] [-f|--fbmode] [-x|--xorgmode]</code></pre><h2>DESCRIPTION</h2>
<p><i>Gtf</i> is a utility for calculating VESA GTF modes. Given the desired horizontal and vertical resolutions and refresh rate (in Hz), the parameters for a matching VESA GTF mode are printed out. Two output formats are supported: mode lines suitable for the Xorg <b><a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5)</b> file, and mode parameters suitable for the Linux <b><a href="/docs/linux/man/8-fbset/">fbset</a>(8)</b> utility.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>|<b>--verbose</b></dt> 
<dd>Enable verbose printouts This shows a trace for each step of the computation.</dd> 
<dt><b>-x</b>|<b>--xorgmode</b></dt> 
<dd>Print the mode parameters as Xorg-style mode lines. This is the default format.</dd> 
<dt><b>-f</b>|<b>--fbset</b></dt> 
<dd>Print the mode parameters in a format suitable for <b><a href="/docs/linux/man/8-fbset/">fbset</a>(8)</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5), <a href="/docs/linux/man/1-cvt/">cvt</a>(1)</p> <h2>AUTHOR</h2>
<p>Andy Ritger.</p>
<p>This program is based on the Generalized Timing Formula (GTF(TM)) Standard Version: 1.0, Revision: 1.0. The GTF Excel(TM) spreadsheet, a sample (and the definitive) implementation of the GTF Timing Standard is available at &lt;ftp://ftp.vesa.org/pub/GTF/VTF_V1R1.xls&gt;.</p>
