---
title: "libarchive_changes(3)"
name: "libarchive_changes"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libarchive_changes/"
description: "libarchive_changes – changes in libarchive interface"
---

<p><code>libarchive_changes</code> – changes in libarchive interface</p> <h2>CHANGES IN LIBARCHIVE 3</h2>
<p>This page describes user-visible changes in libarchive3, and lists public functions and other symbols changed, deprecated or removed in libarchive3, along with their replacements if any.</p> <h3>Multiple Filters</h3>
<p>Libarchive2 permitted a single (input or output) filter active on an archive. Libarchive3 extends this into a variable-length stack. Where <code>archive_write_set_compression_XXX</code>() would replace any existing filter, <code>archive_write_add_filter_XXX</code>() extends the write pipeline with another filter.</p> <h3>Character Set Handling</h3>
<p>Libarchive2 assumed that the local platform uses Unicode as the native wchar_t encoding, which is true on Windows, modern Linux, and a few other systems, but is certainly not universal. As a result, pax format archives were written incorrectly on some systems, since pax format requires UTF-8 and libarchive 2 incorrectly assumed that wchar_t strings can be easily converted to UTF-8.</p>
<p>Libarchive3 uses the standard iconv library to convert between character sets and is introducing the notion of a “default character set for the archive”. To support this, archive_entry objects can now be bound to a particular archive when they are created. The automatic character set conversions performed by archive_entry objects when reading and writing filenames, usernames, and other strings will now use an appropriate default character set:</p>
<p>If the archive_entry object is bound to an archive, it will use the default character set for that archive.</p>
<p>The platform default character encoding (as returned by <code>nl_langinfo</code>(<var>CHARSET</var>)) will be used if nothing else is specified.</p>
<p>Libarchive3 also introduces charset options to many of the archive readers and writers to control the character set that will be used for filenames written in those archives. When possible, this will be set automatically based on information in the archive itself. Combining this with the notion of a default character set for the archive should allow you to configure libarchive to read archives from other platforms and have the filenames and other information transparently converted to the character encoding suitable for your application.</p> <h3>Prototype Changes</h3>
<p>These changes break binary compatibility; libarchive3 has a new shared library version to reflect these changes. The library now uses portable wide types such as int64_t instead of less-portable types such as off_t, gid_t, uid_t, and ino_t.</p>
<p>There are a few cases where these changes will affect your source code:</p>
<ul> <li>In some cases, libarchive's wider types will introduce the possibility of truncation: for example, on a system with a 16-bit uid_t, you risk having uid <code>65536</code> be truncated to uid <code>0</code>, which can cause serious security problems.</li> <li>Typedef function pointer types will be incompatible. For example, if you define custom skip callbacks, you may have to use code similar to the following if you want to support building against libarchive2 and libarchive3: <pre>#if ARCHIVE_VERSION_NUMBER &lt; 3000000
typedef off_t myoff_t;
#else
typedef int64_t myoff_t;
#endif

myoff_t
my_skip_function(struct archive *a, void *v, myoff_t o)
{
    ... implementation ...
}</pre> </li>
</ul>
<p>Affected functions:</p>

<ul> <li><code>archive_entry_gid</code>(), <code>archive_entry_set_gid</code>()</li> <li><code>archive_entry_uid</code>(), <code>archive_entry_set_uid</code>()</li> <li><code>archive_entry_ino</code>(), <code>archive_entry_set_ino</code>()</li> <li><code>archive_read_data_block</code>(), <code>archive_write_data_block</code>()</li> <li><code>archive_read_disk_gname</code>(), <code>archive_read_disk_uname</code>()</li> <li><code>archive_read_disk_set_gname_lookup</code>(), <code>archive_read_disk_set_group_lookup</code>(), <code>archive_read_disk_set_uname_lookup</code>(), <code>archive_read_disk_set_user_lookup</code>()</li> <li><code>archive_skip_callback</code>()</li> <li><code>archive_read_extract_set_skip_file</code>(), <code>archive_write_disk_set_skip_file</code>(), <code>archive_write_set_skip_file</code>()</li> <li><code>archive_write_disk_set_group_lookup</code>(), <code>archive_write_disk_set_user_lookup</code>()</li>
</ul>
<p>Where these functions or their arguments took or returned gid_t, ino_t, off_t, or uid_t they now take or return int64_t or equivalent.</p> <h3>Deprecated Symbols</h3>
<p>Symbols deprecated in libarchive3 will be removed in libarchive4. These symbols, along with their replacements if any, are listed below:</p>
<dl> 
<dt><code>archive_position_compressed</code>(), <code>archive_position_uncompressed</code>()</dt> 
<dd><code>archive_filter_bytes</code>()</dd> 
<dt><code>archive_compression</code>()</dt> 
<dd><code>archive_filter_code</code>()</dd> 
<dt><code>archive_compression_name</code>()</dt> 
<dd><code>archive_filter_name</code>()</dd> 
<dt><code>archive_read_finish</code>(), <code>archive_write_finish</code>()</dt> 
<dd><code>archive_read_free</code>(), <code>archive_write_free</code>()</dd> 
<dt><code>archive_read_open_file</code>(), <code>archive_write_open_file</code>()</dt> 
<dd><code>archive_read_open_filename</code>(), <code>archive_write_open_filename</code>()</dd> 
<dt><code>archive_read_support_compression_all</code>()</dt> 
<dd><code>archive_read_support_filter_all</code>()</dd> 
<dt><code>archive_read_support_compression_bzip2</code>()</dt> 
<dd><code>archive_read_support_filter_bzip2</code>()</dd> 
<dt><code>archive_read_support_compression_compress</code>()</dt> 
<dd><code>archive_read_support_filter_compress</code>()</dd> 
<dt><code>archive_read_support_compression_gzip</code>()</dt> 
<dd><code>archive_read_support_filter_gzip</code>()</dd> 
<dt><code>archive_read_support_compression_lzip</code>()</dt> 
<dd><code>archive_read_support_filter_lzip</code>()</dd> 
<dt><code>archive_read_support_compression_lzma</code>()</dt> 
<dd><code>archive_read_support_filter_lzma</code>()</dd> 
<dt><code>archive_read_support_compression_none</code>()</dt> 
<dd><code>archive_read_support_filter_none</code>()</dd> 
<dt><code>archive_read_support_compression_program</code>()</dt> 
<dd><code>archive_read_support_filter_program</code>()</dd> 
<dt><code>archive_read_support_compression_program_signature</code>()</dt> 
<dd><code>archive_read_support_filter_program_signature</code>()</dd> 
<dt><code>archive_read_support_compression_rpm</code>()</dt> 
<dd><code>archive_read_support_filter_rpm</code>()</dd> 
<dt><code>archive_read_support_compression_uu</code>()</dt> 
<dd><code>archive_read_support_filter_uu</code>()</dd> 
<dt><code>archive_read_support_compression_xz</code>()</dt> 
<dd><code>archive_read_support_filter_xz</code>()</dd> 
<dt><code>archive_write_set_compression_bzip2</code>()</dt> 
<dd><code>archive_write_add_filter_bzip2</code>()</dd> 
<dt><code>archive_write_set_compression_compress</code>()</dt> 
<dd><code>archive_write_add_filter_compress</code>()</dd> 
<dt><code>archive_write_set_compression_gzip</code>()</dt> 
<dd><code>archive_write_add_filter_gzip</code>()</dd> 
<dt><code>archive_write_set_compression_lzip</code>()</dt> 
<dd><code>archive_write_add_filter_lzip</code>()</dd> 
<dt><code>archive_write_set_compression_lzma</code>()</dt> 
<dd><code>archive_write_add_filter_lzma</code>()</dd> 
<dt><code>archive_write_set_compression_none</code>()</dt> 
<dd><code>archive_write_add_filter_none</code>()</dd> 
<dt><code>archive_write_set_compression_program</code>()</dt> 
<dd><code>archive_write_add_filter_program</code>()</dd> 
<dt><code>archive_write_set_compression_filter</code>()</dt> 
<dd><code>archive_write_add_filter_filter</code>()</dd>
</dl> <h3>Removed Symbols</h3>
<p>These symbols, listed below along with their replacements if any, were deprecated in libarchive2, and are not part of libarchive3.</p>
<dl> 
<dt><code>archive_api_feature</code>()</dt> 
<dd><code>archive_version_number</code>()</dd> 
<dt><code>archive_api_version</code>()</dt> 
<dd><code>archive_version_number</code>()</dd> 
<dt><code>archive_version</code>()</dt> 
<dd><code>archive_version_string</code>()</dd> 
<dt><code>archive_version_stamp</code>()</dt> 
<dd><code>archive_version_number</code>()</dd> 
<dt><code>archive_read_set_filter_options</code>()</dt> 
<dd><code>archive_read_set_options</code>() or <code>archive_read_set_filter_option</code>()</dd> 
<dt><code>archive_read_set_format_options</code>()</dt> 
<dd><code>archive_read_set_options</code>() or <code>archive_read_set_format_option</code>()</dd> 
<dt><code>archive_write_set_filter_options</code>()</dt> 
<dd><code>archive_write_set_options</code>() or <code>archive_write_set_filter_option</code>()</dd> 
<dt><code>archive_write_set_format_options</code>()</dt> 
<dd><code>archive_write_set_options</code>() or <code>archive_write_set_format_option</code>()</dd> 
<dt><code>ARCHIVE_API_FEATURE</code></dt> 
<dd><code>ARCHIVE_VERSION_NUMBER</code></dd> 
<dt><code>ARCHIVE_API_VERSION</code></dt> 
<dd><code>ARCHIVE_VERSION_NUMBER</code></dd> 
<dt><code>ARCHIVE_VERSION_STAMP</code></dt> 
<dd><code>ARCHIVE_VERSION_NUMBER</code></dd> 
<dt><code>ARCHIVE_LIBRARY_VERSION</code></dt> 
<dd><code>ARCHIVE_VERSION_STRING</code></dd> 
<dt><code>ARCHIVE_COMPRESSION_NONE</code></dt> 
<dd><code>ARCHIVE_FILTER_NONE</code></dd> 
<dt><code>ARCHIVE_COMPRESSION_GZIP</code></dt> 
<dd><code>ARCHIVE_FILTER_GZIP</code></dd> 
<dt><code>ARCHIVE_COMPRESSION_BZIP2</code></dt> 
<dd><code>ARCHIVE_FILTER_BZIP2</code></dd> 
<dt><code>ARCHIVE_COMPRESSION_COMPRESS</code></dt> 
<dd><code>ARCHIVE_FILTER_COMPRESS</code></dd> 
<dt><code>ARCHIVE_COMPRESSION_PROGRAM</code></dt> 
<dd><code>ARCHIVE_FILTER_PROGRAM</code></dd> 
<dt><code>ARCHIVE_COMPRESSION_LZMA</code></dt> 
<dd><code>ARCHIVE_FILTER_LZMA</code></dd> 
<dt><code>ARCHIVE_COMPRESSION_XZ</code></dt> 
<dd><code>ARCHIVE_FILTER_XZ</code></dd> 
<dt><code>ARCHIVE_COMPRESSION_UU</code></dt> 
<dd><code>ARCHIVE_FILTER_UU</code></dd> 
<dt><code>ARCHIVE_COMPRESSION_RPM</code></dt> 
<dd><code>ARCHIVE_FILTER_RPM</code></dd> 
<dt><code>ARCHIVE_COMPRESSION_LZIP</code></dt> 
<dd><code>ARCHIVE_FILTER_LZIP</code></dd> 
<dt><code>ARCHIVE_BYTES_PER_RECORD</code></dt> 
<dd><code>512</code></dd> 
<dt><code>ARCHIVE_DEFAULT_BYTES_PER_BLOCK</code></dt> 
<dd><code>10240</code></dd>
</dl> <h2>SEE ALSO</h2>
<p>archive_read(3), archive_read_filter(3), archive_read_format(3), archive_read_set_options(3), archive_util(3), archive_write(3), archive_write_filter(3), archive_write_format(3), archive_write_set_options(3), libarchive(3)</p>
