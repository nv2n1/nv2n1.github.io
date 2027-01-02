---
title: "pnetcdf_version(1)"
name: "pnetcdf_version"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pnetcdf_version/"
description: "pnetcdf_version – print the version information of PnetCDF library"
---

<p>pnetcdf_version – print the version information of PnetCDF library</p> <h2>SYNOPSIS</h2>
<pre><code>pnetcdf_version [-v] [-d] [-c] [-b] [-l] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>pnetcdf_version</b> prints the version information of PnetCDF library and the configure command line used to build the library.</p>
<p>If no argument is given, all information is printed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Version number of this PnetCDF release.</dd> 
<dt><b>-d</b></dt> 
<dd>Release date.</dd> 
<dt><b>-c</b></dt> 
<dd>Configure command-line arguments used to build this PnetCDF</dd> 
<dt><b>-b</b></dt> 
<dd>MPI compilers used to build this PnetCDF library</dd> 
<dt><b>-l</b></dt> 
<dd>LMOD PrgEnv module loaded, if available</dd> 
<dt><b>-h</b></dt> 
<dd>Print the available command-line options of pnetcdf_version  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Print all information about the PnetCDF library by running the command with no options.</p>
<p>% pnetcdf_version</p>

<pre>PnetCDF Version:    	1.15.0
PnetCDF Release date:	July 1, 2026
PnetCDF configure: 	    --with-mpi=/usr/local/bin
MPICC:  /opt/cray/pe/craype/2.7.35/bin/cc
        CFLAGS: -O2
        MPI standard version: 4.0
        MPI compiler vendor: Cray MPICH 9.0.1.498
        Base compiler: /usr/bin/gcc-14
        Base compiler version: gcc-14 (SUSE Linux) 14.3.0
MPICXX: /opt/cray/pe/craype/2.7.35/bin/CC
        CXXFLAGS: -O2
        Base compiler: /usr/bin/g++-14
        Base compiler version: g++-14 (SUSE Linux) 14.3.0
MPIF77: /opt/cray/pe/craype/2.7.35/bin/ftn
        FFLAGS: -O2
        Base compiler: /opt/cray/pe/gcc-native/14/bin/gfortran
        Base compiler version: GNU Fortran (SUSE Linux) 14.3.0
MPIF90: /opt/cray/pe/craype/2.7.35/bin/ftn
        FCFLAGS: -O2
        Base compiler: /opt/cray/pe/gcc-native/14/bin/gfortran
        Base compiler version: GNU Fortran (SUSE Linux) 14.3.0
LMOD module loaded:
        LMOD_VERSION                    8.7.60
        LMOD_FAMILY_PRGENV              PrgEnv-gnu
        LMOD_FAMILY_PRGENV_VERSION      8.6.0
        LMOD_FAMILY_COMPILER            gcc-native
        LMOD_FAMILY_COMPILER_VERSION    14
        LMOD_FAMILY_MPI                 cray-mpich
        LMOD_FAMILY_MPI_VERSION         9.0.1</pre>
 <h2>SEE ALSO</h2>
<p><b>pnetcdf</b>(3)</p> <h2>DATE</h2>
<p>July 1, 2026</p>
