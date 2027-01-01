---
title: "PDL::IO::STL(3)"
name: "pdl-io-stl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-io-stl/"
description: "PDL::IO::STL – read/write 3D stereolithography files"
---

<p>PDL::IO::STL – read/write 3D stereolithography files</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::IO::STL;
 ($vertices, $faceidx, $colours) = rstl('owl.stl'); # read an STL file
 wstl('file.stl', $vertices, $faceidx, $colours); # write an STL file</code></pre><h2>DESCRIPTION</h2>
<p>Normal-vector information is currently ignored. The &quot;attribute byte count&quot;, used sometimes to store colour information, is currently ignored.</p>
<p>This module is based on CAD::Format::STL, but with &quot;binmode&quot; on opened filehandles and little-endian (i.e. network) order forced on the binary format.</p> <h2>FUNCTIONS</h2> <h3>rstl</h3>
<p>Read an STL file (ASCII or binary), returning vertices and face-indices.</p>

<pre> ($vertices, $faceidx, $colours) = rstl('owl.stl'); # read an STL file
</pre> <h3>wstl</h3>
<p>Simple PDL STL writer</p>

<pre>  wstl 'file.stl', $vertices, $faceidx;
  wstl 'file.stl', $vertices, $faceidx, \%OPTIONS;
  wstl $fh, $vertices, $faceidx, \%OPTIONS;
</pre>
<p>Passing a file-handle is supported, so multiple parts can be written to an ASCII file with several calls.</p>
<p>&quot;wstl&quot; accepts several options that may be passed in as a hash ref if desired:</p>
<dl> 
<dt>mode (default='binary')</dt> 
<dd>Whether to write out the file as ASCII or binary.</dd> 
<dt>name (default='part')</dt> 
<dd>The part name to use.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ed J, based on Eric Wilhelm's code in CAD::Format::STL.</p>
