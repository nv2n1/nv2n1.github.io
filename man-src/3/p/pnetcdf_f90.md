---
title: "pnetcdf_f90(3)"
name: "pnetcdf_f90"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pnetcdf_f90/"
description: "PnetCDF – Parallel library for accessing files in Network Common Data Form (CDF, CDF-2 and CDF-5 formats)"
---

<p>PnetCDF – Parallel library for accessing files in Network Common Data Form (CDF, CDF-2 and CDF-5 formats)</p> <h2>SYNOPSIS</h2>
<p>use pnetcdf</p><h3>Most Systems:</h3><p>mpif90 ... -lpnetcdf</p><h3>CRAY PVP Systems:</h3><p>f90 -dp -i64 ... -lpnetcdf</p><h2>LIBRARY VERSION</h2>
<p>This document describes PnetCDF APIs for the Fortran-90 programming language.</p>
<p><b>character*80 nf90mpi_inq_libvers()</b></p>
<p>character(len=80) :: nf90mpi_inq_libvers</p>
<p>Returns a string identifying the version of the PnetCDF library, and when it was built, like: &quot;1.15.0 of 2026-07-01&quot;.</p>
<p>The RCS <b><a href="/docs/linux/man/1-ident/">ident</a>(1)</b> command will find a string like &quot;$Id: @(#) PnetCDF library version 1.15.0 of 2026-07-01 $&quot; in the library. The SCCS <b><a href="/docs/linux/man/1-what/">what</a>(1)</b> command will find a string like &quot;PnetCDF library version 1.15.0 of 2026-07-01&quot;.</p> <h2>ROUTINE DESCRIPTIONS</h2>
<p>All PnetCDF functions (except <b>nf90mpi_inq_libvers()</b> and <b>nf90mpi_strerror()</b>) return an integer status. This behavior replaces the <b>rcode</b> argument used in previous versions of the library. If this returned status value is not equal to <b>nf90_noerr</b> (zero), it indicates that an error occurred. The possible status values are defined in the module <b>pnetcdf</b>.</p>
<p><b>function nf90mpi_strerror(</b><i>ncerr</i><b>)</b></p> <pre>integer, intent(in) :: ncerr
character(len=80) :: nf90mpi_strerror</pre>
<p>Returns a string textual translation of the <i>ncerr</i> value, like &quot;Attribute or variable name contains illegal characters&quot; or &quot;No such file or directory&quot;.</p> <p><b>function nf90mpi_create(</b><i>comm</i><b>, </b><i>path</i><b>, </b><i>cmode</i><b>, </b><i>info</i><b>, </b><i>ncid</i><b>)</b></p> <pre>integer, intent(in) :: comm
character(len=*), intent(in) :: path
integer, intent(in) :: cmode
integer, intent(in) :: info
integer, intent(out) :: ncid
integer :: nf90mpi_create</pre>
<p>Creates a new netCDF dataset at <i>path</i> collectively by a group of MPI processes specified by <i>comm</i>, returning a netCDF ID in <i>ncid</i>. The argument <i>cmode</i> may include the bitwise-or of the following flags: <b>nf90_noclobber</b> to protect existing datasets (default is <b>nf90_clobber</b>, silently blows them away), <b>nf90_64bit_offset</b> to create a file in the 64-bit offset format (CDF-2), as opposed to classic format, the default, or <b>nf90_64bit_data</b> to create a file in the 64-bit data format (CDF-5). Use either <b>nf90_64bit_offset</b> or <b>nf90_64bit_data</b>. The 64-bit offset format allows the creation of very large files with far fewer restrictions than netCDF classic format, but can only be read by the netCDF library version 3.6 or greater. Users are cautioned that files that use the 64-bit offset format will not be recognized by netCDF applications linked to an earlier version of the netCDF library than 3.6. Applications linked to version 3.6 or later will be able to transparently access either the classic format or 64-bit offset format. The 64-bit data format allows the creation of very large array variables. CDF-5 files currently will not be recognized by netCDF 3 or 4 library.</p>
<p>The argument <i>cmode</i> must be consistent among all MPI processes that collectively create the file. The argument <i>info</i> is an MPI info object. Users can use it to supply the file access hints further performance improvement. The hints include existing MPI-IO hints as well as hints defined and used in PnetCDF.</p>
<p>When a netCDF dataset is created, it is opened in nf90_write mode. When this function returns, the new netCDF dataset is in define mode.</p> <p><b>function nf90mpi_open(</b><i>comm</i><b>, </b><i>path</i><b>, </b><i>mode</i><b>, </b><i>info</i><b>, </b><i>ncid</i><b>)</b></p> <pre>integer, intent(in) :: comm
character(len=*), intent(in) :: path
integer, intent(in) :: mode
integer, intent(in) :: info
integer, intent(out) :: ncid
integer :: nf90mpi_open</pre>
<p>Opens an existing netCDF dataset at <i>path</i> collectively by a group of MPI processes specified by <i>comm</i>, returning a netCDF ID in <i>ncid</i>. The type of access is described by the <i>mode</i> parameter, which may include the bitwise-or of the following flags: <b>nf90_write</b> for read-write access (default read-only).</p>

<p>The argument <i>mode</i> must be consistent among all MPI processes that collectively open the file. The argument <i>info</i> is an MPI info object. Users can use it to supply the file access hints further performance improvement. The hints include existing MPI-IO hints as well as hints defined and used in PnetCDF.</p> <p><b>function nf90mpi_redef(</b><i>ncid</i><b>)</b></p> <pre>integer, intent(in) :: ncid
integer :: nf90mpi_redef</pre>
<p>Puts an open netCDF dataset into define mode, so dimensions, variables, and attributes can be added or renamed and attributes can be deleted.</p> <p><b>function nf90mpi_enddef(</b><i>ncid</i><b>)</b></p> <pre>integer, intent(in) :: ncid
integer :: nf90mpi_enddef</pre>
<p>Takes an open netCDF dataset out of define mode. The changes made to the netCDF dataset while it was in define mode are checked and committed to disk if no problems occurred. After a successful call, variable data can be read or written to the dataset.</p> <p><b>function nf90mpi_sync(</b><i>ncid</i><b>)</b></p> <pre>integer, intent(in) :: ncid
integer :: nf90mpi_sync</pre>
<p>Data written by PnetCDF APIs may be cached by local file system on each compute node. This API flushes cached data by calling MPI_File_sync.</p> <p><b>function nf90mpi_flush(</b><i>ncid</i><b>)</b></p> <pre>integer, intent(in) :: ncid
integer :: nf90mpi_flush</pre>
<p>Flush the data in the buffer.</p> <p><b>function nf90mpi_abort(</b><i>ncid</i><b>)</b></p> <pre>integer, intent(in) :: ncid
integer :: nf90mpi_abort</pre>
<p>You don't need to call this function. This function is called automatically by <b>nf90mpi_close()</b> if the netCDF dataset was in define mode and something goes wrong with the commit. If the netCDF dataset isn't in define mode, then this function is equivalent to <b>nf90mpi_close()</b>. If it is called after <b>nf90mpi_redef()</b>, but before <b>nf90mpi_enddef()</b>, the new definitions are not committed and the dataset is closed. If it is called after <b>nf90mpi_create()</b> but before <b>nf90mpi_enddef()</b>, the dataset disappears.</p> <p><b>function nf90mpi_close(</b><i>ncid</i><b>)</b></p> <pre>integer, intent(in) :: ncid
integer :: nf90mpi_close</pre>

<p>Closes an open netCDF dataset. If the dataset is in define mode, <b>nf90mpi_enddef()</b> will be called before closing. After a dataset is closed, its ID may be reassigned to another dataset.</p> <p><b>function nf90mpi_inquire(</b><i>ncid</i><b>, </b><i>ndims</i><b>, </b><i>nvars</i><b>,</b> <b></b><i>natts</i><b>, </b><i>unlimdimid</i><b>, </b><i>nformat</i><b>)</b></p> <pre>integer, intent(in) :: ncid
integer, optional, intent(out) :: ndims, nvars
integer, optional, intent(out) :: natts, unlimdimid
integer, optional, intent(out) :: nformat
integer :: nf90mpi_inquire</pre>
<p>Inquire about an open netCDF dataset. <i>ncid</i> is the netCDF ID of the open dataset. Upon successful return, <i>ndims</i> will contain the number of dimensions defined for this netCDF dataset, <i>nvars</i> will contain the number of variables, <i>natts</i> will contain the number of attributes, and <i>unlimdimid</i> will contain the dimension ID of the unlimited dimension if one exists, or 0 otherwise. <i>nformat</i> will contain the format version number, rarely needed because the library detects the format version and behaves appropriately.</p> <p><b>function nf90mpi_def_dim(</b><i>ncid</i><b>, </b><i>name</i><b>, </b><i>len</i><b>, </b><i>dimid</i><b>)</b></p> <pre>integer, intent(in) :: ncid
character(len=*), intent(in) :: name
integer, intent(in) :: len
integer, intent(out) :: dimid
integer :: nf90mpi_def_dim</pre>
<p>Adds a new dimension to an open netCDF dataset, which must be in define mode. <i>name</i> is the dimension name. <i>len</i> is the size of the new dimension or <b>nf90mpi_unlimited</b> to define the unlimited dimension. On return, <i>dimid</i> will contain the dimension ID of the newly created dimension.</p> <p><b>function nf90mpi_inq_dimid(</b><i>ncid</i><b>, </b><i>name</i><b>, </b><i>dimid</i><b>)</b></p> <pre>integer, intent(in) :: ncid
character(len=*), intent(in) :: name
integer, intent(out) :: dimid
integer :: nf90mpi_inq_dimid</pre>
<p>Given an open netCDF dataset and dimension name, returns the dimension ID of the netCDF dimension in <i>dimid</i>.</p> <p><b>function nf90mpi_inquire_dimension(</b><i>ncid</i><b>, </b><i>dimid</i><b>, </b><i>name</i><b>, </b><i>len</i><b>)</b></p> <pre>integer, intent(in) :: ncid, dimid
character(len=*), optional, intent(out) :: name
integer, optional, intent(out) :: len
integer :: nf90mpi_inquire_dimension</pre>
<p>Inquire about a dimension. <i>name</i> should be big enough (<b>nf90_max_name</b>) to hold the dimension name as the name will be copied into your storage. The length return parameter, <i>len</i> will contain the size of the dimension. For the unlimited dimension, the returned length is the current maximum value used for writing into any of the variables which use the dimension.</p> <p><b>function nf90mpi_rename_dim(</b><i>ncid</i><b>, </b><i>dimid</i><b>, </b><i>name</i><b>)</b></p> <pre>integer, intent(in) :: ncid
character(len=*), intent(in) :: name
integer, intent(in) :: dimid
integer :: nf90mpi_rename_dim</pre>
<p>Renames an existing dimension in an open netCDF dataset. If the new name is longer than the old name, the netCDF dataset must be in define mode. You cannot rename a dimension to have the same name as another dimension.</p> <p><b>function nf90mpi_def_var(</b><i>ncid</i><b>, </b><i>name</i><b>, </b><i>xtype</i><b>, </b><i>dimids</i><b>, </b><i>varid</i><b>)</b></p> <pre>integer, intent(in) :: ncid
character(len=*), intent(in) :: name
integer, intent(in) :: xtype
integer, optional, dimension(:), intent(in) :: dimids
integer :: nf90mpi_def_var</pre>
<p>Adds a new variable to a netCDF dataset. The netCDF must be in define mode. <i>name</i> will be the name of the netCDF variable. <i>xtype</i> is the external, netCDF type of the variable and should be one of <b>nf90_byte</b>, <b>nf90_char</b>, <b>nf90_short</b>, <b>nf90_int</b>, <b>nf90_float</b>, or <b>nf90_double</b> for CDF-1 and CDF-2 file formats. CDF-5 defines additional external types: <b>nf90_ubyte</b>, <b>nf90_ushort</b>, <b>nf90_uint</b>, <b>nf90_int64</b>, and <b>nf90_uint64</b>. The optional <i>dimids</i> argument contains the dimension ID-s of the domain of the netCDF variable and, consequently, determines the rank of the created variable: if <i>dimids</i> is omitted, then the netCDF variable will be a scalar; if <i>dimids</i> is a scalar, then the netCDF variable will be 1 dimensional; and if <i>dimids</i> is a vector, then the netCDF variable will have rank equal to the number of elements in <i>dimids</i>. <i>varid</i> will be set to the netCDF variable ID.</p> <p><b>function nf90mpi_inq_varid(</b><i>ncid</i><b>, </b><i>name</i><b>, </b><i>varid</i><b>)</b></p> <pre>integer, intent(in) :: ncid
character(len=*), intent(in) :: name
integer, intent(out) :: varid
integer :: nf90mpi_inq_varid</pre>
<p>Returns the ID of a netCDF variable in <i>varid</i> given an open netCDF dataset and the name of the variable.</p> <p><b>function nf90mpi_inquire_variable(</b><i>ncid</i><b>, </b><i>varid</i><b>, </b><i>name</i><b>,</b> <b></b><i>xtype</i><b>, </b><i>ndims</i><b>, </b><i>dimids</i><b>, </b><i>natts</i><b>)</b></p> <pre>integer, intent(in) :: ncid, varid
character(len=*), optional, intent(out) :: name
integer, optional, intent(out) :: xtype, ndims
integer, dimension(*), optional, intent(out) :: dimids
integer, optional, intent(out) :: natts
integer :: nf90mpi_inquire_variable</pre>
<p>Inquire about a netCDF variable in an open netCDF dataset, given its variable ID. On return, <i>name</i> will contain the name of the variable and should be capacious enough (<b>nf90_max_name</b>). <i>xtype</i> will contain the external, netCDF type of the variable. <i>ndims</i> will contain the dimensionality of the netCDF variable: if the variable is a scalar, then size(<i>ndims</i>) will be zero; otherwise, size(<i>ndims</i>) will be the rank of the variable and <i>ndims</i> will contain the dimension ID-s of the netCDF dimensions that constitute the domain of the variable. <i>natts</i> will contain the number of attributes associated with the netCDF variable.</p> <p><b>function nf90mpi_rename_var(</b><i>ncid</i><b>, </b><i>varid</i><b>, </b><i>name</i><b>)</b></p> <pre>integer, intent9in) :: ncid, varid
character(len=*), intent(in) :: newname
integer :: nf90mpi_rename_var</pre>
<p>Changes the name of a netCDF variable. If the new name is longer than the old name, the netCDF must be in define mode. You cannot rename a variable to have the name of any existing variable.</p> <p><b>function nf90mpi_put_var(</b><i>ncid</i><b>, </b><i>varid</i><b>, </b><i>values</i><b>,</b> <b></b><i>start</i><b>, </b><i>stride</i><b>, </b><i>imap</i><b>)</b></p> <pre>integer, intent(in) :: ncid, varid
&lt;&lt;whatever&gt;&gt;, intent(in) :: values
integer, dimension(:), optional, intent(in) :: start
integer, dimension(:), optional, intent(in) ::  stride
integer, dimension(:), optional, intent(in) ::  imap
integer :: nf90mpi_put_var</pre>
<p>Writes a value or values to a netCDF variable. The netCDF dataset must be open and in data mode. <i>values</i> contains the value(s) what will be written to the netCDF variable identified by <i>ncid</i> and <i>varid</i>; it may be a scalar or an array and must be of type <b>character</b>, <b>integer(kind=OneByteInt)</b>, <b>integer(kind=TwoByteInt)</b>, <b>integer(kind=FourByteInt)</b>, <b>integer(kind=EightByteInt)</b>, <b>real(kind=FourByteReal)</b>, or <b>real(kind=EightByteReal)</b>. All values are converted to the external type of the netCDF variable, if possible; otherwise, an <b>nf90_erange</b> error is returned. The optional argument <i>start</i> specifies the starting index in the netCDF variable for writing for each dimension of the netCDF variable. The optional argument <i>stride</i> specifies the sampling stride (the interval between accessed values in the netCDF variable) for each dimension of the netCDF variable (see COMMON ARGUMENT DESCRIPTIONS below). The optional argument <i>imap</i> specifies the in-memory arrangement of the data values (see COMMON ARGUMENT DESCRIPTIONS below).</p> <p><b>function nf90mpi_get_var(</b><i>ncid</i><b>, </b><i>varid</i><b>, </b><i>values</i><b>,</b> <b></b><i>start</i><b>, </b><i>stride</i><b>, </b><i>imap</i><b>)</b></p> <pre>integer, intent(in) :: ncid, varid
&lt;&lt;whatever&gt;&gt;, intent(out) :: values
integer, dimension(:), optional, intent(in) :: start
integer, dimension(:), optional, intent(in) ::  stride
integer, dimension(:), optional, intent(in) ::  imap
integer :: nf90mpi_get_var</pre>
<p>Reads a value or values from a netCDF variable. The netCDF dataset must be open and in data mode. <i>values</i> will receive the value(s) what will be read from the netCDF <br/> variable identified by <i>ncid</i> and <i>varid</i>; it may be a scalar or an array and must be of type <b>character</b>, <b>integer(kind=OneByteInt)</b>, <b>integer(kind=TwoByteInt)</b>, <b>integer(kind=FourByteInt)</b>, <b>integer(kind=EightByteInt)</b>, <b>real(kind=FourByteReal)</b>, or <b>real(kind=EightByteReal)</b>. All values are converted from the external type of the netCDF variable, if possible; otherwise, an <b>nf90_erange</b> error is returned. The optional argument <i>start</i> specifies the starting index in the netCDF variable for reading for each dimension of the netCDF variable. The optional argument <i>stride</i> specifies the sampling stride (the interval between accessed values in the netCDF variable) for each dimension of the netCDF variable (see COMMON ARGUMENT DESCRIPTIONS below). The optional argument <i>imap</i> specifies the in-memory arrangement of the data values (see COMMON ARGUMENT DESCRIPTIONS below).</p> <p><b>function nf90mpi_inquire_attribute(</b><i>ncid</i><b>, </b><i>varid</i><b>, </b><i>name</i><b>,</b> <b></b><i>xtype</i><b>, </b><i>len</i><b>, </b><i>attnum</i><b>)</b></p> <pre>integer, intent(in) :: ncid, varid
character(len=*), intent(in) :: name
integer, optional, intent(out) :: xtype, len, attnum
integer :: nf90mpi_inquire_attribute</pre>
<p>Inquires about the netCDF attribute named <i>name</i>, of variable <i>varid</i>, in the open netCDF dataset <i>ncid</i>. <i>xtype</i> will contain the external, netCDF type of the variable. <i>len</i> will contain the number of elements in the attribute. <i>attnum</i> will contain the attribute number.</p> <p><b>function nf90mpi_inq_attname(</b><i>ncid</i><b>, </b><i>varid</i><b>, </b><i>attnum</i><b>,</b> <b></b><i>name</i><b>)</b></p> <pre>integer, intent(in) :: ncid, varid, attnum
character(len=*), intent(out) :: name
integer :: nf90mpi_inq_attname</pre>
<p>Gets the name of an attribute, given its variable ID and attribute number. This function is useful in generic applications that need to get the names of all the attributes associated with a variable because attributes are accessed by name rather than number in all other attribute functions (the number of an attribute is more volatile than the name because it can change when other attributes of the same variable are deleted). The attributes for each variable are numbered from 1 (the first attribute) to <i>natts</i>, where <i>natts</i> is the number of attributes for the variable, as returned from a call to <b>nf90mpi_inquire_variable()</b>.</p> <p><b>function nf90mpi_put_att(</b><i>ncid</i><b>, </b><i>varid</i><b>, </b><i>name</i><b>,</b> <b></b><i>values</i><b>)</b></p> <pre>integer, intent(in) :: ncid, varid
character(len=*), intent(in) :: name
&lt;&lt;whatever&gt;&gt;, intent(in) :: values
integer :: nf90mpi_put_att</pre>
<p>Unlike variables, attributes do not have separate functions for defining and writing values. This function defines a new attribute with a value or changes the value of an existing attribute. If the attribute is new, or if the space required to store the attribute value is greater than before, the netCDF dataset must be in define mode. <i>values</i> contains the attribute values to be written; it may be a scalar or a vector and must be of type <b>character</b>, <b>integer(kind=OneByteInt)</b>, <b>integer(kind=TwoByteInt)</b>, <b>integer(kind=FourByteInt)</b>, <b>integer(kind=EightByteInt)</b>, <b>real(kind=FourByteReal)</b>, or <b>real(kind=EightByteReal)</b>.</p> <p><b>function nf90mpi_get_att(</b><i>ncid</i><b>, </b><i>varid</i><b>, </b><i>name</i><b>, fIvalues</b><i>)</i></p> <pre>integer, intent(in) :: ncid, varid
character(len=*), intent(in) :: name
&lt;&lt;whatever&gt;&gt;, intent(out) :: values
integer :: nf90mpi_get_att</pre>
<p>Gets the value(s) of a netCDF attribute, given its variable ID and name. The values are returned in <i>values</i>, which must be of type <b>character</b>, <b>integer(kind=OneByteInt)</b>, <b>integer(kind=TwoByteInt)</b>, <b>integer(kind=FourByteInt)</b>, <b>integer(kind=EightByteInt)</b>, <b>real(kind=FourByteReal)</b>, or <b>real(kind=EightByteReal)</b>. Converts from the external type to the type of the receiving variable, if possible; otherwise returns an <b>nf90_erange</b> error. All values of the attribute are returned, so you must allocate enough space to hold them. If you don't know how much space to reserve, call <b>nf90mpi_inquire_attribute()</b> first to find out the length of the attribute.</p> <p><b>function nf90mpi_copy_att(</b><i>ncid_in</i><b>, </b><i>varid_in</i><b>, </b><i>name</i><b>,</b> <b></b><i>ncid_out</i><b>, </b><i>varid_out</i><b>)</b></p> <pre>integer, intent(in) :: ncid_in, varid_in
character(len=*), intent(in) :: name
integer, intent(in) :: ncid_out, varid_out
integer :: nf90mpi_copy_att</pre>
<p>Copies an attribute from one netCDF dataset to another. It can also be used to copy an attribute from one variable to another within the same netCDF dataset. <i>ncid_in</i> is the netCDF ID of an input netCDF dataset from which the attribute will be copied. <i>varid_in</i> is the ID of the variable in the input netCDF dataset from which the attribute will be copied, or <b>nf90_global</b> for a global attribute. <i>name</i> is the name of the attribute in the input netCDF dataset to be copied. <i>ncid_out</i> is the netCDF ID of the output netCDF dataset to which the attribute will be copied. It is permissible for the input and output netCDF ID's to be the same. The output netCDF dataset should be in define mode if the attribute to be copied does not already exist for the target variable, or if it would cause an existing target attribute to grow. <i>varid_out</i> is the ID of the variable in the output netCDF dataset to which the attribute will be copied, or <b>nf90_global</b> to copy to a global attribute.</p> <p><b>function nf90mpi_rename_att(</b><i>ncid</i><b>, </b><i>varid</i><b>, </b><i>name</i><b>,</b> <b></b><i>newname</i><b>)</b></p> <pre>integer, intent(in) :: ncid, varid
character(len=*), intent(in) :: name, newname
integer :: nf90mpi_rename_att</pre>
<p>Changes the name of an attribute. If the new name is longer than the original name, the netCDF must be in define mode. You cannot rename an attribute to have the same name as another attribute of the same variable. <i>name</i> is the original attribute name. <i>newname</i> is the new name to be assigned to the specified attribute. If the new name is longer than the old name, the netCDF dataset must be in define mode.</p> <p><b>function nf90mpi_del_att(</b><i>ncid</i><b>, </b><i>varid</i><b>, </b><i>name</i><b>)</b></p> <pre>integer, intent(in) :: ncid, varid
character(len=*), intent(in) :: name
integer :: nf90mpi_del_att</pre>
<p>Deletes an attribute from a netCDF dataset. The dataset must be in define mode.</p> <h2>COMMON ARGUMENT DESCRIPTIONS</h2>
<p>In this section we define some common arguments which are used in the &quot;FUNCTION DESCRIPTIONS&quot; section.</p>
<dl> 
<dt>integer <i>ncid</i></dt> 
<dd>is the netCDF ID returned from a previous, successful call to <b>nf90mpi_open()</b> or <b>nf90mpi_create()</b></dd> 
<dt>character(len=*) <i>name</i></dt> 
<dd>is the name of a dimension, variable, or attribute. It shall begin with an alphabetic character, followed by zero or more alphanumeric characters including the underscore (_) or hyphen (-). Case is significant. The maximum allowable number of characters is <b>nf90_max_name</b>. Names that begin with an underscore (_) are reserved for use by the netCDF and PnetCDF interfaces.</dd> 
<dt>integer <i>xtype</i></dt> 
<dd>specifies the external data type of a netCDF variable or attribute and is one of the following: <b>nf90_byte</b>, <b>nf90_char</b>, <b>nf90_short</b>, <b>nf90_int</b>, <b>nf90_float</b>, or <b>nf90_double</b>. These are used to specify 8-bit integers, characters, 16-bit integers, 32-bit integers, 32-bit IEEE floating point numbers, and 64-bit IEEE floating-point numbers, respectively.  </dd> 
<dt>integer <i>dimids</i></dt> 
<dd>is a vector of dimension ID's and defines the shape of a netCDF variable. The size of the vector shall be greater than or equal to the rank (i.e. the number of dimensions) of the variable (<i>ndims</i>). The vector shall be ordered by the speed with which a dimension varies: <i>dimids</i>(1) shall be the dimension ID of the most rapidly varying dimension and <i>dimids</i>(<i>ndims</i>) shall be the dimension ID of the most slowly varying dimension. The maximum possible number of dimensions for a variable is given by the symbolic constant <b>nf90_max_var_dims</b>.</dd> 
<dt>integer <i>dimid</i></dt> 
<dd>is the ID of a netCDF dimension. netCDF dimension ID's are allocated sequentially from the positive integers beginning with 1.</dd> 
<dt>integer <i>ndims</i></dt> 
<dd>is either the total number of dimensions in a netCDF dataset or the rank (i.e. the number of dimensions) of a netCDF variable. The value shall not be negative or greater than the symbolic constant <b>nf90_max_var_dims</b>.</dd> 
<dt>integer <i>varid</i></dt> 
<dd>is the ID of a netCDF variable or (for the attribute-access functions) the symbolic constant <b>nf90_global</b>, which is used to reference global attributes. netCDF variable ID's are allocated sequentially from the positive integers beginning with 1.</dd> 
<dt>integer <i>natts</i></dt> 
<dd>is the number of global attributes in a netCDF dataset for the <b>nf90mpi_inquire()</b> function or the number of attributes associated with a netCDF variable for the <b>nf90mpi_varinq()</b> function.</dd> 
<dt>integer(kind=MPI_OFFSET) <i>start</i></dt> 
<dd>specifies the starting point for accessing a netCDF variable's data values in terms of the indicial coordinates of the corner of the array section. The indices start at 1; thus, the first data value of a variable is (1, 1, ..., 1). The size of the vector shall be at least the rank of the associated netCDF variable and its elements shall correspond, in order, to the variable's dimensions.</dd> 
<dt>integer(kind=MPI_OFFSET) <i>stride</i></dt> 
<dd>specifies the sampling interval along each dimension of the netCDF variable. The elements of the stride vector correspond, in order, to the netCDF variable's dimensions (<i>stride</i>(1)) gives the sampling interval along the most rapidly varying dimension of the netCDF variable). Sampling intervals are specified in type-independent units of elements (a value of 1 selects consecutive elements of the netCDF variable along the corresponding dimension, a value of 2 selects every other element, etc.).  </dd> 
<dt>integer(kind=MPI_OFFSET) <i>imap</i></dt> 
<dd>specifies the mapping between the dimensions of a netCDF variable and the in-memory structure of the internal data array. The elements of the index mapping vector correspond, in order, to the netCDF variable's dimensions (<i>imap</i> gives the distance between elements of the internal array corresponding to the most rapidly varying dimension of the netCDF variable). Distances between elements are specified in type-independent units of elements (the distance between internal elements that occupy adjacent memory locations is 1 and not the element's byte-length as in netCDF 2).  </dd>
</dl> <h2>VARIABLE PREFILLING</h2>
<p>Prior to version 1.6.1, PnetCDF does not support data filling. The default fill mode in PnetCDF is <b>NF90_NOFILL</b>. This contrary to netCDF library whose default is <b>NF90_FILL</b>. When fill mode is enabled, PnetCDF sets the values of all newly-defined variables of finite length (i.e. those that do not have an unlimited, dimension) to the type-dependent fill-value associated with each variable. This is done when <b>nf90mpi_enddef()</b> is called. The fill-value for a variable may be changed from the default value by defining the attribute <b>_FillValue</b> for the variable. This attribute must have the same type as the variable and be of length one.</p>
<p>Variables with an unlimited dimension are not prefilled in PnetCDF. This is also contrary to netCDF, which does prefill record variables. In PnetCDF, filling a record variable must be done by calling <b>nf90mpi_fill_var_rec()</b>. Note this fills only one record of a variable.</p>
<p>The fill mode for the entire file can be set by <b>nf90mpi_set_fill()</b>. Per-variable fill mode setting is also available through <b>nf90mpi_def_var_fill()</b>. In PnetCDF, changing fill mode must be done in define mode. In netCDF, it is true only for fixed-size variables. For record variables, changing fill mode can be made at any time in netCDF.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>PNETCDF_SAFE_MODE</b></dt> 
<dd>Set to 1 to enable metadata consistency check. Warning messages will be printed to stdout if any inconsistency is detected.</dd>
</dl> <h2>MAILING-LISTS</h2>
<p>A mailing list is available for discussion of the PnetCDF interface and announcements about PnetCDF bugs, fixes, and enhancements. To subscribe or unsubscribe to the PnetCDF mailing list, visit https://lists.mcs.anl.gov/mailman/listinfo/parallel-netcdf</p> <h2>SEE ALSO</h2>
<p><b>ncmpidump</b>(1), <b>ncmpigen</b>(1), <b>ncmpidiff</b>(1), <b>ncvalidator</b>(1), <b>pnetcdf</b>(3).</p> <h2>DATE</h2>
<p>July 1, 2026</p>
<p><i>PnetCDF User's Guide</i>, published by Northwestern University and Argonne National Laboratory. This document is adopted from the <i>netCDF User's Guide</i>, developed at the Unidata Program Center, University Corporation for Atmospheric Research, located in Boulder, Colorado.</p>
<p>PnetCDF home page at https://parallel-netcdf.github.io</p>
