---
title: "libzip(3)"
name: "libzip"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libzip/"
description: "libzip – library for manipulating zip archives"
---

<p><code>libzip</code> – library for manipulating zip archives</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><code>libzip</code> is a library for reading, creating, and modifying zip archives.</p>
<p>The main design criteria for <code>libzip</code> were:</p>
<ul> <li>Maintain a stable API without breaking backwards compatibility.</li> <li>Do not create corrupt files, even in case of errors.</li> <li>Do not delete data.</li> <li>Be efficient.</li>
</ul>
<p>For this reason, when modifying zip archives, <code>libzip</code> writes to a temporary file and replaces the original zip archive atomically.</p> <h2>GENERAL NOTES</h2>
<p>When adding files to an archive, the file data is only read when the new archive is written. Therefore all files added must remain valid until the archive is closed with zip_close(3) or zip_discard(3).</p>
<p>Unless explicitly documented, functions should not be passed <code>NULL</code> pointers as arguments.</p> <h2>DATA TYPES</h2>
<p>These data types correspond to central concepts in <code>libzip</code>. Most of them are private, meaning you can't allocate them or access their members directly. This allows extending the structures in the future without breaking compatibility.</p> <h3>zip_t</h3>
<p>This type represents an opened archive. See <a href="/docs/linux/man/5-zip/">zip</a>(5).</p> <h3>zip_file_t</h3>
<p>This type represents a file from an archive that has been opened for reading. See <a href="/docs/linux/man/5-zip_file/">zip_file</a>(5).</p> <h3>zip_source_t</h3>
<p>This type represents a source (or destination) of data. It is used in <code>libzip</code> for providing data when adding or replacing files, accessing data from a file inside an archive, and the data for the archive as a whole. See <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5).</p> <h3>zip_error_t</h3>
<p>This type represents information about an error. Its type can be checked against pre-defined constants and it can be converted to a human readable string. See <a href="/docs/linux/man/5-zip_error/">zip_error</a>(5).</p> <h2>FILE NAMES</h2> <h3>Encoding</h3>
<p>Names of files in the host file system are expected in UTF-8 encoding. On Windows, variants for ASCII and UTF-16 are also available.</p>
<p>Names of files inside archives are by default expected in UTF-8 encoding. Other encodings can be requested by using the flags <code>ZIP_FL_ENC_CP437</code> and <code>ZIP_FL_ENC_RAW</code>.</p>
<p>For details see the relevant man pages.</p> <h3>Directory Separator</h3>
<p>The zip format requires the use of forward slash (‘/’) as directory separator. Since backslash (‘\’) can be part of a valid file name on Unix systems, <code>libzip</code> does not automatically convert them, even on Windows. It is the responsibility of the programmer to ensure that all directory separators are passed as forward slashes to <code>libzip</code>.</p> <h2>THREAD SAFETY</h2>
<p>In general, different zip archives opened by <code>libzip</code> are independent of each other and can be used by parallel-running threads without locking. If you want to use an archive from multiple threads, you have to synchronize access to it yourself. If you use an archive as a source for zip_file_add(3) or zip_file_replace(3), access to the target archive must be synchronized with access to the source archive as well.</p> <h2>READING ZIP ARCHIVES</h2> <h3>Open Archive</h3>
<ul> <li>zip_open(3)</li> <li>zip_open_from_source(3)</li> <li>zip_fdopen(3)</li>
</ul> <h3>Get Archive Attributes</h3>
<ul> <li>zip_get_archive_comment(3)</li> <li>zip_get_archive_flag(3)</li> <li>zip_get_num_entries(3)</li>
</ul> <h3>Find Files</h3>
<ul> <li>zip_name_locate(3)</li>
</ul> <h3>Read Files</h3>
<ul> <li>zip_fopen(3)</li> <li>zip_fopen_encrypted(3)</li> <li>zip_fopen_index(3)</li> <li>zip_fopen_index_encrypted(3)</li> <li>zip_fread(3)</li> <li>zip_file_is_seekable(3)</li> <li>zip_fseek(3) (uncompressed files only)</li> <li>zip_ftell(3)</li> <li>zip_fclose(3)</li>
</ul> <h3>Close Archive</h3>
<ul> <li>zip_close(3)</li>
</ul> <h3>Get File Attributes</h3>
<ul> <li>zip_stat(3)</li> <li>zip_file_get_comment(3)</li> <li>zip_file_get_external_attributes(3)</li> <li>zip_get_name(3)</li>
</ul> <h3>Miscellaneous</h3>
<ul> <li>zip_compression_method_supported(3)</li> <li>zip_encryption_method_supported(3)</li> <li>zip_set_default_password(3)</li>
</ul> <h2>CREATING/MODIFYING ZIP ARCHIVES</h2> <h3>Create/Open Archive</h3>
<ul> <li>zip_open(3)</li>
</ul> <h3>Add/Change Files and Directories</h3>
<ul> <li>zip_dir_add(3)</li> <li>zip_file_add(3)</li> <li>zip_file_replace(3)</li> <li>zip_file_set_comment(3)</li> <li>zip_file_set_dostime(3)</li> <li>zip_file_set_external_attributes(3)</li> <li>zip_file_set_encryption(3)</li> <li>zip_file_set_mtime(3)</li> <li>zip_set_file_compression(3)</li> <li>zip_source_buffer(3)</li> <li>zip_source_file(3)</li> <li>zip_source_filep(3)</li> <li>zip_source_zip(3)</li>
</ul> <h3>Rename Files</h3>
<ul> <li>zip_rename(3)</li>
</ul> <h3>Delete Files</h3>
<ul> <li>zip_delete(3)</li>
</ul> <h3>Revert Changes</h3>
<ul> <li>zip_unchange(3)</li> <li>zip_unchange_all(3)</li> <li>zip_unchange_archive(3)</li>
</ul> <h3>Read/Modify Extra Fields</h3>
<ul> <li>zip_file_extra_field_delete(3)</li> <li>zip_file_extra_field_delete_by_id(3)</li> <li>zip_file_extra_field_get(3)</li> <li>zip_file_extra_field_get_by_id(3)</li> <li>zip_file_extra_field_set(3)</li> <li>zip_file_extra_fields_count(3)</li> <li>zip_file_extra_fields_count_by_id(3)</li>
</ul> <h3>Close Archive (Writing)</h3>
<ul> <li>zip_close(3)</li> <li>zip_discard(3)</li>
</ul> <h3>Miscellaneous (Writing)</h3>
<ul> <li>zip_file_attributes_init(3)</li> <li>zip_libzip_version(3)</li> <li>zip_register_cancel_callback_with_state(3)</li> <li>zip_register_progress_callback_with_state(3)</li> <li>zip_set_archive_comment(3)</li> <li>zip_set_archive_flag(3)</li> <li><a href="/docs/linux/man/5-zip_source/">zip_source</a>(5)</li>
</ul> <h2>SOURCES</h2> <h3>Create Source</h3>
<ul> <li>zip_source_buffer(3)</li> <li>zip_source_file(3)</li> <li>zip_source_filep(3)</li> <li>zip_source_function(3)</li> <li>zip_source_layered(3)</li> <li>zip_source_zip(3)</li>
</ul> <h3>Using Source</h3>
<ul> <li>zip_file_add(3)</li> <li>zip_file_replace(3)</li> <li>zip_open_from_source(3)</li>
</ul> <h3>Implementing Source</h3>
<ul> <li>zip_source_pass_to_lower_layer(3)</li>
</ul> <h3>Source Life Cycle</h3>
<ul> <li>zip_source_free(3)</li> <li>zip_source_keep(3)</li>
</ul> <h2>ERROR HANDLING</h2>
<ul> <li>zip_error_strerror(3)</li> <li>zip_strerror(3)</li> <li>zip_file_strerror(3)</li> <li>zip_file_get_error(3)</li> <li>zip_get_error(3)</li> <li>zip_error_init_with_code(3)</li> <li>zip_error_set(3)</li> <li>zip_error_set_from_source(3)</li> <li>zip_error_system_type(3)</li> <li>zip_errors(3)</li>
</ul> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
