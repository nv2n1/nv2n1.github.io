---
title: "nc3tonc4(1)"
name: "nc3tonc4"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nc3tonc4/"
description: "nc3tonc4 – a program to convert netCDF 3 files to netCDF 4 format files"
---

<p>nc3tonc4 – a program to convert netCDF 3 files to netCDF 4 format files</p> <h2>SYNOPSIS</h2>
<pre><code>nc3tonc4 [-h] [-o] [--vars=var1,var2,..] [--zlib=(0|1)] [--complevel=(1-9)] [--shuffle=(0|1)] [--fletcher32=(0|1)] [--unpackshort=(0|1)] [--quantize=var1=n1,var2=n2,..] netcdf3filename netcdf4filename</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>nc3tonc4</b> command.</p>
<p><b>nc3tonc4</b> is a program that converts a netCDF 3 file into netCDF 4 format, optionally unpacking variables packed as short integers (with scale_factor and add_offset) to floats, and adding zlib compression (with the HDF5 shuffle filter and fletcher32 checksum). Data may also be quantized (truncated) to a specified precision to improve compression.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Shows a summary of the available options.</dd> 
<dt><b>-o</b></dt> 
<dd>Overwrite destination file (default is to raise an error if output file already exists).</dd> 
<dt><b>--vars</b></dt> 
<dd>A comma separated list of variable names to copy (default is to copy all variables).</dd> 
<dt><b>--classic=(0|1)</b></dt> 
<dd>Use NETCDF4_CLASSIC format instead of NETCDF4 (default = 1).</dd> 
<dt><b>--zlib=(0|1)</b></dt> 
<dd>Activate (or disable) zlib compression (the default is to activate).</dd> 
<dt><b>--complevel=(1-9)</b></dt> 
<dd>Set the zlib compression level (6 is default).</dd> 
<dt><b>--shuffle=(0|1)</b></dt> 
<dd>Activate (or disable) the shuffle filter (it is active by default).</dd> 
<dt><b>--fletcher32=(0|1)</b></dt> 
<dd>Activate (or disable) the fletcher32 checksum (it is not active by default).</dd> 
<dt><b>--unpackshort=(0|1)</b></dt> 
<dd>Unpack short integer variables to float variables using scale_factor and add_offset netCDF variable attributes (it is active by default).</dd> 
<dt><b>--quantize=(comma separated list of variable name=integer pairs)</b></dt> 
<dd>Truncate the data in the specified variables to a given decimal precision. For example, 'speed=2, height=-2, temp=0' will cause the variable 'speed' to be truncated to a precision of 0.01, 'height' to a precision of 100 and 'temp' to 1. This can significantly improve compression. The default is not to quantize any of the variables.</dd> 
<dt><b>--quiet=(0|1)</b></dt> 
<dd>If set to 1, don't print any diagnostic information.</dd> 
<dt><b>--chunk=(integer)</b></dt> 
<dd>The number of records along unlimited dimension to write at once. The default is 10. It is ignored if there is no unlimited dimension. If chunk=0, it means write all the data at once.</dd> 
<dt><b>--istart=(integer)</b></dt> 
<dd>The number of the record to start at along unlimited dimension. The default is 0. This option is ignored if there is no unlimited dimension.</dd> 
<dt><b>--istop=(integer)</b></dt> 
<dd>The number of the record to stop at along unlimited dimension. The default is 1. This option is ignored if there is no unlimited dimension.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ncinfo</b>(1), <b>nc4tonc3</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ross Gammon &lt;rossgammon@mail.dk&gt; based on the options displayed by nc3tonc4 -h.</p>
