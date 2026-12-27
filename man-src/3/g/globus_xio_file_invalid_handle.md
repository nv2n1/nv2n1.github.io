---
title: "globus_xio_file_invalid_handle(3)"
name: "globus_xio_file_invalid_handle"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_file_invalid_handle/"
description: "globus_xio_file_driver_types – Types"
---

<p>globus_xio_file_driver_types – Types</p>
<p> <br/> - Types.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define GLOBUS_XIO_FILE_INVALID_HANDLE</code></pre><h3>Enumerations</h3><p>enum globus_xio_file_flag_t { GLOBUS_XIO_FILE_CREAT = O_CREAT, GLOBUS_XIO_FILE_EXCL = O_EXCL, GLOBUS_XIO_FILE_RDONLY = O_RDONLY, GLOBUS_XIO_FILE_WRONLY = O_WRONLY, GLOBUS_XIO_FILE_RDWR = O_RDWR, GLOBUS_XIO_FILE_TRUNC = O_TRUNC, GLOBUS_XIO_FILE_APPEND = O_APPEND, GLOBUS_XIO_FILE_BINARY = 0, GLOBUS_XIO_FILE_TEXT = 0 } enum globus_xio_file_mode_t { GLOBUS_XIO_FILE_IRWXU = S_IRWXU, GLOBUS_XIO_FILE_IRUSR = S_IRUSR, GLOBUS_XIO_FILE_IWUSR = S_IWUSR, GLOBUS_XIO_FILE_IXUSR = S_IXUSR, GLOBUS_XIO_FILE_IRWXO = S_IRWXO, GLOBUS_XIO_FILE_IROTH = S_IROTH, GLOBUS_XIO_FILE_IWOTH = S_IWOTH, GLOBUS_XIO_FILE_IXOTH = S_IXOTH, GLOBUS_XIO_FILE_IRWXG = S_IRWXG, GLOBUS_XIO_FILE_IRGRP = S_IRGRP, GLOBUS_XIO_FILE_IWGRP = S_IWGRP, GLOBUS_XIO_FILE_IXGRP = S_IXGRP } enum globus_xio_file_whence_t { GLOBUS_XIO_FILE_SEEK_SET = SEEK_SET, GLOBUS_XIO_FILE_SEEK_CUR = SEEK_CUR, GLOBUS_XIO_FILE_SEEK_END = SEEK_END }</p><h2>Detailed Description</h2>
<p>Types.</p>

 <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_XIO_FILE_INVALID_HANDLE</h3>
<p>Invalid handle type</p>

<p><b>See also</b></p>
<p><b>GLOBUS_XIO_FILE_SET_HANDLE</b></p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_xio_file_flag_t</b></h3>
<p>File driver open flags</p>

<p>OR together all the flags you want</p>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_FILE_SET_FLAGS</b></p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_FILE_CREAT </i></b></dt> 
<dd>Create a new file if it doesn't exist (default)</dd> 
<dt><b><i>GLOBUS_XIO_FILE_EXCL </i></b></dt> 
<dd>Fail if file already exists</dd> 
<dt><b><i>GLOBUS_XIO_FILE_RDONLY </i></b></dt> 
<dd>Open for read only</dd> 
<dt><b><i>GLOBUS_XIO_FILE_WRONLY </i></b></dt> 
<dd>Open for write only</dd> 
<dt><b><i>GLOBUS_XIO_FILE_RDWR </i></b></dt> 
<dd>Open for reading and writing (default)</dd> 
<dt><b><i>GLOBUS_XIO_FILE_TRUNC </i></b></dt> 
<dd>Truncate file</dd>
</dl>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_FILE_SET_TRUNC_OFFSET</b></p>
<dl> 
<dt><b><i>GLOBUS_XIO_FILE_APPEND </i></b></dt> 
<dd>Open file for appending</dd> 
<dt><b><i>GLOBUS_XIO_FILE_BINARY </i></b></dt> 
<dd>File is binary (default)</dd> 
<dt><b><i>GLOBUS_XIO_FILE_TEXT </i></b></dt> 
<dd>File is text</dd>
</dl> <h3>enum <b>globus_xio_file_mode_t</b></h3>
<p>File driver create mode</p>

<p>OR these modes together to get the mode you want.</p>
<p><b>See also</b></p>
<p><b>GLOBUS_XIO_FILE_SET_MODE</b></p>
<p>NOTE: for Win32, you only have a choice between read-only and read-write. If the chosen mode does not specify writing, the file will be read only</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_FILE_IRWXU </i></b></dt> 
<dd>User read, write, and execute</dd> 
<dt><b><i>GLOBUS_XIO_FILE_IRUSR </i></b></dt> 
<dd>User read</dd> 
<dt><b><i>GLOBUS_XIO_FILE_IWUSR </i></b></dt> 
<dd>User write</dd> 
<dt><b><i>GLOBUS_XIO_FILE_IXUSR </i></b></dt> 
<dd>User execute</dd> 
<dt><b><i>GLOBUS_XIO_FILE_IRWXO </i></b></dt> 
<dd>Others read, write, and execute</dd> 
<dt><b><i>GLOBUS_XIO_FILE_IROTH </i></b></dt> 
<dd>Others read</dd> 
<dt><b><i>GLOBUS_XIO_FILE_IWOTH </i></b></dt> 
<dd>Others write</dd> 
<dt><b><i>GLOBUS_XIO_FILE_IXOTH </i></b></dt> 
<dd>Others execute</dd> 
<dt><b><i>GLOBUS_XIO_FILE_IRWXG </i></b></dt> 
<dd>Group read, write, and execute</dd> 
<dt><b><i>GLOBUS_XIO_FILE_IRGRP </i></b></dt> 
<dd>Group read</dd> 
<dt><b><i>GLOBUS_XIO_FILE_IWGRP </i></b></dt> 
<dd>Group write</dd> 
<dt><b><i>GLOBUS_XIO_FILE_IXGRP </i></b></dt> 
<dd>Group execute</dd>
</dl> <h3>enum <b>globus_xio_file_whence_t</b></h3>
<p>File driver seek options</p>

<p><b>See also</b></p>
<p><b>GLOBUS_XIO_FILE_SEEK</b></p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_FILE_SEEK_SET </i></b></dt> 
<dd>set the file pointer at the specified offset</dd> 
<dt><b><i>GLOBUS_XIO_FILE_SEEK_CUR </i></b></dt> 
<dd>set the file pointer at current position + offset</dd> 
<dt><b><i>GLOBUS_XIO_FILE_SEEK_END </i></b></dt> 
<dd>set the file pointer at size of file + offset</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
