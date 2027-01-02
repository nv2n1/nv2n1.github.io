---
title: "adios2_iotest.mpi(1)"
name: "adios2_iotest-mpi"
section: "1"
letter: "a"
url: "/docs/linux/man/1-adios2_iotest-mpi/"
description: "adios2_iotest.mpi – ADIOS2 utility"
---

<p>adios2_iotest.mpi – ADIOS2 utility</p> <h2>SYNOPSIS</h2>
<pre><code>adios_iotest -a appid -c config {-s | -w} {-d d1[,d2,..,dN] | -D r1[,r2,..,rN]}[-x file]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-a</b> appID:</dt> 
<dd>unique number for each application in the workflow</dd>
</dl>
<p><b>-c</b> config: data specification config file</p>
<dl> 
<dt><b>-d</b> ...</dt> 
<dd>define process decomposition:</dd> 
<dt>d1:</dt> 
<dd>number of processes in 1st (slowest) dimension</dd> 
<dt>dN:</dt> 
<dd>number of processes in Nth dimension d1*d2*..*dN must equal the number of processes</dd> 
<dt><b>-D</b> ...</dt> 
<dd>define process decomposition ratio:</dd> 
<dt>r1:</dt> 
<dd>ratio of process decomposition in the 1st (slowest) dimension</dd> 
<dt>rN:</dt> 
<dd>ratio of process decomposition in the Nth dimension r1xr2x..xrN must scale up to process countcount without remainder</dd> 
<dt><b>-s</b> OR <b>-w</b>:</dt> 
<dd>strong or weak scaling. Dimensions in config are treated accordingly</dd> 
<dt><b>-x</b> file</dt> 
<dd>ADIOS configuration XML file</dd> 
<dt><b>--hdf5</b></dt> 
<dd>Use native Parallel HDF5 instead of ADIOS for I/O</dd> 
<dt><b>-v</b></dt> 
<dd>increase verbosity</dd> 
<dt><b>-h</b></dt> 
<dd>display this help</dd> 
<dt><b>-F</b></dt> 
<dd>turn on fixed I/O pattern explicitly</dd> 
<dt><b>-T</b></dt> 
<dd>turn on multi-threaded MPI (needed by SST/MPI)</dd> 
<dt><b>-p</b></dt> 
<dd>specify the path of the output explicitly</dd> 
<dt><b>-t</b></dt> 
<dd>print and dump the timing measured by the I/O timer</dd>
</dl>
