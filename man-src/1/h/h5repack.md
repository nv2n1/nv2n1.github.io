---

title: "h5repack(1)"
name: "h5repack"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h5repack/"
description: "h5repack – Copy an HDF5 file to a new file with or without compression/chunking"
---

<p>h5repack – Copy an HDF5 file to a new file with or without compression/chunking</p> <h2>SYNOPSIS</h2>
<pre><code>h5repack -i file1 -o file2 [-h] [-v] [-f ´filter´] [-l ´layout´] [-m number] [-e file]</code></pre><h2>DESCRIPTION</h2>
<p><b>h5repack</b> is a command line tool that applies HDF5 filters to a input file <i>file1</i>, saving the output in a new file, <i>file2</i>.</p>
<p><i>´filter´</i> is a string with the format &lt;list of objects&gt; : &lt;name of filter&gt; = &lt;filter parameters&gt;.</p>
<p><i>&lt;list of objects&gt;</i> is a comma separated list of object names meaning apply compression only to those objects. If no object names are specified, the filter is applied to all objects.</p>
<p><i>&lt;name of filter&gt;</i> can be: <br/> GZIP, to apply the HDF5 GZIP filter (GZIP compression) <br/> SZIP, to apply the HDF5 SZIP filter (SZIP compression) <br/> SHUF, to apply the HDF5 shuffle filter <br/> FLET, to apply the HDF5 checksum filter <br/> NONE, to remove the filter</p>
<p><i>&lt;filter parameters&gt;</i> contains the optional compression information: <br/> SHUF (no parameter) <br/> FLET (no parameter) <br/> GZIP=&lt;deflation level&gt; from 1-9 <br/> SZIP=&lt;pixels per block,coding&gt; (pixels per block is a even number in 2-32 and coding method is 'EC' or 'NN')</p>
<p><i>´layout´ is a string with the format</i> <br/> &lt;list of objects&gt; : &lt;layout type&gt;</p>
<p><i>&lt;list of objects&gt;</i> is a comma separated list of object names, meaning that layout information is supplied for those objects. If no object names are specified, the layout is applied to all objects.</p>
<p><i>&lt;layout type&gt;</i> can be: <br/> CHUNK, to apply chunking layout <br/> COMPA, to apply compact layout <br/> CONTI, to apply continuous layout</p>
<p><i>&lt;layout parameters&gt;</i> is present for the chunk case only it is the chunk size of each dimension: <i>&lt;dim_1 x dim_2 x ... dim_n&gt;</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><i>file1</i>,<i>file2</i></dt> 
<dd>The input and output HDF5 files</dd> 
<dt><b>-h</b></dt> 
<dd>Print a help message</dd> 
<dt><b>-f</b> <i>filter</i></dt> 
<dd>Filter type</dd> 
<dt><b>-l</b> <i>layout</i></dt> 
<dd>Layout type</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. Print output (list of objects in the file, filters and layout applied).</dd> 
<dt><b>-e</b> <i>file</i></dt> 
<dd>File with the <b>-f</b> and <b>-l</b> options (only filter and layout flags)</dd> 
<dt><b>-d</b> <i>delta</i></dt> 
<dd>Print only differences that are greater than the limit <i>delta</i>. <i>delta</i> must be a positive number. The comparison criterion is whether the absolute value of the difference of two corresponding values is greater than <i>delta</i> (e.g., |<i>a</i>-<i>b</i>| &gt; <i>delta</i>, where <i>a</i> is a value in <i>file1</i> and <i>b</i> is a value in <i>file2</i>).</dd> 
<dt><b>-m</b> <i>number</i></dt> 
<dd>Do not apply the filter to objects which size in bytes is smaller than number. If no size is specified a minimum of 1024 bytes is assumed.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Apply GZIP compression to all objects in <i>file1</i> and save the output in <i>file2</i>:</p>
<p>	h5repack -i file1 -o file2 -f GZIP=1 -v</p>
<p>Apply SZIP compression only to object <i>´dset1´</i>:</p>
<p>	h5repack -i file1 -o file2 -f dset1:SZIP=8,NN -v</p>
<p>Apply a chunked layout to objects <i>´dset1´</i> and <i>´dset2´</i>:</p>
<p>	h5repack -i file1 -o file2 -l dset1,dset2:CHUNK=20x10 -v</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-h5dump/">h5dump</a></i>(1), <i><a href="/docs/linux/man/1-h5ls/">h5ls</a></i>(1), <i><a href="/docs/linux/man/1-h5diff/">h5diff</a></i>(1), <i><a href="/docs/linux/man/1-h5import/">h5import</a></i>(1), <i><a href="/docs/linux/man/1-gif2h5/">gif2h5</a></i>(1), <i><a href="/docs/linux/man/1-h52gif/">h52gif</a></i>(1), <i>h5perf</i>(1), <i><a href="/docs/linux/man/1-h5repart/">h5repart</a></i>(1).</p>
