---

title: "h5perf_serial(1)"
name: "h5perf_serial"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h5perf_serial/"
description: "h5perf_serial: – Measures HDF5 serial performance."
---

<p>h5perf_serial: – Measures HDF5 serial performance.</p> <h2>DESCRIPTION</h2>
<p>h5perf_serial: Version 1.8.7 usage: h5perf_serial [OPTIONS]</p>
<dl> 
 
<dd>OPTIONS</dd>
</dl>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print an usage message and exit</dd> 
<dt><b>-A</b> AL</dt> 
<dd>Which APIs to test [default: all of them]</dd> 
<dt><b>-c</b> SL</dt> 
<dd>Selects chunked storage and defines chunks dimensions and sizes [default: Off]</dd> 
<dt><b>-e</b> SL</dt> 
<dd>Dimensions and sizes of dataset [default: 100,200]</dd> 
<dt><b>-i</b> N</dt> 
<dd>Number of iterations to perform [default: 1]</dd> 
<dt><b>-r</b> NL</dt> 
<dd>Dimension access order (see below for description) [default: 1,2]</dd> 
<dt><b>-t</b></dt> 
<dd>Selects extendable dimensions for HDF5 dataset [default: Off]</dd> 
<dt><b>-v</b> VFD</dt> 
<dd>Selects file driver for HDF5 access [default: sec2]</dd> 
<dt><b>-w</b></dt> 
<dd>Perform write tests, not the read tests [default: Off]</dd> 
<dt><b>-x</b> SL</dt> 
<dd>Dimensions and sizes of the transfer buffer [default: 10,20]</dd> 
<dt>N</dt> 
<dd>- is an integer &gt; 0.</dd> 
<dt>S</dt> 
<dd>- is a size specifier, an integer &gt; 0 followed by a size indicator:</dd>
<dd>K - Kilobyte (1024) M - Megabyte (1048576) G - Gigabyte (1073741824)</dd> 
 
<dd>Example: '37M' is 37 megabytes or 38797312 bytes</dd> 
 
<dd>AL - is an API list. Valid values are:</dd> 
 
<dd>hdf5 - HDF5 posix - POSIX</dd> 
 
<dd>Example: <b>-A</b> posix,hdf5</dd> 
 
<dd>NL - is list of integers (N) separated by commas.</dd> 
 
<dd>Example: 1,2,3</dd> 
 
<dd>SL - is list of size specifiers (S) separated by commas.</dd> 
 
<dd>Example: 2K,2K,3K</dd> 
 
<dd>The example defines an object (dataset, tranfer buffer) with three dimensions. Be aware that as the number of dimensions increases, the the total size of the object increases exponentially.</dd></dl>
<dl> 
<dt>VFD</dt> 
<dd>- is an HDF5 file driver specifier. Valid values are:</dd>
<dd>sec2, stdio, core, split, multi, family, direct</dd> 
 
<dd>Dimension access order:</dd> 
 
<dd>Data access starts at the cardinal origin of the dataset using the transfer buffer. The next access occurs on a dataset region next to the previous one. For a multidimensional dataset, there are several directions as to where to proceed. This can be specified in the dimension access order. For example, <b>-r</b> 1,2 states that the tool should traverse dimension 1 first, and then dimension 2.</dd> 
 
<dd>Environment variables:</dd></dl>
<dl> 
<dt>HDF5_NOCLEANUP</dt> 
<dd>Do not remove data files if set [default remove]</dd> 
<dt>HDF5_PREFIX</dt> 
<dd>Data file prefix</dd>
</dl>
<p>usage: h5perf_serial [OPTIONS]</p>
<dl> 
 
<dd>OPTIONS</dd>
</dl>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print an usage message and exit</dd> 
<dt><b>-A</b> AL</dt> 
<dd>Which APIs to test [default: all of them]</dd> 
<dt><b>-c</b> SL</dt> 
<dd>Selects chunked storage and defines chunks dimensions and sizes [default: Off]</dd> 
<dt><b>-e</b> SL</dt> 
<dd>Dimensions and sizes of dataset [default: 100,200]</dd> 
<dt><b>-i</b> N</dt> 
<dd>Number of iterations to perform [default: 1]</dd> 
<dt><b>-r</b> NL</dt> 
<dd>Dimension access order (see below for description) [default: 1,2]</dd> 
<dt><b>-t</b></dt> 
<dd>Selects extendable dimensions for HDF5 dataset [default: Off]</dd> 
<dt><b>-v</b> VFD</dt> 
<dd>Selects file driver for HDF5 access [default: sec2]</dd> 
<dt><b>-w</b></dt> 
<dd>Perform write tests, not the read tests [default: Off]</dd> 
<dt><b>-x</b> SL</dt> 
<dd>Dimensions and sizes of the transfer buffer [default: 10,20]</dd> 
<dt>N</dt> 
<dd>- is an integer &gt; 0.</dd> 
<dt>S</dt> 
<dd>- is a size specifier, an integer &gt; 0 followed by a size indicator:</dd>
<dd>K - Kilobyte (1024) M - Megabyte (1048576) G - Gigabyte (1073741824)</dd> 
 
<dd>Example: '37M' is 37 megabytes or 38797312 bytes</dd> 
 
<dd>AL - is an API list. Valid values are:</dd> 
 
<dd>hdf5 - HDF5 posix - POSIX</dd> 
 
<dd>Example: <b>-A</b> posix,hdf5</dd> 
 
<dd>NL - is list of integers (N) separated by commas.</dd> 
 
<dd>Example: 1,2,3</dd> 
 
<dd>SL - is list of size specifiers (S) separated by commas.</dd> 
 
<dd>Example: 2K,2K,3K</dd> 
 
<dd>The example defines an object (dataset, tranfer buffer) with three dimensions. Be aware that as the number of dimensions increases, the the total size of the object increases exponentially.</dd></dl>
<dl> 
<dt>VFD</dt> 
<dd>- is an HDF5 file driver specifier. Valid values are:</dd>
<dd>sec2, stdio, core, split, multi, family, direct</dd> 
 
<dd>Dimension access order:</dd> 
 
<dd>Data access starts at the cardinal origin of the dataset using the transfer buffer. The next access occurs on a dataset region next to the previous one. For a multidimensional dataset, there are several directions as to where to proceed. This can be specified in the dimension access order. For example, <b>-r</b> 1,2 states that the tool should traverse dimension 1 first, and then dimension 2.</dd> 
 
<dd>Environment variables:</dd></dl>
<dl> 
<dt>HDF5_NOCLEANUP</dt> 
<dd>Do not remove data files if set [default remove]</dd> 
<dt>HDF5_PREFIX</dt> 
<dd>Data file prefix</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>h5perf_serial:</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>h5perf_serial:</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info h5perf_serial:</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
