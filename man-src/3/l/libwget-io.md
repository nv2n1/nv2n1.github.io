---
title: "libwget-io(3)"
name: "libwget-io"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-io/"
description: "libwget-io – I/O helper routines"
---

<p>libwget-io – I/O helper routines</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>ssize_t wget_fdgetline (char **buf, size_t *bufsize, int fd)
ssize_t wget_getline (char **buf, size_t *bufsize, FILE *fp)
int wget_ready_2_transfer (int fd, int timeout, int mode)
int wget_ready_2_read (int fd, int timeout)
int wget_ready_2_write (int fd, int timeout)
char * wget_read_file (const char *fname, size_t *size)
int wget_update_file (const char *fname, wget_update_load_fn *load_func, wget_update_save_fn *save_func, void *context)
int wget_truncate (const char *path, off_t length)</code></pre><h2>Detailed Description</h2>
<p>Some general I/O helper functions that could be handy for developers.</p> <h2>Function Documentation</h2> <h3>ssize_t wget_fdgetline (char ** buf, size_t * bufsize, int fd)</h3>
<p><b>Parameters</b></p>
<p><i>buf</i> Pointer to a pointer that will be set up by the function to point to the read line
<br/>
<i>bufsize</i> Pointer to a variable where the length of the read line will be put
<br/>
<i>fd</i> File descriptor for an open file</p>
<p><b>Returns</b></p>
<p>The length of the last line read or a WGET_E_* error code (&lt; 0)</p>
<p>Behaves identically as <b>wget_getline()</b>, but uses a file descriptor instead of a stream.</p> <h3>ssize_t wget_getline (char ** buf, size_t * bufsize, FILE * fp)</h3>
<p><b>Parameters</b></p>
<p><i>buf</i> Pointer to a pointer that will be set up by the function to point to the read line
<br/>
<i>bufsize</i> Pointer to a variable where the length of the read line will be put
<br/>
<i>fp</i> Pointer to an open file's stream handle (FILE *)</p>
<p><b>Returns</b></p>
<p>The length of the last line read or a WGET_E_* error code (&lt; 0)</p>
<p>This function will read a line from the open file handle fp. This function reads input characters until either a newline character (\\n) is found or EOF is reached. A block of memory large enough to hold the read line will be implicitly allocated by the function, and its address placed at the pointer pointed to by buf. The length of the aforementioned memory block will be stored in the variable pointed at by bufsize.</p>

<p>The caller is not expected to allocate memory as that will be automatically done by <b>wget_getline()</b>, but it is responsibility of the caller free the memory allocated by a previous invocation of this function. The caller is also responsible for opening and closing the file to read from.</p>

<p>Subsequent calls to <b>wget_getline()</b> that use the same block of memory allocated by previous calls (that is, the caller did not free the buffer returned by a previous call to <b>wget_getline()</b>) will try to reuse as much as possible from the available memory. The block of memory allocated by <b>wget_getline()</b> may be larger than the length of the line read, and might even contain additional lines in it. When <b>wget_getline()</b> returns, the contents of the buffer (pointed at by buf) are guaranteed to start with the first character of the last line read, and such line is also guaranteed to end with a NULL termination character (\0). The length of the last read line will be returned by <b>wget_getline()</b>, whereas the actual length of the buffer will be placed in the variable pointed at by bufsize. The newline character (\\n) will not be included in the last read line.</p> <h3>int wget_ready_2_transfer (int fd, int timeout, int mode)</h3>
<p><b>Parameters</b></p>
<p><i>fd</i> File descriptor to wait for
<br/>
<i>timeout</i> Max. duration in milliseconds to wait
<br/>
<i>mode</i> Either WGET_IO_WRITABLE or WGET_IO_READABLE</p>
<p><b>Returns</b></p>
<p>-1 on error
<br/> 0 on timeout - the file descriptor is not ready for reading or writing
<br/> &gt;0 The file descriptor is ready for reading or writing. Check for the bitwise or of WGET_IO_WRITABLE and WGET_IO_READABLE.</p>
<p>Wait for a file descriptor to become ready to read or write.</p>

<p>A timeout value of 0 means the function returns immediately. <br/> A timeout value of -1 means infinite timeout.</p> <h3>int wget_ready_2_read (int fd, int timeout)</h3>
<p><b>Parameters</b></p>
<p><i>fd</i> File descriptor to wait for
<br/>
<i>timeout</i> Max. duration in milliseconds to wait</p>
<p><b>Returns</b></p>
<p>-1 on error
<br/> 0 on timeout - the file descriptor is not ready for reading
<br/> 1 on success - the file descriptor is ready for reading
</p>
<p>Wait for a file descriptor to become ready to read.</p>

<p>A timeout value of 0 means the function returns immediately. <br/> A timeout value of -1 means infinite timeout.</p> <h3>int wget_ready_2_write (int fd, int timeout)</h3>
<p><b>Parameters</b></p>
<p><i>fd</i> File descriptor to wait for
<br/>
<i>timeout</i> Max. duration in milliseconds to wait</p>
<p><b>Returns</b></p>
<p>-1 on error
<br/> 0 on timeout - the file descriptor is not ready for writing
<br/> 1 on success - the file descriptor is ready for writing</p>
<p>Wait for a file descriptor to become ready to write.</p>

<p>A timeout value of 0 means the function returns immediately. <br/> A timeout value of -1 means infinite timeout.</p> <h3>char * wget_read_file (const char * fname, size_t * size)</h3>
<p><b>Parameters</b></p>
<p><i>fname</i> The name of the file to read from, or a dash (-) to read from STDIN
<br/>
<i>size</i> Pointer to a variable where the length of the contents read will be stored</p>
<p><b>Returns</b></p>
<p>Pointer to the read data, as a NULL-terminated C string</p>
<p>Reads the content of a file, or from STDIN. When reading from STDIN, the behavior is the same as for regular files: input is read until an EOF character is found.</p>

<p>Memory will be accordingly allocated by <b>wget_read_file()</b> and a pointer to it returned when the read finishes, but the caller is responsible for freeing that memory. The length of the allocated block of memory, which is guaranteed to be the same as the length of the data read, will be placed in the variable pointed at by size.</p>

<p>The read data is guaranteed to be appended a NUL termination character (\0).</p> <h3>int wget_update_file (const char * fname, wget_update_load_fn * load_func, wget_update_save_fn * save_func, void * context)</h3>
<p><b>Parameters</b></p>
<p><i>fname</i> File name to update
<br/>
<i>load_func</i> Pointer to the loader function
<br/>
<i>save_func</i> Pointer to the saver function
<br/>
<i>context</i> Context data</p>
<p><b>Returns</b></p>
<p>0 on success, or WGET_E_* on error</p>
<p>This function updates the file named fname atomically. It lets two caller-provided functions do the actual updating. A lock file is created first under /tmp to ensure exclusive access to the file. Other processes attempting to call <b>wget_update_file()</b> with the same fname parameter will block until the current calling process has finished (that is, until <b>wget_update_file()</b> has returned). <br/> Then, the file is opened with read access first, and the load_func function is called. When it returns, the file is closed and opened again with write access, and the save_func function is called. Both callback functions are passed the context data context, and a stream descriptor for the file. If either function load_func or save_func returns a non-zero value, <b>wget_update_file()</b> closes the file and returns -1, performing no further actions.</p> <h3>int wget_truncate (const char * path, off_t length)</h3>
<p><b>Parameters</b></p>
<p><i>path</i> File path
<br/>
<i>length</i> New file size</p>
<p><b>Returns</b></p>
<p>0 on success, or -1 on error</p>
<p>Set path to a size of exactly length bytes.</p>

<p>If the file was previously larger, the extra data is lost. If the file was previously shorter, extra zero bytes are added.</p>

<p>On POSIX, this is a wrapper around ftruncate() (see 'man ftruncate' for details).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
