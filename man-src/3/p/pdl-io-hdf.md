---
title: "PDL::IO::HDF(3)"
name: "pdl-io-hdf"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-io-hdf/"
description: "PDL::IO::HDF – A PDL interface to the HDF4 library."
---

<p>PDL::IO::HDF – A PDL interface to the HDF4 library.</p> <h2>SYNOPSIS</h2>
<pre><code>  use PDL;
  use PDL::IO::HDF;
  # Open file 'foo.hdf' with all hdf interface:
  my $HDF = PDL::IO::HDF-&gt;new("foo.hdf");
  # You can call functions from either the SD or VS interfaces:
  $HDF-&gt;{SD}-&gt;SDget("Foo_data");
  $HDF-&gt;{VS}-&gt;VSgetnames();
  # To close the file:
  $HDF-&gt;close();</code></pre><h2>DESCRIPTION</h2>
<p>This library provides functions to manipulate HDF files with the SD, VS, and V HDF interfaces.</p>
<p>For more information on HDF, see http://hdf.ncsa.uiuc.edu/</p>
<p>The 'new' function of this package uses the 'new' functions for the individual HDF interfaces. This allows you to use all of the interfaces at one time (if you don't mind the extended syntax).</p>
<p>Actually using the HDF files comes down to using one of the particular interfaces, for that see the docs on those modules.</p> <h2>CONSTANTS</h2>
<p>These constants are now implemented using the perl 'use constant' pragma.</p>
<p>Previously, they were just scalars that were changeable (which is a no-no).</p>
<p>See <b>constant</b>(1) for more info on how to use these in your code.</p> <h3>Access Modes</h3>
<dl> 
<dt>DFACC_READ</dt> 
<dd>Open the file in read-only mode.</dd> 
<dt>DFACC_WRITE</dt> 
<dd>Open the file in write-only mode.</dd> 
<dt>DFACC_CREATE</dt> 
<dd>Clobber the file (create it if it doesn't exist, and then open with RW mode).</dd> 
<dt>DFACC_ALL</dt> 
<dd>Open the file in read-write mode.</dd> 
<dt>DFACC_RDONLY</dt> 
<dd>Same as DFACC_READ</dd> 
<dt>DFACC_RDWR</dt> 
<dd>Open the file in read-write mode.</dd>
</dl> <h3>VS Interface Interlacing Modes</h3>
<dl> 
<dt>FULL_INTERLACE</dt> 
 
<dt>NO_INTERLACE</dt> 

</dl> <h3>HDF4 Data Type Codes:</h3>
<dl> 
<dt>DFNT_UCHAR</dt> 
<dd>HDF's unsigned char ~= PDL's byte</dd> 
<dt>DFNT_CHAR</dt> 
<dd>HDF's char ~= PDL's byte</dd> 
<dt>DFNT_FLOAT32</dt> 
<dd>HDF's 32-bit float ~= PDL's float</dd> 
<dt>DFNT_FLOAT64</dt> 
<dd>HDF's 64-bit float ~= PDL's double</dd> 
<dt>DFNT_INT8</dt> 
<dd>HDF's 8-bit integer ~= PDL's byte</dd> 
<dt>DFNT_UINT8</dt> 
<dd>HDF's 8-bit unsigned integer ~= PDL's byte</dd> 
<dt>DFNT_INT16</dt> 
<dd>HDF's 16-bit integer ~= PDL's short</dd> 
<dt>DFNT_UINT16</dt> 
<dd>HDF's 16-bit unsigned integer ~= PDL's ushort</dd> 
<dt>DFNT_INT32</dt> 
<dd>HDF's 32-bit integer ~= PDL's long</dd> 
<dt>DFNT_INT64</dt> 
<dd>HDF's 32-bit integer ~= PDL's long</dd>
</dl> <h3>Misc. HDF Library Constants:</h3>
<dl> 
<dt>MAX_NC_NAME</dt> 
<dd>This is the max name length for SDS variables, attribtues, and just about anything else.</dd> 
<dt>MAX_VAR_DIMS</dt> 
<dd>This is the max number of dims a HDF variable can have.</dd>
</dl> <h2>CURRENT AUTHOR &amp; MAINTAINER</h2>
<p>Judd Taylor, Orbital Systems, Ltd. judd dot t at orbitalsystems dot com</p> <h2>PREVIOUS AUTHORS</h2>
<p>Patrick Leilde patrick.leilde@ifremer.fr contribs of Olivier Archer olivier.archer@ifremer.fr</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-pdl/">PDL</a></b>(1), <b>PDL::IO::HDF::SD</b>(1), <b>PDL::IO::HDF::VS</b>(1), <b>constant</b>(1).</p>
