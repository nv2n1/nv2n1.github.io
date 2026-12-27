---
title: "globus_xio_file_set_trunc_offset(3)"
name: "globus_xio_file_set_trunc_offset"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_file_set_trunc_offset/"
description: "globus_xio_file_driver_cntls – Attributes and Cntls"
---

<p>globus_xio_file_driver_cntls – Attributes and Cntls</p>
<p> <br/> - Attributes and Cntls.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_xio_file_attr_cmd_t { GLOBUS_XIO_FILE_SET_MODE, GLOBUS_XIO_FILE_GET_MODE, GLOBUS_XIO_FILE_SET_FLAGS, GLOBUS_XIO_FILE_GET_FLAGS, GLOBUS_XIO_FILE_SET_TRUNC_OFFSET, GLOBUS_XIO_FILE_GET_TRUNC_OFFSET, GLOBUS_XIO_FILE_SET_HANDLE, GLOBUS_XIO_FILE_GET_HANDLE, GLOBUS_XIO_FILE_SET_BLOCKING_IO, GLOBUS_XIO_FILE_GET_BLOCKING_IO, GLOBUS_XIO_FILE_SEEK }</p><h3>Functions</h3><pre><code>globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_FILE_SET_MODE, int mode)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_FILE_GET_MODE, int *mode_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_FILE_SET_FLAGS, int flags)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_FILE_GET_FLAGS, int *flags_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_FILE_SET_TRUNC_OFFSET, globus_off_t offset)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_FILE_GET_TRUNC_OFFSET, globus_off_t *offset_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_FILE_SET_HANDLE, globus_xio_system_file_t handle)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_FILE_GET_HANDLE, globus_xio_system_file_t *handle_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_FILE_GET_HANDLE, globus_xio_system_file_t *handle_out)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_FILE_SET_BLOCKING_IO, globus_bool_t use_blocking_io)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_FILE_SET_BLOCKING_IO, globus_bool_t use_blocking_io)
globus_result_t globus_xio_attr_cntl (attr, driver, GLOBUS_XIO_FILE_GET_BLOCKING_IO, globus_bool_t *use_blocking_io_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_FILE_GET_BLOCKING_IO, globus_bool_t *use_blocking_io_out)
globus_result_t globus_xio_handle_cntl (handle, driver, GLOBUS_XIO_FILE_SEEK, globus_off_t *in_out_offset, globus_xio_file_whence_t whence)</code></pre><h2>Detailed Description</h2>
<p>Attributes and Cntls.</p>
<p>File driver specific attrs and cntls.</p>

<p><b>See also</b></p>
<p><b>globus_xio_attr_cntl()</b></p>
<p><b>globus_xio_handle_cntl()</b></p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_xio_file_attr_cmd_t</b></h3>
<p>doxygen varargs filter stuff File driver specific cntls</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_FILE_SET_MODE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_FILE_GET_MODE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_FILE_SET_FLAGS </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_FILE_GET_FLAGS </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_FILE_SET_TRUNC_OFFSET </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_FILE_GET_TRUNC_OFFSET </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_FILE_SET_HANDLE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_FILE_GET_HANDLE </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_FILE_SET_BLOCKING_IO </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_FILE_GET_BLOCKING_IO </i></b></dt> 
<dd>See usage for: <b>globus_xio_attr_cntl </b>, <b>globus_xio_handle_cntl </b></dd> 
<dt><b><i>GLOBUS_XIO_FILE_SEEK </i></b></dt> 
<dd>See usage for: <b>globus_xio_handle_cntl </b></dd>
</dl> <h2>Function Documentation</h2> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_FILE_GET_BLOCKING_IO</b> , globus_bool_t * use_blocking_io_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the blocking io status in use or in attr.</p>

<p><b>Parameters</b></p>
<p><i>use_blocking_io_out</i> The flag will be set here. GLOBUS_TRUE for enabled.</p>
<p>string opt: blocking=<i>bool</i></p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_FILE_GET_FLAGS</b> , int * flags_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the file open flags.</p>

<p><b>Parameters</b></p>
<p><i>flags_out</i> The current flags will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_FILE_GET_HANDLE</b> , globus_xio_system_file_t * handle_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the file handle in use or in attr.</p>

<p><b>Parameters</b></p>
<p><i>handle_out</i> The file handle (fd or HANDLE) will be stored here. If none is set, GLOBUS_XIO_TCP_INVALID_HANDLE will be set.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_FILE_GET_MODE</b> , int * mode_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the file create mode.</p>

<p><b>Parameters</b></p>
<p><i>mode_out</i> The current mode will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_FILE_GET_TRUNC_OFFSET</b> , globus_off_t * offset_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the file truncate offset.</p>

<p><b>Parameters</b></p>
<p><i>offset_out</i> The offset will be stored here.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_FILE_SET_BLOCKING_IO</b> , globus_bool_t use_blocking_io)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Enable true blocking io when making globus_xio_read/write() calls. Note: use with caution. You can deadlock an entire app with this.</p>

<p><b>Parameters</b></p>
<p><i>use_blocking_io</i> If GLOBUS_TRUE, true blocking io will be enabled. GLOBUS_FALSE will disable it (default);</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_FILE_SET_FLAGS</b> , int flags)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the file open flags.</p>

<p>The default flags specify to create the file if it doesn't exist, open it for reading and writing, and interpret it as a binary file.</p>

<p><b>Parameters</b></p>
<p><i>flags</i> A bitwise OR of all the flags desired</p>
<p><b>See also</b></p>
<p><b>globus_xio_file_flag_t</b></p>
<p>string opt: flags=<i>int</i></p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_FILE_SET_HANDLE</b> , globus_xio_system_file_t handle)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the file handle to use.</p>

<p>Do not open a new file, use this pre-opened handle instead.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> Use this handle (fd or HANDLE) for the file. Note: close() will not be called on this handle.</p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_FILE_SET_MODE</b> , int mode)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the file create mode.</p>

<p>Use this to set the permissions a non-existent file is created with, The default mode is 0644.</p>

<p><b>Parameters</b></p>
<p><i>mode</i> A bitwise OR of all the modes desired</p>
<p><b>See also</b></p>
<p><b>globus_xio_file_mode_t</b></p>
<p>string opt: mode=<i>int</i></p> <h3>globus_result_t globus_xio_attr_cntl (attr , driver , <b>GLOBUS_XIO_FILE_SET_TRUNC_OFFSET</b> , globus_off_t offset)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Set the file truncate offset.</p>

<p>Use this in conjunction with the <b>GLOBUS_XIO_FILE_TRUNC</b> flag to truncate a file to a non-zero offset. If the file was larger than offset bytes, the extra data is lost. If the file was shorter or non-existent, it is extended and the extended part reads as zeros. (default is 0)</p>

<p><b>Parameters</b></p>
<p><i>offset</i> The desired size of the file.</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_FILE_GET_BLOCKING_IO</b> , globus_bool_t * use_blocking_io_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the blocking io status in use or in attr.</p>

<p><b>Parameters</b></p>
<p><i>use_blocking_io_out</i> The flag will be set here. GLOBUS_TRUE for enabled.</p>
<p>string opt: blocking=<i>bool</i></p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_FILE_GET_HANDLE</b> , globus_xio_system_file_t * handle_out)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Get the file handle in use or in attr.</p>

<p><b>Parameters</b></p>
<p><i>handle_out</i> The file handle (fd or HANDLE) will be stored here. If none is set, GLOBUS_XIO_TCP_INVALID_HANDLE will be set.</p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_FILE_SEEK</b> , globus_off_t * in_out_offset, <b>globus_xio_file_whence_t</b> whence)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Reposition read/write file offset.</p>

<p><b>Parameters</b></p>
<p><i>in_out_offset</i> Specify the desired offset (according to whence). On success, the actual file offset will be stored here.
<br/>
<i>whence</i> Specify how offset should be interpreted.</p>
<p><b>See also</b></p>
<p><b>globus_xio_file_whence_t</b></p>
<p><b>GLOBUS_XIO_SEEK</b></p> <h3>globus_result_t globus_xio_handle_cntl (handle , driver , <b>GLOBUS_XIO_FILE_SET_BLOCKING_IO</b> , globus_bool_t use_blocking_io)</h3>
<p>This is an overloaded member function, provided for convenience. It differs from the above function only in what argument(s) it accepts. Enable true blocking io when making globus_xio_read/write() calls. Note: use with caution. You can deadlock an entire app with this.</p>

<p><b>Parameters</b></p>
<p><i>use_blocking_io</i> If GLOBUS_TRUE, true blocking io will be enabled. GLOBUS_FALSE will disable it (default);</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
