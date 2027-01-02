---
title: "pnetcdf(3)"
name: "pnetcdf"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pnetcdf/"
description: "PnetCDF – Parallel library for accessing files in Network Common Data Form (CDF, CDF-2 and CDF-5 formats)"
---

<p>PnetCDF – Parallel library for accessing files in Network Common Data Form (CDF, CDF-2 and CDF-5 formats)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pnetcdf.h&gt;</code></pre><p>mpicc ... -lpnetcdf</p><p>Complete documentation for the PnetCDF libraries can be found at the PnetCDF website: http://cucis.ece.northwestern.edu/projects/PnetCDF/.</p><h2>LIBRARY VERSION</h2>
<p>This document describes PnetCDF APIs for the C programming language.</p>
<p><b>const char* ncmpi_inq_libvers()</b></p>
<p>(Corresponds to <b>nc_inq_libvers()</b> in netCDF)</p>
<p>Returns a string identifying the version of the PnetCDF library, and when it was built, like: &quot;1.15.0 of 2026-07-01&quot;.</p>
<p>The RCS <b><a href="/docs/linux/man/1-ident/">ident</a>(1)</b> command will find a string like &quot;$Id: @(#) PnetCDF library version 1.15.0 of 2026-07-01 $&quot; in the library. The SCCS <b><a href="/docs/linux/man/1-what/">what</a>(1)</b> command will find a string like &quot;PnetCDF library version 1.15.0 of 2026-07-01&quot;.</p> <h2>RETURN VALUES</h2>
<p>All PnetCDF functions (except <b>ncmpi_inq_libvers()</b> and <b>ncmpi_strerror()</b>) return an integer status.</p>
<p>If this returned status value is not equal to <b>NC_NOERR</b> (zero), it indicates that an error occurred. The possible status values are defined in system include file &lt;errno.h&gt; and in &quot;pnetcdf.h&quot;.</p>
<p><b>const char* ncmpi_strerror(int </b><i>status</i><b>)</b></p>
<p>(Corresponds to <b>nc_strerror()</b> in netCDF)</p>
<p>Returns a string textual translation of the <i>status</i> value, like &quot;Attribute or variable name contains illegal characters&quot; or &quot;No such file or directory&quot;.</p>
 <h2>FILE OPERATIONS</h2>
<p><b>int ncmpi_create(MPI_Comm </b><i>comm</i><b>, const char </b><i>path</i><b>[], int </b><i>cmode</i><b>, MPI_Info </b><i>info</i><b>, int* </b><i>ncid</i><b>)</b></p>
<p>(Corresponds to <b>nc_create()</b> in netCDF)</p>
<p>Creates a new netCDF dataset at <i>path</i> collectively by a group of MPI processes specified by <i>comm</i>, returning a netCDF ID in <i>ncid</i>. The argument <i>cmode</i> may include the bitwise-or of the following flags: <b>NC_NOCLOBBER</b> to protect existing datasets (default is <b>NC_CLOBBER</b>, silently blows them away), <b>NC_64BIT_OFFSET</b> to create a file in the 64-bit offset format (CDF-2), as opposed to classic format, the default, or <b>NC_64BIT_DATA</b> to create a file in the 64-bit data format (CDF-5). Use either <b>NC_64BIT_OFFSET</b> or <b>NC_64BIT_DATA</b>. The 64-bit offset format allows the creation of very large files with far fewer restrictions than netCDF classic format, but can only be read by the netCDF library version 3.6 or greater. Users are cautioned that files that use the 64-bit offset format will not be recognized by netCDF applications linked to an earlier version of the netCDF library than 3.6. Applications linked to version 3.6 or later will be able to transparently access either the classic format or 64-bit offset format. The 64-bit data format allows the creation of very large array variables. CDF-5 files currently will not be recognized by netCDF 3 or 4 library.</p>
<p>The argument <i>cmode</i> must be consistent among all MPI processes that collectively create the file. The argument <i>info</i> is an MPI info object. Users can use it to supply the file access hints further performance improvement. The hints include existing MPI-IO hints as well as hints defined and used in PnetCDF.</p>
<p>When a netCDF dataset is created, it is opened in <b>NC_WRITE</b> mode. When this function returns, the new netCDF dataset is in define mode.</p>
<p><b>int ncmpi_open(MPI_Comm </b><i>comm</i><b>, const char </b><i>path</i><b>[], int </b><i>mode</i><b>, MPI_Info </b><i>info</i><b>, int* </b><i>ncid</i><b>)</b></p>
<p>(Corresponds to <b>nc_open()</b> in netCDF)</p>
<p>Opens an existing netCDF dataset at <i>path</i> collectively by a group of MPI processes specified by <i>comm</i>, returning a netCDF ID in <i>ncid</i>. The type of access is described by the <i>mode</i> parameter, which may include the bitwise-or of the following flags: <b>NC_WRITE</b> for read-write access (default read-only).</p>

<p>The argument <i>mode</i> must be consistent among all MPI processes that collectively open the file. The argument <i>info</i> is an MPI info object. Users can use it to supply the file access hints further performance improvement. The hints include existing MPI-IO hints as well as hints defined and used in PnetCDF.</p>
<p><b>int ncmpi_redef(int </b><i>ncid</i><b>)</b></p>
<p>(Corresponds to <b>nc_redef()</b> in netCDF)</p>
<p>Puts an open netCDF dataset into define mode, so dimensions, variables, and attributes can be added or renamed and attributes can be deleted.</p>
<p><b>int ncmpi_enddef(int </b><i>ncid</i><b>)</b></p>
<p>(Corresponds to <b>nc_enddef()</b> in netCDF)</p>
<p>Takes an open netCDF dataset out of define mode. The changes made to the netCDF dataset while it was in define mode are checked and committed to disk if no problems occurred. After a successful call, variable data can be read or written to the dataset.</p>
<p><b>int ncmpi_sync(int </b><i>ncid</i><b>)</b></p>
<p>(Corresponds to <b>nc_sync()</b> in netCDF)</p>
<p>Data written by PnetCDF APIs may be cached by local file system on each compute node. This API flushes cached data by calling MPI_File_sync.</p>
<p><b>int ncmpi_abort(int </b><i>ncid</i><b>)</b></p>
<p>(Corresponds to <b>nc_abort()</b> in netCDF)</p>
<p>You don't need to call this function. This function is called automatically by <b>ncmpi_close()</b> if the netCDF was in define mode and something goes wrong with the commit. If the netCDF dataset isn't in define mode, then this function is equivalent to <b>ncmpi_close()</b>. If it is called after <b>ncmpi_redef()</b>, but before <b>ncmpi_enddef()</b>, the new definitions are not committed and the dataset is closed. If it is called after <b>ncmpi_create()</b> but before <b>ncmpi_enddef()</b>, the dataset disappears.</p>
<p><b>int ncmpi_close(int </b><i>ncid</i><b>)</b></p>
<p>(Corresponds to <b>nc_close()</b> in netCDF)</p>
<p>Closes an open netCDF dataset. If the dataset is in define mode, <b>ncmpi_enddef()</b> will be called before closing. After a dataset is closed, its ID may be reassigned to another dataset.</p>
<p><b>int ncmpi_inq(int </b><i>ncid</i><b>, int* </b><i>ndims</i><b>, int* </b><i>nvars</i><b>,</b> <b>int* </b><i>natts</i><b>, int* </b><i>unlimdimid</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq()</b> in netCDF)</p>
<p><b>int ncmpi_inq_ndims(int </b><i>ncid</i><b>, int* </b><i>ndims</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_ndims()</b> in netCDF)</p>
<p><b>int ncmpi_inq_nvars(int </b><i>ncid</i><b>, int* </b><i>nvars</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_nvars()</b> in netCDF)</p>
<p><b>int ncmpi_inq_natts(int </b><i>ncid</i><b>, int* </b><i>natts</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_natts()</b> in netCDF)</p>
<p><b>int ncmpi_inq_unlimdim(int </b><i>ncid</i><b>, int* </b><i>unlimdimid</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_unlimdim()</b> in netCDF)</p>
<p><b>int ncmpi_inq_format(int </b><i>ncid</i><b>, int* </b><i>formatn</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_format()</b> in netCDF)</p>
<p>Use these functions to find out what is in a netCDF dataset. Upon successful return, <i>ndims</i> will contain the number of dimensions defined for this netCDF dataset, <i>nvars</i> will contain the number of variables, <i>natts</i> will contain the number of attributes, and <i>unlimdimid</i> will contain the dimension ID of the unlimited dimension if one exists, or -1 otherwise. <i>formatn</i> will contain the version number of the dataset &lt;format&gt;, one of <b>NC_FORMAT_CLASSIC</b>, <b>NC_FORMAT_64BIT</b>, or <b>NC_FORMAT_64BIT_DATA</b>. If any of the return parameters is a <b>NULL</b> pointer, then the corresponding information will not be returned; hence, no space need be allocated for it.</p>
<p><b>int ncmpi_def_dim(int </b><i>ncid</i><b>, const char </b><i>name</i><b>[], MPI_Offset </b><i>len</i><b>, int* </b><i>dimid</i><b>)</b></p>
<p>(Corresponds to <b>nc_def_dim()</b> in netCDF)</p>
<p>Adds a new dimension to an open netCDF dataset, which must be in define mode. <i>name</i> is the dimension name. If <i>dimid</i> is not a <b>NULL</b> pointer then upon successful completion <i>dimid</i> will contain the dimension ID of the newly created dimension.</p>
 <h2>DIMENSIONS</h2>
<p><b>int ncmpi_inq_dimid(int </b><i>ncid</i><b>, const char </b><i>name</i><b>[], int* </b><i>dimid</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_dimid()</b> in netCDF)</p>
<p>Given a dimension name, returns the ID of a netCDF dimension in <i>dimid</i>.</p>
<p><b>int ncmpi_inq_dim(int </b><i>ncid</i><b>, int </b><i>dimid</i><b>, char </b><i>name</i><b>[], MPI_Offset* </b><i>len</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_dim()</b> in netCDF)</p>
<p><b>int ncmpi_inq_dimname(int </b><i>ncid</i><b>, int </b><i>dimid</i><b>, char </b><i>name</i><b>[])</b></p>
<p>(Corresponds to <b>nc_inq_dimname()</b> in netCDF)</p>
<p><b>int ncmpi_inq_dimlen(int </b><i>ncid</i><b>, int </b><i>dimid</i><b>, MPI_Offset* </b><i>len</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_dimlen()</b> in netCDF)</p>
<p>Use these functions to find out about a dimension. If either the <i>name</i> argument or <i>len</i> argument is a <b>NULL</b> pointer, then the associated information will not be returned. Otherwise, <i>name</i> should be big enough (<b>NC_MAX_NAME</b>) to hold the dimension name as the name will be copied into your storage. The length return parameter, <i>len</i> will contain the size of the dimension. For the unlimited dimension, the returned length is the current maximum value used for writing into any of the variables which use the dimension.</p>
<p><b>int ncmpi_rename_dim(int </b><i>ncid</i><b>, int </b><i>dimid</i><b>, const char </b><i>name</i><b>[])</b></p>
<p>(Corresponds to <b>nc_rename_dim()</b> in netCDF)</p>
<p>Renames an existing dimension in an open netCDF dataset. If the new name is longer than the old name, the netCDF dataset must be in define mode. You cannot rename a dimension to have the same name as another dimension.</p> <h2>VARIABLES</h2>
<p><b>int ncmpi_def_var(int </b><i>ncid</i><b>, const char </b><i>name</i><b>[], nc_type </b><i>xtype</i><b>, int </b><i>ndims</i><b>, const int </b><i>dimids</i><b>[], int* </b><i>varid</i><b>)</b></p>
<p>(Corresponds to <b>nc_def_var()</b> in netCDF)</p>
<p>Adds a new variable to a netCDF dataset. The netCDF must be in define mode. If not <b>NULL</b>, then <i>varid</i> will be set to the netCDF variable ID. <i>ndims</i> will be the number of dimensions for the variable. <i>name</i> will be the name of the netCDF variable. <i>xtype</i> is the external, netCDF type of the variable and should be one of <b>NC_BYTE</b> <b>NC_CHAR</b>, <b>NC_SHORT</b>, <b>NC_INT</b>, <b>NC_FLOAT</b>, or <b>NC_DOUBLE</b>, for CDF-1 and CDF-2 file formats. CDF-5 defines additional external types: <b>NC_UBYTE</b>, <b>NC_USHORT</b>, <b>NC_UINT</b>, <b>NC_INT64</b>, and <b>NC_UINT64</b>. <i>dimids</i> argument is a vector of ndims dimension IDs corresponding to the variable dimensions.</p>
<p><b>int ncmpi_inq_varid(int </b><i>ncid</i><b>, const char </b><i>name</i><b>[], int* </b><i>varid</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_varid()</b> in netCDF)</p>
<p>Returns the ID of a netCDF variable in <i>varid</i> given its name.</p>
<p><b>int ncmpi_inq_var(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, char </b><i>name</i><b>[], nc_type* </b><i>xtype</i><b>, int* </b><i>ndims</i><b>, int </b><i>dimids</i><b>[],</b> <b>int* </b><i>natts</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_var()</b> in netCDF)</p>
<p><b>int ncmpi_inq_varname(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, char </b><i>name</i><b>[])</b></p>
<p>(Corresponds to <b>nc_inq_varname()</b> in netCDF)</p>
<p><b>int ncmpi_inq_vartype(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, nc_type* </b><i>xtype</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_vartype()</b> in netCDF)</p>
<p><b>int ncmpi_inq_varndims(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, int* </b><i>ndims</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_varndims()</b> in netCDF)</p>
<p><b>int ncmpi_inq_vardimid(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, int </b><i>dimids</i><b>[])</b></p>
<p>(Corresponds to <b>nc_inq_vardimid()</b> in netCDF)</p>
<p><b>int ncmpi_inq_varnatts(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, int* </b><i>natts</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_varnatts()</b> in netCDF)</p>
<p>Returns information about a netCDF variable, given its ID. If any of the return parameters (<i>name</i>, <i>xtype</i>, <i>ndims</i>, <i>dimids</i>, or <i>natts</i>) is a <b>NULL</b> pointer, then the corresponding information will not be returned; hence, no space need be allocated for it.</p>
<p><b>int ncmpi_rename_var(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[])</b></p>
<p>(Corresponds to <b>nc_rename_var()</b> in netCDF)</p>
<p>Changes the name of a netCDF variable. If the new name is longer than the old name, the netCDF must be in define mode. You cannot rename a variable to have the name of any existing variable.</p>
 <h2>WRITING AND READING WHOLE VARIABLES</h2>
<p><b>int ncmpi_put_var_text(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_var_text()</b> in netCDF)</p>
<p><b>int ncmpi_put_var_uchar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const unsigned char </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_var_uchar()</b> in netCDF)</p>
<p><b>int ncmpi_put_var_schar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const signed char </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_var_schar()</b> in netCDF)</p>
<p><b>int ncmpi_put_var_short(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const short </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_var_short()</b> in netCDF)</p>
<p><b>int ncmpi_put_var_int(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const int </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_var_int()</b> in netCDF)</p>
<p><b>int ncmpi_put_var_long(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const long </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_var_long()</b> in netCDF)</p>
<p><b>int ncmpi_put_var_float(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const float </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_var_float()</b> in netCDF)</p>
<p><b>int ncmpi_put_var_double(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const double </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_var_double()</b> in netCDF)</p>

<p>Writes an entire netCDF variable (i.e. all the values). The netCDF dataset must be open and in data mode. The type of the data is specified in the function name, and it is converted to the external type of the specified variable, if possible, otherwise an <b>NC_ERANGE</b> error is returned. Note that rounding is not performed during the conversion. Floating point numbers are truncated when converted to integers.</p>
<p><b>int ncmpi_get_var_text(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, char </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_var_text()</b> in netCDF)</p>
<p><b>int ncmpi_get_var_uchar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, unsigned char </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_var_uchar()</b> in netCDF)</p>
<p><b>int ncmpi_get_var_schar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, signed char </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_var_schar()</b> in netCDF)</p>
<p><b>int ncmpi_get_var_short(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, short </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_var_short()</b> in netCDF)</p>
<p><b>int ncmpi_get_var_int(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, int </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_var_int()</b> in netCDF)</p>
<p><b>int ncmpi_get_var_long(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, long </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_var_long()</b> in netCDF)</p>
<p><b>int ncmpi_get_var_float(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, float </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_var_float()</b> in netCDF)</p>
<p><b>int ncmpi_get_var_double(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, double </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_var_double()</b> in netCDF)</p>

<p>Reads an entire netCDF variable (i.e. all the values). The netCDF dataset must be open and in data mode. The data is converted from the external type of the specified variable, if necessary, to the type specified in the function name. If conversion is not possible, an <b>NC_ERANGE</b> error is returned.</p> <h2>WRITING AND READING ONE DATUM</h2>
<p><b>int ncmpi_put_var1_text(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>index</i><b>[], char </b><i>*out</i><b>)</b></p>
<p>(Corresponds to <b>nc_put_var1_text()</b> in netCDF)</p>
<p><b>int ncmpi_put_var1_uchar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>index</i><b>[], unsigned char </b><i>*out</i><b>)</b></p>
<p>(Corresponds to <b>nc_put_var1_uchar()</b> in netCDF)</p>
<p><b>int ncmpi_put_var1_schar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>index</i><b>[], signed char </b><i>*out</i><b>)</b></p>
<p>(Corresponds to <b>nc_put_var1_schar()</b> in netCDF)</p>
<p><b>int ncmpi_put_var1_short(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>index</i><b>[], short </b><i>*out</i><b>)</b></p>
<p>(Corresponds to <b>nc_put_var1_short()</b> in netCDF)</p>
<p><b>int ncmpi_put_var1_int(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>index</i><b>[], int </b><i>*out</i><b>)</b></p>
<p>(Corresponds to <b>nc_put_var1_int()</b> in netCDF)</p>
<p><b>int ncmpi_put_var1_long(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>index</i><b>[], long </b><i>*out</i><b>)</b></p>
<p>(Corresponds to <b>nc_put_var1_long()</b> in netCDF)</p>
<p><b>int ncmpi_put_var1_float(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>index</i><b>[], float </b><i>*out</i><b>)</b></p>
<p>(Corresponds to <b>nc_put_var1_float()</b> in netCDF)</p>
<p><b>int ncmpi_put_var1_double(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>index</i><b>[], double </b><i>*out</i><b>)</b></p>
<p>(Corresponds to <b>nc_put_var1_double()</b> in netCDF)</p>

<p>Puts a single data value into a variable at the position <i>index</i> of an open netCDF dataset that is in data mode. The type of the data is specified in the function name, and it is converted to the external type of the specified variable, if possible, otherwise an <b>NC_ERANGE</b> error is returned.</p>
<p><b>int ncmpi_get_var1_text(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>index</i><b>[], char* </b><i>in</i><b>)</b></p>
<p>(Corresponds to <b>nc_get_var1_text()</b> in netCDF)</p>
<p><b>int ncmpi_get_var1_uchar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>index</i><b>[], unsigned char* </b><i>in</i><b>)</b></p>
<p>(Corresponds to <b>nc_get_var1_uchar()</b> in netCDF)</p>
<p><b>int ncmpi_get_var1_schar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>index</i><b>[], signed char* </b><i>in</i><b>)</b></p>
<p>(Corresponds to <b>nc_get_var1_schar()</b> in netCDF)</p>
<p><b>int ncmpi_get_var1_short(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>index</i><b>[], short* </b><i>in</i><b>)</b></p>
<p>(Corresponds to <b>nc_get_var1_short()</b> in netCDF)</p>
<p><b>int ncmpi_get_var1_int(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>index</i><b>[], int* </b><i>in</i><b>)</b></p>
<p>(Corresponds to <b>nc_get_var1_int()</b> in netCDF)</p>
<p><b>int ncmpi_get_var1_long(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>index</i><b>[], long* </b><i>in</i><b>)</b></p>
<p>(Corresponds to <b>nc_get_var1_long()</b> in netCDF)</p>
<p><b>int ncmpi_get_var1_float(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>index</i><b>[], float* </b><i>in</i><b>)</b></p>
<p>(Corresponds to <b>nc_get_var1_float()</b> in netCDF)</p>
<p><b>int ncmpi_get_var1_double(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>index</i><b>[], double* </b><i>in</i><b>)</b></p>
<p>(Corresponds to <b>nc_get_var1_double()</b> in netCDF)</p>

<p>Gets a single data value from a variable at the position <i>index</i> of an open netCDF dataset that is in data mode. The data is converted from the external type of the specified variable, if necessary, to the type specified in the function name. If conversion is not possible, an <b>NC_ERANGE</b> error is returned.</p> <h2>WRITING AND READING AN ARRAY</h2>
<p><b>int ncmpi_put_vara_text(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const char </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_vara_text()</b> in netCDF)</p>
<p><b>int ncmpi_put_vara_uchar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const unsigned char </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_vara_uchar()</b> in netCDF)</p>
<p><b>int ncmpi_put_vara_schar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const signed char </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_vara_schar()</b> in netCDF)</p>
<p><b>int ncmpi_put_vara_short(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const short </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_vara_short()</b> in netCDF)</p>
<p><b>int ncmpi_put_vara_int(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const int </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_vara_int()</b> in netCDF)</p>
<p><b>int ncmpi_put_vara_long(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const long </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_vara_long()</b> in netCDF)</p>
<p><b>int ncmpi_put_vara_float(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const float </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_vara_float()</b> in netCDF)</p>
<p><b>int ncmpi_put_vara_double(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const double </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_vara_double()</b> in netCDF)</p>

<p>Writes an array section of values into a netCDF variable of an open netCDF dataset, which must be in data mode. The array section is specified by the <i>start</i> and <i>count</i> vectors, which give the starting index and count of values along each dimension of the specified variable. The type of the data is specified in the function name and is converted to the external type of the specified variable, if possible, otherwise an <b>NC_ERANGE</b> error is returned.</p>
<p><b>int ncmpi_get_vara_text(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], char </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_vara_text()</b> in netCDF)</p>
<p><b>int ncmpi_get_vara_uchar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], unsigned char </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_vara_uchar()</b> in netCDF)</p>
<p><b>int ncmpi_get_vara_schar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], signed char </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_vara_schar()</b> in netCDF)</p>
<p><b>int ncmpi_get_vara_short(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], short </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_vara_short()</b> in netCDF)</p>
<p><b>int ncmpi_get_vara_int(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], int </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_vara_int()</b> in netCDF)</p>
<p><b>int ncmpi_get_vara_long(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], long </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_vara_long()</b> in netCDF)</p>
<p><b>int ncmpi_get_vara_float(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], float </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_vara_float()</b> in netCDF)</p>
<p><b>int ncmpi_get_vara_double(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], double </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_vara_double()</b> in netCDF)</p>

<p>Reads an array section of values from a netCDF variable of an open netCDF dataset, which must be in data mode. The array section is specified by the <i>start</i> and <i>count</i> vectors, which give the starting index and count of values along each dimension of the specified variable. The data is converted from the external type of the specified variable, if necessary, to the type specified in the function name. If conversion is not possible, an <b>NC_ERANGE</b> error is returned.</p> <h2>WRITING AND READING A SLICED ARRAY</h2>
<p><b>int ncmpi_put_vars_text(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const char </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_vars_text()</b> in netCDF)</p>
<p><b>int ncmpi_put_vars_uchar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const unsigned char </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_vars_uchar()</b> in netCDF)</p>
<p><b>int ncmpi_put_vars_schar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const signed char </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_vars_schar()</b> in netCDF)</p>
<p><b>int ncmpi_put_vars_short(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const short </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_vars_short()</b> in netCDF)</p>
<p><b>int ncmpi_put_vars_int(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const int </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_vars_int()</b> in netCDF)</p>
<p><b>int ncmpi_put_vars_long(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const long </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_vars_long()</b> in netCDF)</p>
<p><b>int ncmpi_put_vars_float(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const float </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_vars_float()</b> in netCDF)</p>
<p><b>int ncmpi_put_vars_double(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const double </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_vars_double()</b> in netCDF)</p>

<p>These functions are used for <i>strided output</i>, which is like the array section output described above, except that the sampling stride (the interval between accessed values) is specified for each dimension. For an explanation of the sampling stride vector, see COMMON ARGUMENTS DESCRIPTIONS below.</p>
<p><b>int ncmpi_get_vars_text(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], char </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_vars_text()</b> in netCDF)</p>
<p><b>int ncmpi_get_vars_uchar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], unsigned char </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_vars_uchar()</b> in netCDF)</p>
<p><b>int ncmpi_get_vars_schar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], signed char </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_vars_schar()</b> in netCDF)</p>
<p><b>int ncmpi_get_vars_short(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], short </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_vars_short()</b> in netCDF)</p>
<p><b>int ncmpi_get_vars_int(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], int </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_vars_int()</b> in netCDF)</p>
<p><b>int ncmpi_get_vars_long(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], long </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_vars_long()</b> in netCDF)</p>
<p><b>int ncmpi_get_vars_float(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], float </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_vars_float()</b> in netCDF)</p>
<p><b>int ncmpi_get_vars_double(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], double </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_vars_double()</b> in netCDF)</p>

<p>These functions are used for <i>strided input</i>, which is like the array section input described above, except that the sampling stride (the interval between accessed values) is specified for each dimension. For an explanation of the sampling stride vector, see COMMON ARGUMENTS DESCRIPTIONS below.</p> <h2>WRITING AND READING A MAPPED ARRAY</h2>
<p><b>int ncmpi_put_varm_text(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const MPI_Offset </b><i>imap</i><b>[], const char </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_varm_text()</b> in netCDF)</p>
<p><b>int ncmpi_put_varm_uchar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const MPI_Offset </b><i>imap</i><b>[], const unsigned char </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_varm_uchar()</b> in netCDF)</p>
<p><b>int ncmpi_put_varm_schar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const MPI_Offset </b><i>imap</i><b>[], const signed char </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_varm_schar()</b> in netCDF)</p>
<p><b>int ncmpi_put_varm_short(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const MPI_Offset </b><i>imap</i><b>[], const short </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_varm_short()</b> in netCDF)</p>
<p><b>int ncmpi_put_varm_int(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const MPI_Offset </b><i>imap</i><b>[], const int </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_varm_int()</b> in netCDF)</p>
<p><b>int ncmpi_put_varm_long(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const MPI_Offset </b><i>imap</i><b>[], const long </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_varm_long()</b> in netCDF)</p>
<p><b>int ncmpi_put_varm_float(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const MPI_Offset </b><i>imap</i><b>[], const float </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_varm_float()</b> in netCDF)</p>
<p><b>int ncmpi_put_varm_double(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const MPI_Offset </b><i>imap</i><b>[], const double </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_varm_double()</b> in netCDF)</p>

<p>These functions are used for <i>mapped output</i>, which is like strided output described above, except that an additional index mapping vector is provided to specify the in-memory arrangement of the data values. For an explanation of the index mapping vector, see COMMON ARGUMENTS DESCRIPTIONS below.</p>
<p><b>int ncmpi_get_varm_text(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const MPI_Offset </b><i>imap</i><b>[], char </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_varm_text()</b> in netCDF)</p>
<p><b>int ncmpi_get_varm_uchar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const MPI_Offset </b><i>imap</i><b>[], unsigned char </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_varm_uchar()</b> in netCDF)</p>
<p><b>int ncmpi_get_varm_schar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const MPI_Offset </b><i>imap</i><b>[], signed char </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_varm_schar()</b> in netCDF)</p>
<p><b>int ncmpi_get_varm_short(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const MPI_Offset </b><i>imap</i><b>[], short </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_varm_short()</b> in netCDF)</p>
<p><b>int ncmpi_get_varm_int(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const MPI_Offset </b><i>imap</i><b>[], int </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_varm_int()</b> in netCDF)</p>
<p><b>int ncmpi_get_varm_long(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const MPI_Offset </b><i>imap</i><b>[], long </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_varm_long()</b> in netCDF)</p>
<p><b>int ncmpi_get_varm_float(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const MPI_Offset </b><i>imap</i><b>[], float </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_varm_float()</b> in netCDF)</p>
<p><b>int ncmpi_get_varm_double(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const MPI_Offset </b><i>start</i><b>[], const MPI_Offset </b><i>count</i><b>[], const MPI_Offset </b><i>stride</i><b>[], const MPI_Offset </b><i>imap</i><b>[], double </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_varm_double()</b> in netCDF)</p>

<p>These functions are used for <i>mapped input</i>, which is like strided input described above, except that an additional index mapping vector is provided to specify the in-memory arrangement of the data values. For an explanation of the index mapping vector, see COMMON ARGUMENTS DESCRIPTIONS below.</p> <h2>ATTRIBUTES</h2>
<p><b>int ncmpi_put_att_text(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], nc_type </b><i>xtype</i><b>, MPI_Offset </b><i>len</i><b>, const char </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_att_text()</b> in netCDF)</p>
<p><b>int ncmpi_put_att_uchar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], nc_type </b><i>xtype</i><b>, MPI_Offset </b><i>len</i><b>, const unsigned char </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_att_uchar()</b> in netCDF)</p>
<p><b>int ncmpi_put_att_schar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], nc_type </b><i>xtype</i><b>, MPI_Offset </b><i>len</i><b>, const signed char </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_att_schar()</b> in netCDF)</p>
<p><b>int ncmpi_put_att_short(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], nc_type </b><i>xtype</i><b>, MPI_Offset </b><i>len</i><b>, const short </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_att_short()</b> in netCDF)</p>
<p><b>int ncmpi_put_att_int(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], nc_type </b><i>xtype</i><b>, MPI_Offset </b><i>len</i><b>, const int </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_att_int()</b> in netCDF)</p>
<p><b>int ncmpi_put_att_long(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], nc_type </b><i>xtype</i><b>, MPI_Offset </b><i>len</i><b>, const long </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_att_long()</b> in netCDF)</p>
<p><b>int ncmpi_put_att_float(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], nc_type </b><i>xtype</i><b>, MPI_Offset </b><i>len</i><b>, const float </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_att_float()</b> in netCDF)</p>
<p><b>int ncmpi_put_att_double(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], nc_type </b><i>xtype</i><b>, MPI_Offset </b><i>len</i><b>, const double </b><i>out</i><b>[])</b></p>
<p>(Corresponds to <b>nc_put_att_double()</b> in netCDF)</p>

<p><b>int ncmpi_put_att(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], nc_type </b><i>xtype</i><b>, MPI_Offset </b><i>len</i><b>, void * </b><i>ip</i><b>)</b></p>
<p>(Corresponds to <b>nc_put_att()</b> in netCDF)</p>
<p><b>int ncmpi_get_att(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], void ** </b><i>ip</i><b>)</b></p>
<p>(Corresponds to <b>nc_get_att()</b> in netCDF)</p>
<p>Unlike variables, attributes do not have separate functions for defining and writing values. This family of functions defines a new attribute with a value or changes the value of an existing attribute. If the attribute is new, or if the space required to store the attribute value is greater than before, the netCDF dataset must be in define mode. The parameter <i>len</i> is the number of values from <i>out</i> to transfer. It is often one, except that for <b>ncmpi_put_att_text()</b> it will usually be <b>strlen(</b><i>out</i><b>)</b>.</p>
<p>For these functions, the type component of the function name refers to the in-memory type of the value, whereas the <i>xtype</i> argument refers to the external type for storing the value. An <b>NC_ERANGE</b> error results if a conversion between these types is not possible. In this case the value is represented with the appropriate fill-value for the associated external type.</p>
<p><b>int ncmpi_inq_attname(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, int </b><i>attnum</i><b>, char </b><i>name</i><b>[])</b></p>
<p>(Corresponds to <b>nc_inq_attname()</b> in netCDF)</p>
<p>Gets the name of an attribute, given its variable ID and attribute number. This function is useful in generic applications that need to get the names of all the attributes associated with a variable, since attributes are accessed by name rather than number in all other attribute functions. The number of an attribute is more volatile than the name, since it can change when other attributes of the same variable are deleted. The attributes for each variable are numbered from 0 (the first attribute) to <i>nvatts</i>-1, where <i>nvatts</i> is the number of attributes for the variable, as returned from a call to <b>ncmpi_inq_varnatts()</b>. If the <i>name</i> parameter is a <b>NULL</b> pointer, no name will be returned and no space need be allocated.</p>
<p><b>int ncmpi_inq_att(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], nc_type* </b><i>xtype</i><b>, MPI_Offset* </b><i>len</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_att()</b> in netCDF)</p>
<p><b>int ncmpi_inq_attid(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], int* </b><i>attnum</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_attid()</b> in netCDF)</p>
<p><b>int ncmpi_inq_atttype(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], nc_type* </b><i>xtype</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_atttype()</b> in netCDF)</p>
<p><b>int ncmpi_inq_attlen(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], MPI_Offset* </b><i>len</i><b>)</b></p>
<p>(Corresponds to <b>nc_inq_attlen()</b> in netCDF)</p>
<p>These functions return information about a netCDF attribute, given its variable ID and name. The information returned is the external type in <i>xtype</i> and the number of elements in the attribute as <i>len</i>. If any of the return arguments is a <b>NULL</b> pointer, the specified information will not be returned.</p>
<p><b>int ncmpi_copy_att(int </b><i>ncid</i><b>, int </b><i>varid_in</i><b>, const char </b><i>name</i><b>[], int </b><i>ncid_out</i><b>, int </b><i>varid_out</i><b>)</b></p>
<p>(Corresponds to <b>nc_copy_att()</b> in netCDF)</p>
<p>Copies an attribute from one netCDF dataset to another. It can also be used to copy an attribute from one variable to another within the same netCDF. <i>ncid_in</i> is the netCDF ID of an input netCDF dataset from which the attribute will be copied. <i>varid_in</i> is the ID of the variable in the input netCDF dataset from which the attribute will be copied, or <b>NC_GLOBAL</b> for a global attribute. <i>name</i> is the name of the attribute in the input netCDF dataset to be copied. <i>ncid_out</i> is the netCDF ID of the output netCDF dataset to which the attribute will be copied. It is permissible for the input and output netCDF ID's to be the same. The output netCDF dataset should be in define mode if the attribute to be copied does not already exist for the target variable, or if it would cause an existing target attribute to grow. <i>varid_out</i> is the ID of the variable in the output netCDF dataset to which the attribute will be copied, or <b>NC_GLOBAL</b> to copy to a global attribute.</p>
<p><b>int ncmpi_rename_att(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], const char </b><i>newname</i><b>[])</b></p>
<p>(Corresponds to <b>nc_rename_att()</b> in netCDF)</p>
<p>Changes the name of an attribute. If the new name is longer than the original name, the netCDF must be in define mode. You cannot rename an attribute to have the same name as another attribute of the same variable. <i>name</i> is the original attribute name. <i>newname</i> is the new name to be assigned to the specified attribute. If the new name is longer than the old name, the netCDF dataset must be in define mode.</p>
<p><b>int ncmpi_del_att(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[])</b></p>
<p>(Corresponds to <b>nc_del_att()</b> in netCDF)</p>
<p>Deletes an attribute from a netCDF dataset. The dataset must be in define mode.</p>
<p><b>int ncmpi_get_att_text(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], char </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_att_text()</b> in netCDF)</p>
<p><b>int ncmpi_get_att_uchar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], unsigned char </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_att_uchar()</b> in netCDF)</p>
<p><b>int ncmpi_get_att_schar(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], signed char </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_att_schar()</b> in netCDF)</p>
<p><b>int ncmpi_get_att_short(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], short </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_att_short()</b> in netCDF)</p>
<p><b>int ncmpi_get_att_int(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], int </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_att_int()</b> in netCDF)</p>
<p><b>int ncmpi_get_att_long(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], long </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_att_long()</b> in netCDF)</p>
<p><b>int ncmpi_get_att_float(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], float </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_att_float()</b> in netCDF)</p>
<p><b>int ncmpi_get_att_double(int </b><i>ncid</i><b>, int </b><i>varid</i><b>, const char </b><i>name</i><b>[], double </b><i>in</i><b>[])</b></p>
<p>(Corresponds to <b>nc_get_att_double()</b> in netCDF)</p>

<p>Gets the value(s) of a netCDF attribute, given its variable ID and name. Converts from the external type to the type specified in the function name, if possible, otherwise returns an <b>NC_ERANGE</b> error. All elements of the vector of attribute values are returned, so you must allocate enough space to hold them. If you don't know how much space to reserve, call <b>ncmpi_inq_attlen()</b> first to find out the length of the attribute.</p> <h2>COMMON ARGUMENT DESCRIPTIONS</h2>
<p>In this section we define some common arguments which are used in the &quot;FUNCTION DESCRIPTIONS&quot; section.</p>
<dl> 
<dt>int <i>ncid</i></dt> 
<dd>is the netCDF ID returned from a previous, successful call to <b>ncmpi_open()</b> or <b>ncmpi_create()</b></dd> 
<dt>char <i>name</i>[]</dt> 
<dd>is the name of a dimension, variable, or attribute. The names of dimensions, variables and attributes consist of arbitrary sequences of alphanumeric characters (as well as underscore '_', period '.' and hyphen '-'), beginning with a letter or underscore. (However names commencing with underscore are reserved for system use.) Case is significant in netCDF names. A zero-length name is not allowed. As an input argument, it shall be a pointer to a 0-terminated string; as an output argument, it shall be the address of a buffer in which to hold such a string. The maximum allowable number of characters (excluding the terminating 0) is <b>NC_MAX_NAME</b>.</dd> 
<dt>nc_type <i>xtype</i></dt> 
<dd>specifies the external data type of a netCDF variable or attribute and is one of the following: <b>NC_BYTE</b>, <b>NC_CHAR</b>, <b>NC_SHORT</b>, <b>NC_INT</b>, <b>NC_FLOAT</b>, or <b>NC_DOUBLE</b> for CDF-1 and CDF-2 file formats. These are used to specify 8-bit integers, characters, 16-bit integers, 32-bit integers, 32-bit IEEE floating point numbers, and 64-bit IEEE floating-point numbers, respectively. (<b>NC_LONG</b> in netCDF version 2 is now obsolete and set to <b>NC_INT</b>). CDF-5 defines additional external types: <b>NC_UBYTE</b>, <b>NC_USHORT</b>, <b>NC_UINT</b>, <b>NC_INT64</b>, and <b>NC_UINT64</b>.</dd> 
<dt>int <i>dimids</i>[]</dt> 
<dd>is a vector of dimension ID's and defines the shape of a netCDF variable. The size of the vector shall be greater than or equal to the rank (i.e. the number of dimensions) of the variable (<i>ndims</i>). The vector shall be ordered by the speed with which a dimension varies: <i>dimids</i>[<i>ndims</i>-1] shall be the dimension ID of the most rapidly varying dimension and <i>dimids</i>[0] shall be the dimension ID of the most slowly varying dimension. The maximum possible number of dimensions for a variable is given by the symbolic constant <b>NC_MAX_VAR_DIMS</b>.</dd> 
<dt>int <i>dimid</i></dt> 
<dd>is the ID of a netCDF dimension. netCDF dimension ID's are allocated sequentially from the non-negative integers beginning with 0.</dd> 
<dt>int <i>ndims</i></dt> 
<dd>is either the total number of dimensions in a netCDF dataset or the rank (i.e. the number of dimensions) of a netCDF variable. The value shall not be negative or greater than the symbolic constant <b>NC_MAX_VAR_DIMS</b>.</dd> 
<dt>int <i>varid</i></dt> 
<dd>is the ID of a netCDF variable or (for the attribute-access functions) the symbolic constant <b>NC_GLOBAL</b>, which is used to reference global attributes. netCDF variable ID's are allocated sequentially from the non-negative integers beginning with 0.</dd> 
<dt>int* <i>natts</i></dt> 
<dd>is the number of global attributes in a netCDF dataset for the <b>ncmpi_inquire()</b> function or the number of attributes associated with a netCDF variable for the <b>ncmpi_varinq()</b> function.</dd> 
<dt>const MPI_Offset <i>index</i>[]</dt> 
<dd>specifies the coordinates of the netCDF data value to be accessed. The indices start at 0; thus, for example, the first data value of a two-dimensional variable is (0,0). The size of the vector shall be at least the rank of the associated netCDF variable and its elements shall correspond, in order, to the variable's dimensions.</dd> 
<dt>const MPI_Offset <i>start</i>[]</dt> 
<dd>specifies the starting point for accessing a netCDF variable's data values in terms of the indicial coordinates of the corner of the array section. The indices start at 0; thus, the first data value of a variable is (0, 0, ..., 0). The size of the vector shall be at least the rank of the associated netCDF variable and its elements shall correspond, in order, to the variable's dimensions.</dd> 
<dt>const MPI_Offset <i>count</i>[]</dt> 
<dd>specifies the number of indices selected along each dimension of the array section. Thus, to access a single value, for example, specify <i>count</i> as (1, 1, ..., 1). Note that, for strided I/O, this argument must be adjusted to be compatible with the <i>stride</i> and <i>start</i> arguments so that the interaction of the three does not attempt to access an invalid data co-ordinate. The elements of the <i>count</i> vector correspond, in order, to the variable's dimensions.</dd> 
<dt>const MPI_Offset <i>stride</i>[]</dt> 
<dd>specifies the sampling interval along each dimension of the netCDF variable. The elements of the stride vector correspond, in order, to the netCDF variable's dimensions (<i>stride</i>[0]) gives the sampling interval along the most slowly varying dimension of the netCDF variable). Sampling intervals are specified in type-independent units of elements (a value of 1 selects consecutive elements of the netCDF variable along the corresponding dimension, a value of 2 selects every other element, etc.). A <b>NULL</b> stride argument is treated as (1, 1, ... , 1).</dd> 
<dt>const MPI_Offset <i>imap</i>[]</dt> 
<dd>specifies the mapping between the dimensions of a netCDF variable and the in-memory structure of the internal data array. The elements of the index mapping vector correspond, in order, to the netCDF variable's dimensions (<i>imap</i>[0] gives the distance between elements of the internal array corresponding to the most slowly varying dimension of the netCDF variable). Distances between elements are specified in type-independent units of elements (the distance between internal elements that occupy adjacent memory locations is 1 and not the element's byte-length as in netCDF 2). A <b>NULL</b> pointer means the memory-resident values have the same structure as the associated netCDF variable.</dd>
</dl> <h2>VARIABLE PREFILLING</h2>
<p>Prior to version 1.6.1, PnetCDF does not support data filling. The default fill mode in PnetCDF is <b>NC_NOFILL</b> This contrary to netCDF library whose default is <b>NC_FILL</b> When fill mode is enabled, PnetCDF sets the values of all newly-defined variables of finite length (i.e. those that do not have an unlimited, dimension) to the type-dependent fill-value associated with each variable. This is done when <b>ncmpi_enddef()</b> is called. The fill-value for a variable may be changed from the default value by defining the attribute `<b>_FillValue</b>' for the variable. This attribute must have the same type as the variable and be of length one.</p>
<p>Variables with an unlimited dimension are not prefilled in PnetCDF. This is also contrary to netCDF, which does prefill record variables. In PnetCDF, filling a record variable must be done by calling <b>ncmpi_fill_var_rec()</b>. Note this fills only one record of a variable.</p>
<p>The fill mode for the entire file can be set by <b>ncmpi_set_fill()</b>. Per-variable fill mode setting is also available through <b>ncmpi_def_var_fill()</b>. In PnetCDF, changing fill mode must be done in define mode. In netCDF, it is true only for fixed-size variables. For record variables, changing fill mode can be made at any time in NetCDF.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>PNETCDF_SAFE_MODE</b></dt> 
<dd>Set to 1 to enable metadata consistency check. Warning messages will be printed to stdout if any inconsistency is detected.</dd>
</dl> <h2>MAILING-LISTS</h2>
<p>A mailing list is available for discussion of the PnetCDF interface and announcements about PnetCDF bugs, fixes, and enhancements. To subscribe or unsubscribe to the PnetCDF mailing list, visit https://lists.mcs.anl.gov/mailman/listinfo/parallel-netcdf</p> <h2>SEE ALSO</h2>
<p><b>ncmpidump</b>(1), <b>ncmpigen</b>(1), <b>ncmpidiff</b>(1), <b>ncvalidator</b>(1), <b>pnetcdf</b>(3).</p> <h2>DATE</h2>
<p>July 1, 2026</p>
<p><i>PnetCDF User's Guide</i>, published by Northwestern University and Argonne National Laboratory. This document is adopted from the <i>netCDF User's Guide</i>, developed at the Unidata Program Center, University Corporation for Atmospheric Research, located in Boulder, Colorado.</p>
<p>PnetCDF home page at https://parallel-netcdf.github.io</p>
