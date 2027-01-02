---
title: "fpack(1)"
name: "fpack"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fpack/"
description: "fpack – FITS image compression program"
---

<p>fpack – FITS image compression program</p> <h2>SYNOPSIS</h2>
<pre><code>fpack [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p><b>fpack</b> is a utility program for optimally compressing images in the FITS data format. This programs is analogous to the GZIP utility program except that it is optimized for FITS format images and offer a wider choice of compression options.</p> <h2>OPTIONS</h2>
<p>Flags must be separate and appear before filenames. Use '-' to read from stdin.</p>
<p>The compression parameters specified on the <b>fpack</b> command line may be overridden by compression directive keywords in the header of each HDU of the input file(s).</p>
<dl> 
<dt><b>-r</b></dt> 
<dd>Rice compression (default).</dd> 
<dt><b>-h</b></dt> 
<dd>Hcompress compression.</dd> 
<dt><b>-g</b></dt> 
<dd>or <b>-g1</b> GZIP_1 (per-tile) compression.</dd> 
<dt><b>-g2</b></dt> 
<dd>GZIP_2 (per-tile) compression (with byte shuffling).</dd> 
<dt><b>-p</b></dt> 
<dd>PLIO compression (only for positive 8 or 16-bit integer images).</dd> 
<dt><b>-d</b></dt> 
<dd>Tile the image without compression (debugging mode).</dd> 
<dt><b>-w</b></dt> 
<dd>Compress the whole image as a single large tile.</dd> 
<dt><b>-t</b> <i>axes</i></dt> 
<dd>Comma separated list of tile dimensions (default is row by row).</dd> 
<dt><b>-q</b> <i>level</i></dt> 
<dd>Quantized level spacing when converting floating point images to scaled integers. (+value relative to sigma of background noise; <b>-value</b> is absolute). Default q value of 4 gives a compression ratio of about 6 with very high fidelity (only 0.26% increase in noise). Using q values of 2, or 1 will give compression ratios of about 8, or 10, respectively (with 1.0% or 4.1% noise increase). The scaled quantized values are randomly dithered using a seed value determined from the system clock at run time. Use <b>-q0</b> instead of <b>-q</b> to suppress random dithering. Use <b>-qz</b> instead of <b>-q</b> to not dither zero-valued pixels. Use <b>-qt</b> or <b>-qzt</b> to compute random dithering seed from first tile checksum. Use <b>-qN</b> or <b>-qzN</b>, (N in range 1 to 10000) to use a specific dithering seed. Floating-point images can be losslessly compressed by selecting the GZIP algorithm and specifying <b>-q</b> 0, but this is slower and often produces much less compression than the default quantization method.</dd> 
<dt><b>-i2f</b></dt> 
<dd>Convert integer images to floating point, then quantize and compress using the specified q level. When used appropriately, this lossy compression method can give much better compression than the normal lossless compression methods without significant loss of information. The <b>-n3ratio</b> and <b>-n3min</b> flags control the minimum noise thresholds; Images below these thresholds will be losslessly compressed.</dd> 
<dt><b>-n3ratio</b></dt> 
<dd>Minimum ratio of background noise sigma divided by q. Default = 2.0.</dd> 
<dt><b>-n3min</b></dt> 
<dd>Minimum background noise sigma. Default = 6. The <b>-i2f</b> flag will be ignored if the noise level in the image does not exceed both thresholds.</dd> 
<dt><b>-s</b> <i>scale</i></dt> 
<dd>Scale factor for lossy Hcompress (default = 0 = lossless) (+values relative to RMS noise; <b>-value</b> is absolute)</dd> 
<dt><b>-n</b> <i>noise</i></dt> 
<dd>Rescale scaled-integer images to reduce noise and improve compression.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode; list each file as it is processed.</dd> 
<dt><b>-T</b></dt> 
<dd>Show compression algorithm comparison test statistics; files unchanged.</dd> 
<dt><b>-R</b> <i>file</i></dt> 
<dd>Write the comparison test report (above) to a text file.</dd> 
<dt><b>-table</b></dt> 
<dd>Compress FITS binary tables using prototype method, as well as compress any image HDUs. This option is intended for experimental use.</dd> 
<dt><b>-tableonly</b></dt> 
<dd>Compress only FITS binary tables using prototype method; do not compress any image HDUs. This option is intended for experimental use.</dd> 
<dt><b>-F</b></dt> 
<dd>Overwrite input file by output file with same name.</dd> 
<dt><b>-D</b></dt> 
<dd>Delete input file after writing output.</dd> 
<dt><b>-Y</b></dt> 
<dd>Suppress prompts to confirm <b>-F</b> or <b>-D</b> options.</dd> 
<dt><b>-S</b></dt> 
<dd>Output compressed FITS files to STDOUT.</dd> 
<dt><b>-L</b></dt> 
<dd>List contents; files unchanged.</dd> 
<dt><b>-C</b></dt> 
<dd>Don't update FITS checksum keywords.</dd> 
<dt><b>-H</b></dt> 
<dd>Show this message.</dd> 
<dt><b>-V</b></dt> 
<dd>Show version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>funpack</b>(1), <b>fitscopy</b>(1).</p>
