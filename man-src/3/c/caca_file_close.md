---
title: "caca_file_close(3)"
name: "caca_file_close"
section: "3"
letter: "c"
url: "/docs/linux/man/3-caca_file_close/"
description: "caca_file – libcaca file IO"
---

<p>caca_file – libcaca file IO</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>libcaca importers/exporters from/to various</p><h3>Functions</h3><pre><code>__extern caca_file_t * caca_file_open (char const *, const char *)
Open a file for reading or writing. __extern int caca_file_close (caca_file_t *)
Close a file handle. __extern uint64_t caca_file_tell (caca_file_t *)
Return the position in a file handle. __extern size_t caca_file_read (caca_file_t *, void *, size_t)
Read data from a file handle. __extern size_t caca_file_write (caca_file_t *, const void *, size_t)
Write data to a file handle. __extern char * caca_file_gets (caca_file_t *, char *, int)
Read a line from a file handle. __extern int caca_file_eof (caca_file_t *)
Tell whether a file handle reached end of file.</code></pre><h2>Detailed Description</h2>
<p>These functions allow to read and write files in a platform-independent way.</p> <h2>Function Documentation</h2> <h3>__extern <b>caca_file_t</b> * caca_file_open (char const * path, const char * mode)</h3>
<p>Create a caca file handle for a file. If the file is zipped, it is decompressed on the fly.</p>

<p>If an error occurs, NULL is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>ENOSTS Function not implemented.</li> <li>EINVAL File not found or permission denied.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>path</i> The file path
<br/>
<i>mode</i> The file open mode</p>
<p><b>Returns</b></p>
<p>A file handle to <i>path</i>.</p>
<p>Referenced by <b>caca_import_canvas_from_file()</b>.</p> <h3>__extern int caca_file_close (<b>caca_file_t</b> * fp)</h3>
<p>Close and destroy the resources associated with a caca file handle.</p>

<p>This function is a wrapper for fclose() or, if available, gzclose().</p>

<p><b>Parameters</b></p>
<p><i>fp</i> The file handle</p>
<p><b>Returns</b></p>
<p>The return value of fclose() or gzclose().</p>
<p>Referenced by <b>caca_import_canvas_from_file()</b>.</p> <h3>__extern uint64_t caca_file_tell (<b>caca_file_t</b> * fp)</h3>
<p>Return the file handle position, in bytes.</p>

<p><b>Parameters</b></p>
<p><i>fp</i> The file handle</p>
<p><b>Returns</b></p>
<p>The current offset in the file handle.</p> <h3>__extern size_t caca_file_read (<b>caca_file_t</b> * fp, void * ptr, size_t size)</h3>
<p>Read data from a file handle and copy them into the given buffer.</p>

<p><b>Parameters</b></p>
<p><i>fp</i> The file handle
<br/>
<i>ptr</i> The destination buffer
<br/>
<i>size</i> The number of bytes to read</p>
<p><b>Returns</b></p>
<p>The number of bytes read</p>
<p>Referenced by <b>caca_import_canvas_from_file()</b>.</p> <h3>__extern size_t caca_file_write (<b>caca_file_t</b> * fp, const void * ptr, size_t size)</h3>
<p>Write the contents of the given buffer to the file handle.</p>

<p><b>Parameters</b></p>
<p><i>fp</i> The file handle
<br/>
<i>ptr</i> The source buffer
<br/>
<i>size</i> The number of bytes to write</p>
<p><b>Returns</b></p>
<p>The number of bytes written</p> <h3>__extern char * caca_file_gets (<b>caca_file_t</b> * fp, char * s, int size)</h3>
<p>Read one line of data from a file handle, up to one less than the given number of bytes. A trailing zero is appended to the data.</p>

<p><b>Parameters</b></p>
<p><i>fp</i> The file handle
<br/>
<i>s</i> The destination buffer
<br/>
<i>size</i> The maximum number of bytes to read</p>
<p><b>Returns</b></p>
<p>The number of bytes read, including the trailing zero</p> <h3>__extern int caca_file_eof (<b>caca_file_t</b> * fp)</h3>
<p>Return the end-of-file status of the file handle.</p>

<p>This function is a wrapper for feof() or, if available, gzeof().</p>

<p><b>Parameters</b></p>
<p><i>fp</i> The file handle</p>
<p><b>Returns</b></p>
<p>1 if EOF was reached, 0 otherwise</p>
<p>Referenced by <b>caca_import_canvas_from_file()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
