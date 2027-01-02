---
title: "h5pcc.openmpi(1)"
name: "h5pcc-openmpi"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h5pcc-openmpi/"
description: "h5pcc – helper script to compile HDF5 C applications"
---

<p>h5pcc – helper script to compile HDF5 C applications</p> <h2>DESCRIPTION</h2>
<p>usage: h5pcc [OPTIONS] &lt;compile line&gt;</p>
<dl> 
 
<dd>OPTIONS:</dd>
</dl>
<dl> 
<dt><b>-help</b></dt> 
<dd>This help message.</dd> 
<dt><b>-echo</b></dt> 
<dd>Show all the shell commands executed</dd> 
<dt><b>-prefix</b>=<i>DIR</i></dt> 
<dd>Prefix directory to find HDF5 lib/ and include/</dd>
<dd>subdirectories [default: /usr]</dd></dl>
<p>usage: h5pcc [OPTIONS] &lt;compile line&gt;</p>
<dl> 
 
<dd>OPTIONS:</dd>
</dl>
<dl> 
<dt><b>-help</b></dt> 
<dd>This help message.</dd> 
<dt><b>-echo</b></dt> 
<dd>Show all the shell commands executed</dd> 
<dt><b>-prefix</b>=<i>DIR</i></dt> 
<dd>Prefix directory to find HDF5 lib/ and include/</dd>
<dd>subdirectories [default: /usr]</dd></dl>
<dl> 
<dt><b>-show</b></dt> 
<dd>Show the commands without executing them</dd> 
<dt><b>-showconfig</b></dt> 
<dd>Show the HDF5 library configuration summary</dd> 
<dt><b>-shlib</b></dt> 
<dd>Compile with shared HDF5 libraries [default for hdf5 built without static libraries]</dd> 
<dt><b>-noshlib</b></dt> 
<dd>Compile with static HDF5 libraries [default for hdf5 built with static libraries]</dd> 
<dt>&lt;compile line&gt;</dt> 
<dd>- the normal compile line options for your compiler.</dd> 
<dt>h5pcc uses the same compiler you used to compile</dt> 
<dd>HDF5. Check with your compiler's man pages for more information on which options are needed.</dd>
<dd>You can override the compiler, linker, and whether or not to use static or shared libraries to compile your program by setting the following environment variables accordingly:</dd></dl>
<dl> 
<dt>HDF5_CC</dt> 
<dd>- use a different C compiler</dd> 
<dt>HDF5_CLINKER</dt> 
<dd>- use a different linker</dd> 
<dt>HDF5_USE_SHLIB=[yes|no]</dt> 
<dd>- use shared or static version of the HDF5 library</dd> 
<dt>[default: no except when built with only</dt> 
<dd>shared libraries]</dd>
<dd>You can also add or change paths and flags to the compile line using the following environment varibles or by assigning them to their counterparts in the 'Things You Can Modify to Override...' section of h5pcc</dd></dl>
<dl> 
<dt>Variable</dt> 
<dd>Current value to be replaced</dd> 
<dt>HDF5_CPPFLAGS</dt> 
<dd>&quot;&quot;</dd> 
<dt>HDF5_CFLAGS</dt> 
<dd>&quot;&quot;</dd> 
<dt>HDF5_LDFLAGS</dt> 
<dd>&quot;&quot;</dd> 
<dt>HDF5_LIBS</dt> 
<dd>&quot;&quot;</dd>
<dd>Note that adding library paths to HDF5_LDFLAGS where another hdf5 version is located may link your program with that other hdf5 library version.</dd></dl>
