---

title: "libmagic(3)"
name: "libmagic"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libmagic/"
description: "libmagic – Magic number recognition library"
---

<p><code>magic_open</code>, <code>magic_close</code>, <code>magic_error</code>, <code>magic_errno</code>, <code>magic_descriptor</code>, <code>magic_buffer</code>, <code>magic_getflags</code>, <code>magic_setflags</code>, <code>magic_check</code>, <code>magic_compile</code>, <code>magic_list</code>, <code>magic_load</code>, <code>magic_load_buffers</code>, <code>magic_setparam</code>, <code>magic_getparam</code>, <code>magic_version</code> – Magic number recognition library</p> <h2>LIBRARY</h2>
<p>Magic Number Recognition Library (libmagic, -lmagic)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;magic.h&gt;
magic_t
magic_open(int flags);
void
magic_close(magic_t cookie);
const char *
magic_error(magic_t cookie);
int
magic_errno(magic_t cookie);
const char *
magic_descriptor(magic_t cookie, int fd);
const char *
magic_file(magic_t cookie, const char *filename);
const char *
magic_buffer(magic_t cookie, const void *buffer, size_t length);
int
magic_getflags(magic_t cookie);
int
magic_setflags(magic_t cookie, int flags);
int
magic_check(magic_t cookie, const char *filename);
int
magic_compile(magic_t cookie, const char *filename);
int
magic_list(magic_t cookie, const char *filename);
int
magic_load(magic_t cookie, const char *filename);
int
magic_load_buffers(magic_t cookie, void **buffers, size_t *sizes, size_t nbuffers);
int
magic_getparam(magic_t cookie, int param, void *value);
int
magic_setparam(magic_t cookie, int param, const void *value);
int
magic_version(void);
const char *
magic_getpath(const char *magicfile, int action);</code></pre><h2>DESCRIPTION</h2>
<p>These functions operate on the magic database file which is described in <a href="/docs/linux/man/5-magic/">magic</a>(5).</p>
<p>The function <code>magic_open</code>() creates a magic cookie pointer and returns it. It returns <code>NULL</code> if there was an error allocating the magic cookie. The <var>flags</var> argument specifies how the other magic functions should behave:</p>
<dl> 
<dt><code>MAGIC_NONE</code></dt> 
<dd>No special handling.</dd> 
<dt><code>MAGIC_DEBUG</code></dt> 
<dd>Print debugging messages to stderr.</dd> 
<dt><code>MAGIC_SYMLINK</code></dt> 
<dd>If the file queried is a symlink, follow it.</dd> 
<dt><code>MAGIC_COMPRESS</code></dt> 
<dd>If the file is compressed, unpack it and look at the contents.</dd> 
<dt><code>MAGIC_DEVICES</code></dt> 
<dd>If the file is a block or character special device, then open the device and try to look in its contents.</dd> 
<dt><code>MAGIC_MIME_TYPE</code></dt> 
<dd>Return a MIME type string, instead of a textual description.</dd> 
<dt><code>MAGIC_MIME_ENCODING</code></dt> 
<dd>Return a MIME encoding, instead of a textual description.</dd> 
<dt><code>MAGIC_MIME</code></dt> 
<dd>A shorthand for MAGIC_MIME_TYPE | MAGIC_MIME_ENCODING.</dd> 
<dt><code>MAGIC_CONTINUE</code></dt> 
<dd>Return all matches, not just the first.</dd> 
<dt><code>MAGIC_CHECK</code></dt> 
<dd>Check the magic database for consistency and print warnings to stderr.</dd> 
<dt><code>MAGIC_PRESERVE_ATIME</code></dt> 
<dd>On systems that support <a href="/docs/linux/man/3-utime/">utime</a>(3) or <a href="/docs/linux/man/2-utimes/">utimes</a>(2), attempt to preserve the access time of files analysed.</dd> 
<dt><code>MAGIC_RAW</code></dt> 
<dd>Don't translate unprintable characters to a \ooo octal representation.</dd> 
<dt><code>MAGIC_ERROR</code></dt> 
<dd>Treat operating system errors while trying to open files and follow symlinks as real errors, instead of printing them in the magic buffer.</dd> 
<dt><code>MAGIC_APPLE</code></dt> 
<dd>Return the Apple creator and type.</dd> 
<dt><code>MAGIC_EXTENSION</code></dt> 
<dd>Return a slash-separated list of extensions for this file type.</dd> 
<dt><code>MAGIC_COMPRESS_TRANSP</code></dt> 
<dd>Don't report on compression, only report about the uncompressed data.</dd> 
<dt><code>MAGIC_NO_CHECK_APPTYPE</code></dt> 
<dd>Don't check for <code>EMX</code> application type (only on EMX).</dd> 
<dt><code>MAGIC_NO_COMPRESS_FORK</code></dt> 
<dd>Don't allow decompressors that use fork.</dd> 
<dt><code>MAGIC_NO_CHECK_CDF</code></dt> 
<dd>Don't get extra information on MS Composite Document Files.</dd> 
<dt><code>MAGIC_NO_CHECK_COMPRESS</code></dt> 
<dd>Don't look inside compressed files.</dd> 
<dt><code>MAGIC_NO_CHECK_ELF</code></dt> 
<dd>Don't print ELF details.</dd> 
<dt><code>MAGIC_NO_CHECK_ENCODING</code></dt> 
<dd>Don't check text encodings.</dd> 
<dt><code>MAGIC_NO_CHECK_SOFT</code></dt> 
<dd>Don't consult magic files.</dd> 
<dt><code>MAGIC_NO_CHECK_TAR</code></dt> 
<dd>Don't examine tar files.</dd> 
<dt><code>MAGIC_NO_CHECK_TEXT</code></dt> 
<dd>Don't check for various types of text files.</dd> 
<dt><code>MAGIC_NO_CHECK_TOKENS</code></dt> 
<dd>Don't look for known tokens inside ascii files.</dd> 
<dt><code>MAGIC_NO_CHECK_JSON</code></dt> 
<dd>Don't examine JSON files.</dd> 
<dt><code>MAGIC_NO_CHECK_CSV</code></dt> 
<dd>Don't examine CSV files.</dd> 
<dt><code>MAGIC_NO_CHECK_SIMH</code></dt> 
<dd>Don't examine SIMH tape files.</dd>
</dl>
<p>The <code>magic_close</code>() function closes the <a href="/docs/linux/man/5-magic/">magic</a>(5) database and deallocates any resources used.</p>
<p>The <code>magic_error</code>() function returns a textual explanation of the last error, or <code>NULL</code> if there was no error.</p>
<p>The <code>magic_errno</code>() function returns the last operating system error number (errno(2)) that was encountered by a system call.</p>
<p>The <code>magic_file</code>() function returns a textual description of the contents of the <var>filename</var> argument, or <code>NULL</code> if an error occurred. If the <var>filename</var> is <code>NULL</code>, then stdin is used.</p>
<p>The <code>magic_descriptor</code>() function returns a textual description of the contents of the <var>fd</var> argument, or <code>NULL</code> if an error occurred.</p>
<p>The <code>magic_buffer</code>() function returns a textual description of the contents of the <var>buffer</var> argument with <var>length</var> bytes size.</p>
<p>The <code>magic_getflags</code>() functions returns a value representing current <var>flags</var> set.</p>
<p>The <code>magic_setflags</code>() function sets the <var>flags</var> described above. Note that using both MIME flags together can also return extra information on the charset.</p>
<p>The <code>magic_check</code>() function can be used to check the validity of entries in the colon separated database files passed in as <var>filename</var>, or <code>NULL</code> for the default database. It returns 0 on success and -1 on failure.</p>
<p>The <code>magic_compile</code>() function can be used to compile the colon separated list of database files passed in as <var>filename</var>, or <code>NULL</code> for the default database. It returns 0 on success and -1 on failure. The compiled files created are named from the <a href="/docs/linux/man/1-basename/">basename</a>(1) of each file argument with “.mgc” appended to it.</p>
<p>The <code>magic_list</code>() function dumps all magic entries in a human readable format, dumping first the entries that are matched against binary files and then the ones that match text files. It takes and optional <var>filename</var> argument which is a colon separated list of database files, or <code>NULL</code> for the default database.</p>
<p>The <code>magic_load</code>() function must be used to load the colon separated list of database files passed in as <var>filename</var>, or <code>NULL</code> for the default database file before any magic queries can performed.</p>
<p>The default database file is named by the MAGIC environment variable. If that variable is not set, the default database file name is /usr/share/misc/magic. <code>magic_load</code>() adds “.mgc” to the database filename as appropriate.</p>
<p>The <code>magic_load_buffers</code>() function takes an array of size <var>nbuffers</var> of <var>buffers</var> with a respective size for each in the array of <var>sizes</var> loaded with the contents of the magic databases from the filesystem. This function can be used in environment where the magic library does not have direct access to the filesystem, but can access the magic database via shared memory or other IPC means.</p>
<p>The <code>magic_getparam</code>() and <code>magic_setparam</code>() allow getting and setting various limits related to the magic library.</p>
<table> <tr> <td><b>Parameter</b></td> <td><b>Type</b></td> <td><b>Default</b></td> </tr> <tr> <td><code>MAGIC_PARAM_INDIR_MAX</code></td> <td>size_t</td> <td>15</td> </tr> <tr> <td><code>MAGIC_PARAM_NAME_MAX</code></td> <td>size_t</td> <td>30</td> </tr> <tr> <td><code>MAGIC_PARAM_ELF_NOTES_MAX</code></td> <td>size_t</td> <td>256</td> </tr> <tr> <td><code>MAGIC_PARAM_ELF_PHNUM_MAX</code></td> <td>size_t</td> <td>128</td> </tr> <tr> <td><code>MAGIC_PARAM_ELF_SHNUM_MAX</code></td> <td>size_t</td> <td>32768</td> </tr> <tr> <td><code>MAGIC_PARAM_REGEX_MAX</code></td> <td>size_t</td> <td>8192</td> </tr> <tr> <td><code>MAGIC_PARAM_BYTES_MAX</code></td> <td>size_t</td> <td>7340032</td> </tr> <tr> <td><code>MAGIC_PARAM_ENCODING_MAX</code></td> <td>size_t</td> <td>1048576</td> </tr> <tr> <td><code>MAGIC_PARAM_ELF_SHSIZE_MAX</code></td> <td>size_t</td> <td>134217728</td> </tr> <tr> <td><code>MAGIC_PARAM_MAGWARN_MAX</code></td> <td>size_t</td> <td>64</td> </tr>
</table>
<p>The <code>MAGIC_PARAM_INDIR_RECURSION</code> parameter controls how many levels of recursion will be followed for indirect magic entries.</p>
<p>The <code>MAGIC_PARAM_NAME_RECURSION</code> parameter controls how many levels of recursion will be followed for for name/use calls.</p>
<p>The <code>MAGIC_PARAM_NAME_MAX</code> parameter controls the maximum number of calls for name/use.</p>
<p>The <code>MAGIC_PARAM_NOTES_MAX</code> parameter controls how many ELF notes will be processed.</p>
<p>The <code>MAGIC_PARAM_PHNUM_MAX</code> parameter controls how many ELF program sections will be processed.</p>
<p>The <code>MAGIC_PARAM_SHNUM_MAX</code> parameter controls how many ELF sections will be processed.</p>
<p>The <code>MAGIC_PARAM_REGEX_MAX</code> parameter controls the maximum length for regex searches.</p>
<p>The <code>MAGIC_PARAM_BYTES_MAX</code> parameter controls the maximum number of bytes to look inside a file.</p>
<p>The <code>MAGIC_PARAM_ENCODING_MAX</code> parameter controls the maximum number of bytes to scan for encoding detection.</p>
<p>The <code>MAGIC_PARAM_ELF_SHSIZE_MAX</code> parameter controls the maximum number of bytes in an elf section.</p>
<p>The <code>MAGIC_PARAM_MAGWARN_MAX</code> parameter controls the maximum number of warnings to tolerate in a magic file.</p>
<p>The <code>magic_version</code>() command returns the version number of this library which is compiled into the shared library using the constant <code>MAGIC_VERSION</code> from <code>&lt;magic.h&gt;</code>. This can be used by client programs to verify that the version they compile against is the same as the version that they run against.</p>
<p>The <code>magic_getpath</code>() command returns the colon separated list of magic database locations. If the <var>filename</var> is non-NULL, then it is returned. Otherwise, if the <code>MAGIC</code> environment variable is defined, then it is returned. Otherwise, if <var>action</var> is 0 (meaning &quot;file load&quot;), then any user-specific magic database file is included. Otherwise, only the system default magic database path is included.</p> <h2>RETURN VALUES</h2>
<p>The function <code>magic_open</code>() returns a magic cookie on success and <code>NULL</code> on failure setting errno to an appropriate value. It will set errno to <code>EINVAL</code> if an unsupported value for flags was given. The <code>magic_list</code>(), <code>magic_load</code>(), <code>magic_compile</code>(), and <code>magic_check</code>() functions return 0 on success and -1 on failure. The <code>magic_buffer</code>(), <code>magic_getpath</code>(), and <code>magic_file</code>(), functions return a string on success and <code>NULL</code> on failure. The <code>magic_error</code>() function returns a textual description of the errors of the above functions, or <code>NULL</code> if there was no error. The <code>magic_version</code>() always returns the version number of the library. Finally, <code>magic_setflags</code>() returns -1 on systems that don't support <a href="/docs/linux/man/3-utime/">utime</a>(3), or <a href="/docs/linux/man/2-utimes/">utimes</a>(2) when <code>MAGIC_PRESERVE_ATIME</code> is set.</p> <h2>FILES</h2>
<dl> 
<dt>/usr/share/misc/magic</dt> 
<dd>The non-compiled default magic database.</dd> 
<dt>/usr/share/misc/magic.mgc</dt> 
<dd>The compiled default magic database.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-file/">file</a>(1), <a href="/docs/linux/man/5-magic/">magic</a>(5)</p> <h2>BUGS</h2>
<p>The results from <code>magic_buffer</code>() and <code>magic_file</code>() where the buffer and the file contain the same data can produce different results, because in the <code>magic_file</code>() case, the program can <a href="/docs/linux/man/2-lseek/">lseek</a>(2) and <a href="/docs/linux/man/2-stat/">stat</a>(2) the file descriptor.</p> <h2>AUTHORS</h2>
<p>Måns Rullgård Initial libmagic implementation, and configuration. <br/> Christos Zoulas API cleanup, error code and allocation handling.</p>
