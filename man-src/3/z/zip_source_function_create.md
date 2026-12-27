---
title: "zip_source_function_create(3)"
name: "zip_source_function_create"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_function_create/"
description: "zip_source_function, zip_source_function_create – create data source from function"
---

<p><code>zip_source_function</code>, <code>zip_source_function_create</code> – create data source from function</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_source_t *
zip_source_function(zip_t *archive, zip_source_callback fn, void *userdata);
zip_source_t *
zip_source_function_create(zip_source_callback fn, void *userdata, zip_error_t *error);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <code>zip_source_function</code>() and <code>zip_source_function_create</code>() create a zip source from the user-provided function <var>fn</var>, which must be of the following type:</p>
<p><var>typedef zip_int64_t</var> <code>(*zip_source_callback)</code>(<var>void *userdata</var>, <var>void *data</var>, <var>zip_uint64_t len</var>, <var>zip_source_cmd_t cmd</var>);</p>
<p><var>archive</var> or <var>error</var> are used for reporting errors and can be <code>NULL</code>.</p>
<p>When called by the library, the first argument is the <var>userdata</var> argument supplied to the function. The next two arguments are a buffer <var>data</var> of size <var>len</var> when data is passed in or expected to be returned, or else <code>NULL</code> and 0. The last argument, <var>cmd</var>, specifies which action the function should perform.</p>
<p>Depending on the uses, there are three useful sets of commands to be supported by a <code>zip_source_callback</code>():</p>
<dl> 
<dt>read source</dt> 
<dd>Providing streamed data (for file data added to archives). Must support <code>ZIP_SOURCE_OPEN</code>, <code>ZIP_SOURCE_READ</code>, <code>ZIP_SOURCE_CLOSE</code>, <code>ZIP_SOURCE_STAT</code>, and <code>ZIP_SOURCE_ERROR</code>. <p>If your source uses any allocated memory (including <var>userdata</var>) it should also implement <code>ZIP_SOURCE_FREE</code> to avoid memory leaks.</p> </dd> 
<dt>seekable read source</dt> 
<dd>Same as previous, but from a source allowing reading from arbitrary offsets (also for read-only zip archive). Must additionally support <code>ZIP_SOURCE_SEEK</code>, <code>ZIP_SOURCE_TELL</code>, and <code>ZIP_SOURCE_SUPPORTS</code>.</dd> 
<dt>read/write source</dt> 
<dd>Same as previous, but additionally allowing writing (also for writable zip archives). Must additionally support <code>ZIP_SOURCE_BEGIN_WRITE</code>, <code>ZIP_SOURCE_COMMIT_WRITE</code>, <code>ZIP_SOURCE_ROLLBACK_WRITE</code>, <code>ZIP_SOURCE_SEEK_WRITE</code>, <code>ZIP_SOURCE_TELL_WRITE</code>, and <code>ZIP_SOURCE_REMOVE</code>. <p>On top of the above, supporting the pseudo-command <code>ZIP_SOURCE_SUPPORTS_REOPEN</code> allows calling <code>zip_source_open</code>() again after calling <code>zip_source_close</code>().</p> </dd>
</dl> <h3><code>ZIP_SOURCE_ACCEPT_EMPTY</code></h3>
<p>Return 1 if an empty source should be accepted as a valid zip archive. This is the default if this command is not supported by a source. File system backed sources should return 0.</p> <h3><code>ZIP_SOURCE_BEGIN_WRITE</code></h3>
<p>Prepare the source for writing. Use this to create any temporary file(s).</p> <h3><code>ZIP_SOURCE_BEGIN_WRITE_CLONING</code></h3>
<p>Prepare the source for writing, keeping the first <var>len</var> bytes of the original file. Only implement this command if it is more efficient than copying the data, and if it does not destructively overwrite the original file (you still have to be able to execute <code>ZIP_SOURCE_ROLLBACK_WRITE</code>).</p>
<p>The next write should happen at byte <var>offset</var>.</p> <h3><code>ZIP_SOURCE_CLOSE</code></h3>
<p>Reading is done.</p> <h3><code>ZIP_SOURCE_COMMIT_WRITE</code></h3>
<p>Finish writing to the source. Replace the original data with the newly written data. Clean up temporary files or internal buffers. Subsequently opening and reading from the source should return the newly written data.</p> <h3><code>ZIP_SOURCE_ERROR</code></h3>
<p>Get error information. <var>data</var> points to an array of two ints, which should be filled with the libzip error code and the corresponding system error code for the error that occurred. See zip_errors(3) for details on the error codes. If the source stores error information in a zip_error_t, use zip_error_to_data(3) and return its return value. Otherwise, return 2 * sizeof(int).</p> <h3><code>ZIP_SOURCE_FREE</code></h3>
<p>Clean up and free all resources, including <var>userdata</var>. The callback function will not be called again.</p> <h3><code>ZIP_SOURCE_GET_FILE_ATTRIBUTES</code></h3>
<p>Provide information about various data. Then the data should be put in the appropriate entry in the passed <var>zip_file_attributes_t</var> argument, and the appropriate <code>ZIP_FILE_ATTRIBUTES_*</code> value must be or'ed into the <var>valid</var> member to denote that the corresponding data has been provided. A <var>zip_file_attributes_t</var> structure can be initialized using zip_file_attributes_init(3).</p>
<dl> 
<dt>ASCII mode</dt> 
<dd>If a file is a plaintext file in ASCII. Can be used by extraction tools to automatically convert line endings (part of the internal file attributes). Member <var>ascii</var>, flag <code>ZIP_FILE_ATTRIBUTES_ASCII</code>.</dd> 
<dt>General Purpose Bit Flags (limited to Compression Flags)</dt> 
<dd>The general purpose bit flag in the zip in the local and central directory headers contain information about the compression method. Member <var>general_purpose_bit_flags</var> and <var>general_purpose_bit_mask</var> to denote which members have been set; flag <code>ZIP_FILE_ATTRIBUTES_GENERAL_PURPOSE_BIT_FLAGS</code>.</dd> 
<dt>External File Attributes</dt> 
<dd>The external file attributes (usually operating system-specific). Member <var>external_file_attributes</var>, flag <code>ZIP_FILE_ATTRIBUTES_EXTERNAL_FILE_ATTRIBUTES</code>.</dd> 
<dt>Version Needed</dt> 
<dd>A minimum version needed required to unpack this entry (in the usual &quot;major * 10 + minor&quot; format). Member <var>version_needed</var>, flag <code>ZIP_FILE_ATTRIBUTES_VERSION_NEEDED</code>.</dd> 
<dt>Operating System</dt> 
<dd>One of the operating systems as defined by the <code>ZIP_OPSYS_*</code> variables (see zip.h). This value affects the interpretation of the external file attributes. Member <var>host_system</var>, flag <code>ZIP_FILE_ATTRIBUTES_HOST_SYSTEM</code>.</dd>
</dl> <h3><code>ZIP_SOURCE_OPEN</code></h3>
<p>Prepare for reading.</p> <h3><code>ZIP_SOURCE_READ</code></h3>
<p>Read data into the buffer <var>data</var> of size <var>len</var>. Return the number of bytes placed into <var>data</var> on success, and zero for end-of-file.</p> <h3><code>ZIP_SOURCE_REMOVE</code></h3>
<p>Remove the underlying file. This is called if a zip archive is empty when closed.</p> <h3><code>ZIP_SOURCE_ROLLBACK_WRITE</code></h3>
<p>Abort writing to the source. Discard written data. Clean up temporary files or internal buffers. Subsequently opening and reading from the source should return the original data.</p> <h3><code>ZIP_SOURCE_SEEK</code></h3>
<p>Specify position to read next byte from, like <a href="/docs/linux/man/3-fseek/">fseek</a>(3). Use ZIP_SOURCE_GET_ARGS(3) to decode the arguments into the following struct:</p> <pre>struct zip_source_args_seek {
    zip_int64_t offset;
    int whence;
};</pre> <p>If the size of the source's data is known, use zip_source_seek_compute_offset(3) to validate the arguments and compute the new offset.</p> <h3><code>ZIP_SOURCE_SEEK_WRITE</code></h3>
<p>Specify position to write next byte to, like <a href="/docs/linux/man/3-fseek/">fseek</a>(3). See <code>ZIP_SOURCE_SEEK</code> for details.</p> <h3><code>ZIP_SOURCE_STAT</code></h3>
<p>Get meta information for the input data. <var>data</var> points to an allocated <var>struct zip_stat</var>, which should be initialized using zip_stat_init(3) and then filled in.</p>
<p>For uncompressed, unencrypted data, all information is optional. However, fill in as much information as is readily available.</p>
<p>If the data is compressed, <code>ZIP_STAT_COMP_METHOD</code>, <code>ZIP_STAT_SIZE</code>, and <code>ZIP_STAT_CRC</code> must be filled in.</p>
<p>If the data is encrypted, <code>ZIP_STAT_ENCRYPTION_METHOD</code>, <code>ZIP_STAT_COMP_METHOD</code>, <code>ZIP_STAT_SIZE</code>, and <code>ZIP_STAT_CRC</code> must be filled in.</p>
<p>Information only available after the source has been read (e.g., size) can be omitted in an earlier call. <i>NOTE</i>: <code>zip_source_function</code>() may be called with this argument even after being called with <code>ZIP_SOURCE_CLOSE</code>.</p>
<p>Return sizeof(struct zip_stat) on success.</p> <h3><code>ZIP_SOURCE_SUPPORTS</code></h3>
<p>Return bitmap specifying which commands are supported. Use zip_source_make_command_bitmap(3). If this command is not implemented, the source is assumed to be a read source without seek support.</p> <h3><code>ZIP_SOURCE_TELL</code></h3>
<p>Return the current read offset in the source, like <a href="/docs/linux/man/3-ftell/">ftell</a>(3).</p> <h3><code>ZIP_SOURCE_TELL_WRITE</code></h3>
<p>Return the current write offset in the source, like <a href="/docs/linux/man/3-ftell/">ftell</a>(3).</p> <h3><code>ZIP_SOURCE_WRITE</code></h3>
<p>Write data to the source. Return number of bytes written.</p> <h3><code>ZIP_SOURCE_SUPPORTS_REOPEN</code></h3>
<p>This command is never actually invoked, support for it signals the ability to handle multiple open/read/close cycles.</p> <h3>Return Values</h3>
<p>Commands should return -1 on error. <code>ZIP_SOURCE_ERROR</code> will be called to retrieve the error code. On success, commands return 0, unless specified otherwise in the description above.</p> <h3>Calling Conventions</h3>
<p>The library will always issue <code>ZIP_SOURCE_OPEN</code> before issuing <code>ZIP_SOURCE_READ</code>, <code>ZIP_SOURCE_SEEK</code>, or <code>ZIP_SOURCE_TELL</code>. When it no longer wishes to read from this source, it will issue <code>ZIP_SOURCE_CLOSE</code>. If the library wishes to read the data again, it will issue <code>ZIP_SOURCE_OPEN</code> a second time. If the function is unable to provide the data again, it should return -1.</p>
<p><code>ZIP_SOURCE_BEGIN_WRITE</code> or <code>ZIP_SOURCE_BEGIN_WRITE_CLONING</code> will be called before <code>ZIP_SOURCE_WRITE</code>, <code>ZIP_SOURCE_SEEK_WRITE</code>, or <code>ZIP_SOURCE_TELL_WRITE</code>. When writing is complete, either <code>ZIP_SOURCE_COMMIT_WRITE</code> or <code>ZIP_SOURCE_ROLLBACK_WRITE</code> will be called.</p>
<p><code>ZIP_SOURCE_ACCEPT_EMPTY</code>, <code>ZIP_SOURCE_GET_FILE_ATTRIBUTES</code>, and <code>ZIP_SOURCE_STAT</code> can be issued at any time.</p>
<p><code>ZIP_SOURCE_ERROR</code> will only be issued in response to the function returning -1.</p>
<p><code>ZIP_SOURCE_FREE</code> will be the last command issued; if <code>ZIP_SOURCE_OPEN</code> was called and succeeded, <code>ZIP_SOURCE_CLOSE</code> will be called before <code>ZIP_SOURCE_FREE</code>, and similarly for <code>ZIP_SOURCE_BEGIN_WRITE</code> or <code>ZIP_SOURCE_BEGIN_WRITE_CLONING</code> and <code>ZIP_SOURCE_COMMIT_WRITE</code> or <code>ZIP_SOURCE_ROLLBACK_WRITE</code>.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the created source is returned. Otherwise, <code>NULL</code> is returned and the error code in <var>archive</var> or <var>error</var> is set to indicate the error (unless it is <code>NULL</code>).</p> <h2>ERRORS</h2>
<p><code>zip_source_function</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_add(3), zip_file_attributes_init(3), zip_file_replace(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5), zip_stat_init(3)</p> <h2>HISTORY</h2>
<p><code>zip_source_function</code>() and <code>zip_source_function_create</code>() were added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
