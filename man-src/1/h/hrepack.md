---
title: "hrepack(1)"
name: "hrepack"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hrepack/"
description: "hrepack – copies an HDF file to a new file"
---

<p>hrepack – copies an HDF file to a new file</p> <h2>SYNOPSIS</h2>
<pre><code>hrepack
-i input -o output [-V] [-h] [-v] [-t comp_info] [-c chunk_info] [-f cfile] [-m size]</code></pre><h2>DESCRIPTION</h2>
<p><b>hrepack</b> copies an HDF file to a new file with/without compression and/or chunking.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b> <i>input</i></dt> 
<dd>input HDF File</dd> 
<dt><b>-o</b> <i>output</i></dt> 
<dd>output HDF File</dd> 
<dt><b>-V</b></dt> 
<dd>prints version of the HDF4 library and exits</dd> 
<dt><b>-h</b></dt> 
<dd>prints usage information</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-t</b> <i>comp_info</i></dt> 
<dd>compression type: '<i>comp_info</i>' is a string with the format &lt;object list&gt;:&lt;type of compression&gt;&lt;parameters&gt; <p>&lt;object list&gt; is a comma separated list of object names meaning apply compression only to those objects. '*' means all objects.</p> <p>&lt;type of compression&gt; can be:</p> </dd>
</dl>
<p>RLE</p><p>for RLE compression</p>
<p>HUFF</p>
<p>for Huffman</p>
<p>GZIP</p>
<p>for gzip</p>
<p>JPEG</p>
<p>for JPEG (for images only)</p>
<p>SZIP</p>
<p>for szip</p>
<p>NONE</p>
<p>to uncompress</p> <p>&lt;parameters&gt; is optional compression info</p>
<p>RLE</p><p>no parameter</p>
<p>HUFF</p>
<p>the skip-size</p>
<p>GZIP</p>
<p>the deflation level</p>
<p>JPEG</p>
<p>the quality factor</p>
<p>SZIP</p>
<p>pixels per block, compression mode (NN or EC)</p> 
<dl> 
<dt><b>-c</b> <i>chunk_info</i></dt> 
<dd>apply chunking. <i>chunk_info</i> is a string with the format &lt;object list&gt;:&lt;chunk information&gt; <p>&lt;object list&gt; is a comma separated list of object names meaning apply chunking only to those objects. '*' means all objects</p> <p>&lt;chunk information&gt; is the chunk size of each dimension: <i>dim_1 x dim_2 x ... dim_n</i> or NONE, to unchunk a previous chunked object</p> </dd> 
<dt><b>-f</b> <i>cfile</i></dt> 
<dd>file with compression information <b>-t</b> and <b>-c</b></dd> 
<dt><b>-m</b> <i>size</i></dt> 
<dd>do not compress objects smaller than size (bytes)</dd>
</dl> <h2>EXAMPLES</h2>
<p>compresses all objects in the file <i>file1.hdf</i>, using RLE compression</p>

<pre><b>hrepack</b> <b>-v</b> <b>-i</b> <i>file1.hdf</i> <b>-o</b> <i>file2.hdf</i> <b>-t</b> '*:RLE'
      </pre>
<p>applies Skipping Huffman compression with skip factor of 1, for objects /group1/A, /group2/B and C</p>

<pre><b>hrepack</b> <b>-v</b> <b>-i</b> <i>file1.hdf</i> <b>-o</b> <i>file2.hdf</i> <b>-t</b> '/group1/A,/group2/B,C:HUFF 1'
      </pre>
<p>applies RLE compression for object /group1/D.</p>
<p>applies chunking to objects D and E using a chunk size of 10 for the 2 dimensions</p>

<pre><b>hrepack</b> <b>-v</b> <b>-i</b> <i>file1.hdf</i> <b>-o</b> <i>file2.hdf</i> <b>-t</b> '/group1/D:RLE' <b>-c</b> 'D,E:10x10'
      </pre>
<p>uncompresses object A</p>

<pre><b>hrepack</b> <b>-v</b> <b>-i</b> <i>file1.hdf</i> <b>-o</b> <i>file2.hdf</i> <b>-t</b> 'A:NONE'
      </pre>
<p>applies SZIP compression to object A, with parameters 8 and NN</p>

<pre><b>hrepack</b> <b>-v</b> <b>-i</b> <i>file1.hdf</i> <b>-o</b> <i>file2.hdf</i> <b>-t</b> 'A:SZIP 8,NN'
      </pre>
<p>Note: the use of the verbose option -v is recommended</p>
