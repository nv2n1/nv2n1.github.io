---
title: "archive_write_set_options(3)"
name: "archive_write_set_options"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_write_set_options/"
description: "archive_write_set_filter_option, archive_write_set_format_option, archive_write_set_option, archive_write_set_options – functions controlling options for writing archives"
---

<p><code>archive_write_set_filter_option</code>, <code>archive_write_set_format_option</code>, <code>archive_write_set_option</code>, <code>archive_write_set_options</code> – functions controlling options for writing archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>int
archive_write_set_filter_option(struct archive *, const char *module, const char *option, const char *value);
int
archive_write_set_format_option(struct archive *, const char *module, const char *option, const char *value);
int
archive_write_set_option(struct archive *, const char *module, const char *option, const char *value);
int
archive_write_set_options(struct archive *, const char *options);</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide a way for libarchive clients to configure specific write modules.</p>
<dl> 
<dt><code>archive_write_set_filter_option</code>(), <code>archive_write_set_format_option</code>()</dt> 
<dd>Specifies an option that will be passed to the currently-registered filters (including decompression filters) or format readers. <p>If <var>option</var> and <var>value</var> are both <code>NULL</code>, these functions will do nothing and <code>ARCHIVE_OK</code> will be returned. If <var>option</var> is <code>NULL</code> but <var>value</var> is not, these functions will do nothing and <code>ARCHIVE_FAILED</code> will be returned.</p> <p>If <var>module</var> is not <code>NULL</code>, <var>option</var> and <var>value</var> will be provided to the filter or reader named <var>module</var>. The return value will be either <code>ARCHIVE_OK</code> if the option was successfully handled or <code>ARCHIVE_WARN</code> if the option was unrecognized by the module or could otherwise not be handled. If there is no such module, <code>ARCHIVE_FAILED</code> will be returned.</p> <p>If <var>module</var> is <code>NULL</code>, <var>option</var> and <var>value</var> will be provided to every registered module. If any module returns <code>ARCHIVE_FATAL</code>, this value will be returned immediately. Otherwise, <code>ARCHIVE_OK</code> will be returned if any module accepts the option, and <code>ARCHIVE_FAILED</code> in all other cases.</p> </dd> 
<dt><code>archive_write_set_option</code>()</dt> 
<dd>Calls <code>archive_write_set_format_option</code>(), then <code>archive_write_set_filter_option</code>(). If either function returns <code>ARCHIVE_FATAL</code>, <code>ARCHIVE_FATAL</code> will be returned immediately. Otherwise, the greater of the two values will be returned.</dd> 
<dt><code>archive_write_set_options</code>()</dt> 
<dd><var>options</var> is a comma-separated list of options. If <var>options</var> is <code>NULL</code> or empty, <code>ARCHIVE_OK</code> will be returned immediately. <p>Individual options have one of the following forms:</p> <dl> 
<dt><var>option=value</var></dt> 
<dd>The option/value pair will be provided to every module. Modules that do not accept an option with this name will ignore it.</dd> 
<dt><var>option</var></dt> 
<dd>The option will be provided to every module with a value of “1”.</dd> 
<dt><var>!option</var></dt> 
<dd>The option will be provided to every module with a NULL value.</dd> 
<dt><var>module:option=value</var>, <var>module:option</var>, <var>module:!option</var></dt> 
<dd>As above, but the corresponding option and value will be provided only to modules whose name matches <var>module</var>.</dd> </dl> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>Filter b64encode</dt> 
<dd> <dl> 
<dt><code>mode</code></dt> 
<dd>The value is interpreted as octal digits specifying the file mode.</dd> 
<dt><code>name</code></dt> 
<dd>The value specifies the file name.</dd> </dl> </dd> 
<dt>Filter bzip2</dt> 
<dd> <dl> 
<dt><code>compression-level</code></dt> 
<dd>The value is interpreted as a decimal integer specifying the bzip2 compression level. Supported values are from 1 to 9.</dd> </dl> </dd> 
<dt>Filter gzip</dt> 
<dd> <dl> 
<dt><code>compression-level</code></dt> 
<dd>The value is interpreted as a decimal integer specifying the gzip compression level. Supported values are from 0 to 9.</dd> 
<dt><code>timestamp</code></dt> 
<dd>Store timestamp. This is enabled by default.</dd> </dl> </dd> 
<dt>Filter lrzip</dt> 
<dd> <dl> 
<dt><code>compression</code>=<var>type</var></dt> 
<dd>Use <var>type</var> as compression method. Supported values are “bzip2”, “gzipi”, “lzo” (ultra fast), and “zpaq” (best, extremely slow).</dd> 
<dt><code>compression-level</code></dt> 
<dd>The value is interpreted as a decimal integer specifying the lrzip compression level. Supported values are from 1 to 9.</dd> </dl> </dd> 
<dt>Filter lz4</dt> 
<dd> <dl> 
<dt><code>compression-level</code></dt> 
<dd>The value is interpreted as a decimal integer specifying the lz4 compression level. Supported values are from 0 to 9.</dd> 
<dt><code>stream-checksum</code></dt> 
<dd>Enable stream checksum. This is enabled by default.</dd> 
<dt><code>block-checksum</code></dt> 
<dd>Enable block checksum. This is disabled by default.</dd> 
<dt><code>block-size</code></dt> 
<dd>The value is interpreted as a decimal integer specifying the lz4 compression block size. Supported values are from 4 to 7 (default).</dd> 
<dt><code>block-dependence</code></dt> 
<dd>Use the previous block of the block being compressed for a compression dictionary to improve compression ratio. This is disabled by default.</dd> </dl> </dd> 
<dt>Filter lzop</dt> 
<dd> <dl> 
<dt><code>compression-level</code></dt> 
<dd>The value is interpreted as a decimal integer specifying the lzop compression level. Supported values are from 1 to 9.</dd> </dl> </dd> 
<dt>Filter uuencode</dt> 
<dd> <dl> 
<dt><code>mode</code></dt> 
<dd>The value is interpreted as octal digits specifying the file mode.</dd> 
<dt><code>name</code></dt> 
<dd>The value specifies the file name.</dd> </dl> </dd> 
<dt>Filter xz</dt> 
<dd> <dl> 
<dt><code>compression-level</code></dt> 
<dd>The value is interpreted as a decimal integer specifying the compression level. Supported values are from 0 to 9.</dd> 
<dt><code>threads</code></dt> 
<dd>The value is interpreted as a decimal integer specifying the number of threads for multi-threaded lzma compression. If supported, the default value is read from <code>lzma_cputhreads</code>().</dd> </dl> </dd> 
<dt>Filter zstd</dt> 
<dd> <dl> 
<dt><code>compression-level</code></dt> 
<dd>The value is interpreted as a decimal integer specifying the compression level. Supported values depend on the library version, common values are from 1 to 22.</dd> 
<dt><code>long</code></dt> 
<dd>Enables long distance matching. The value is interpreted as a decimal integer specifying log2 window size in bytes. Values from 10 to 30 for 32 bit, or 31 for 64 bit, are supported.</dd> 
<dt><code>threads</code></dt> 
<dd>The value is interpreted as a decimal integer specifying the number of threads for multi-threaded zstd compression. If set to 0, zstd will attempt to detect and use the number of active physical CPU cores.</dd> </dl> </dd> 
<dt>Format 7zip</dt> 
<dd> <dl> 
<dt><code>compression</code></dt> 
<dd>The value is one of “store”, “copy”, “deflate”, “bzip2”, “lzma1”, “lzma2”, “ppmd”, or “zstd” to indicate how the following entries should be compressed. The values “store” and “copy” are synonyms. Note that this setting is ignored for directories, symbolic links, and other special entries.</dd> 
<dt><code>compression-level</code></dt> 
<dd>The value is interpreted as a decimal integer specifying the compression level. Values between 0 and 9 are supported, with the exception of bzip2 which only supports values between 1 and 9, and zstd which may support negative values depending on the library version and commonly used values 1 through 22. The interpretation of the compression level depends on the chosen compression method.</dd> 
<dt><code>threads</code></dt> 
<dd>The value is interpreted as a decimal integer specifying the number of threads for multi-threaded compression (for compressors like zstd that support it). If set to 0, an attempt will be made to discover the number of CPU cores.</dd> </dl> </dd> 
<dt>Format bin</dt> 
<dd> <dl> 
<dt><code>hdrcharset</code></dt> 
<dd>The value is used as a character set name that will be used when translating file names.</dd> </dl> </dd> 
<dt>Format gnutar</dt> 
<dd> <dl> 
<dt><code>hdrcharset</code></dt> 
<dd>The value is used as a character set name that will be used when translating file, group and user names.</dd> </dl> </dd> 
<dt>Format iso9660 - volume metadata</dt> 
<dd>These options are used to set standard ISO9660 metadata. <dl> 
<dt><code>abstract-file</code>=<var>filename</var></dt> 
<dd>The file with the specified name will be identified in the ISO9660 metadata as holding the abstract for this volume. Default: none.</dd> 
<dt><code>application-id</code>=<var>filename</var></dt> 
<dd>The file with the specified name will be identified in the ISO9660 metadata as holding the application identifier for this volume. Default: none.</dd> 
<dt><code>biblio-file</code>=<var>filename</var></dt> 
<dd>The file with the specified name will be identified in the ISO9660 metadata as holding the bibliography for this volume. Default: none.</dd> 
<dt><code>copyright-file</code>=<var>filename</var></dt> 
<dd>The file with the specified name will be identified in the ISO9660 metadata as holding the copyright for this volume. Default: none.</dd> 
<dt><code>publisher</code>=<var>filename</var></dt> 
<dd>The file with the specified name will be identified in the ISO9660 metadata as holding the publisher information for this volume. Default: none.</dd> 
<dt><code>volume-id</code>=<var>string</var></dt> 
<dd>The specified string will be used as the Volume Identifier in the ISO9660 metadata. It is limited to 32 bytes. Default: none.</dd> </dl> </dd> 
<dt>Format iso9660 - boot support</dt> 
<dd>These options are used to make an ISO9660 image that can be directly booted on various systems. <dl> 
<dt><code>boot</code>=<var>filename</var></dt> 
<dd>The file matching this name will be used as the El Torito boot image file.</dd> 
<dt><code>boot-catalog</code>=<var>name</var></dt> 
<dd>The name that will be used for the El Torito boot catalog. Default: <var>boot.catalog</var></dd> 
<dt><code>boot-info-table</code></dt> 
<dd>The boot image file provided by the <code>boot</code>=<var>filename</var> option will be edited with appropriate boot information in bytes 8 through 64. Default: disabled</dd> 
<dt><code>boot-load-seg</code>=<var>hexadecimal-number</var></dt> 
<dd>The load segment for a no-emulation boot image.</dd> 
<dt><code>boot-load-size</code>=<var>decimal-number</var></dt> 
<dd>The number of &quot;virtual&quot; 512-byte sectors to be loaded from a no-emulation boot image. Some very old BIOSes can only load very small images, setting this value to 4 will often allow such BIOSes to load the first part of the boot image (which will then need to be intelligent enough to load the rest of itself). This should not be needed unless you are trying to support systems with very old BIOSes. This defaults to the full size of the image.</dd> 
<dt><code>boot-type</code>=<var>value</var></dt> 
<dd>Specifies the boot semantics used by the El Torito boot image: If the <var>value</var> is <code>fd</code>, then the boot image is assumed to be a bootable floppy image. If the <var>value</var> is <code>hd</code>, then the boot image is assumed to be a bootable hard disk image. If the <var>value</var> is <code>no-emulation</code>, the boot image is used without floppy or hard disk emulation. If the boot image is exactly 1.2MB, 1.44MB, or 2.88MB, then the default is <code>fd</code>, otherwise the default is <code>no-emulation</code>.</dd> </dl> </dd> 
<dt>Format iso9660 - filename and size extensions</dt> 
<dd>Various extensions to the base ISO9660 format. <dl> 
<dt><code>allow-ldots</code></dt> 
<dd>If enabled, allows filenames to begin with a leading period. If disabled, filenames that begin with a leading period will have that period replaced by an underscore character in the standard ISO9660 namespace. This does not impact names stored in the Rockridge or Joliet extension area. Default: disabled.</dd> 
<dt><code>allow-lowercase</code></dt> 
<dd>If enabled, allows filenames to contain lowercase characters. If disabled, filenames will be forced to uppercase. This does not impact names stored in the Rockridge or Joliet extension area. Default: disabled.</dd> 
<dt><code>allow-multidot</code></dt> 
<dd>If enabled, allows filenames to contain multiple period characters, in violation of the ISO9660 specification. If disabled, additional periods will be converted to underscore characters. This does not impact names stored in the Rockridge or Joliet extension area. Default: disabled.</dd> 
<dt><code>allow-period</code></dt> 
<dd>If enabled, allows filenames to contain trailing period characters, in violation of the ISO9660 specification. If disabled, trailing periods will be converted to underscore characters. This does not impact names stored in the Rockridge or Joliet extension area. Default: disabled.</dd> 
<dt><code>allow-pvd-lowercase</code></dt> 
<dd>If enabled, the Primary Volume Descriptor may contain lowercase ASCII characters, in violation of the ISO9660 specification. If disabled, characters will be converted to uppercase ASCII. Default: disabled.</dd> 
<dt><code>allow-sharp-tilde</code></dt> 
<dd>If enabled, sharp and tilde characters will be permitted in filenames, in violation if the ISO9660 specification. If disabled, such characters will be converted to underscore characters. Default: disabled.</dd> 
<dt><code>allow-vernum</code></dt> 
<dd>If enabled, version numbers will be included with files. If disabled, version numbers will be suppressed, in violation of the ISO9660 standard. This does not impact names stored in the Rockridge or Joliet extension area. Default: enabled.</dd> 
<dt><code>iso-level</code></dt> 
<dd>This enables support for file size and file name extensions in the core ISO9660 area. The name extensions specified here do not affect the names stored in the Rockridge or Joliet extension areas. <dl> 
<dt><code>iso-level=1</code></dt> 
<dd>The most compliant form of ISO9660 image. Filenames are limited to 8.3 uppercase format, directory names are limited to 8 uppercase characters, files are limited to 4 GiB, the complete ISO9660 image cannot exceed 4 GiB.</dd> 
<dt><code>iso-level=2</code></dt> 
<dd>Filenames are limited to 30 uppercase characters with a 30-character extension, directory names are limited to 30 characters, files are limited to 4 GiB.</dd> 
<dt><code>iso-level=3</code></dt> 
<dd>As with <code>iso-level=2</code>, except that files may exceed 4 GiB.</dd> 
<dt><code>iso-level=4</code></dt> 
<dd>As with <code>iso-level=3</code>, except that filenames may be up to 193 characters and may include arbitrary 8-bit characters.</dd> </dl> </dd> 
<dt><code>joliet</code></dt> 
<dd>Microsoft's Joliet extensions store a completely separate set of directory information about each file. In particular, this information includes Unicode filenames of up to 255 characters. Default: enabled.</dd> 
<dt><code>limit-depth</code></dt> 
<dd>If enabled, libarchive will use directory relocation records to ensure that no pathname exceeds the ISO9660 limit of 8 directory levels. If disabled, no relocation will occur. Default: enabled.</dd> 
<dt><code>limit-dirs</code></dt> 
<dd>If enabled, libarchive will cause an error if there are more than 65536 directories. If disabled, there is no limit on the number of directories. Default: enabled</dd> 
<dt><code>pad</code></dt> 
<dd>If enabled, 300 kiB of zero bytes will be appended to the end of the archive. Default: enabled</dd> 
<dt><code>relaxed-filenames</code></dt> 
<dd>If enabled, all 7-bit ASCII characters are permitted in filenames (except lowercase characters unless <code>allow-lowercase</code> is also specified). This violates ISO9660 standards. This does not impact names stored in the Rockridge or Joliet extension area. Default: disabled.</dd> 
<dt><code>rockridge</code></dt> 
<dd>The Rockridge extensions store an additional set of POSIX-style file information with each file, including mtime, atime, ctime, permissions, and long filenames with arbitrary 8-bit characters. These extensions also support symbolic links and other POSIX file types. Default: enabled.</dd> </dl> </dd> 
<dt>Format iso9660 - zisofs support</dt> 
<dd>The zisofs extensions permit each file to be independently compressed using a gzip-compatible compression. This can provide significant size savings, but requires the reading system to have support for these extensions. These extensions are disabled by default. <dl> 
<dt><code>compression-level</code>=number</dt> 
<dd>The compression level used by the deflate compressor. Ranges from 0 (least effort) to 9 (most effort). Default: 6</dd> 
<dt><code>zisofs</code></dt> 
<dd>Synonym for <code>zisofs=direct</code>.</dd> 
<dt><code>zisofs=direct</code></dt> 
<dd>Compress each file in the archive. Unlike <code>zisofs=indirect</code>, this is handled entirely within libarchive and does not require a separate utility. For best results, libarchive tests each file and will store the file uncompressed if the compression does not actually save any space. In particular, files under 2k will never be compressed. Note that boot image files are never compressed.</dd> 
<dt><code>zisofs=indirect</code></dt> 
<dd>Recognizes files that have already been compressed with the <code>mkzftree</code> utility and sets up the necessary file metadata so that readers will correctly identify these as zisofs-compressed files.</dd> 
<dt><code>zisofs-exclude</code>=<var>filename</var></dt> 
<dd>Specifies a filename that should not be compressed when using <code>zisofs=direct</code>. This option can be provided multiple times to suppress compression on many files.</dd> </dl> </dd> 
<dt>Format mtree</dt> 
<dd> <dl> 
<dt><code>cksum</code>, <code>device</code>, <code>flags</code>, <code>gid</code>, <code>gname</code>, <code>indent</code>, <code>link</code>, <code>md5</code>, <code>mode</code>, <code>nlink</code>, <code>rmd160</code>, <code>sha1</code>, <code>sha256</code>, <code>sha384</code>, <code>sha512</code>, <code>size</code>, <code>time</code>, <code>uid</code>, <code>uname</code></dt> 
<dd>Enable a particular keyword in the mtree output. Prefix with an exclamation mark to disable the corresponding keyword. The default is equivalent to “device, flags, gid, gname, link, mode, nlink, size, time, type, uid, uname”.</dd> 
<dt><code>all</code></dt> 
<dd>Enables all of the above keywords.</dd> 
<dt><code>use-set</code></dt> 
<dd>Enables generation of <code>/set</code> lines that specify default values for the following files and/or directories.</dd> 
<dt><code>indent</code></dt> 
<dd>XXX needs explanation XXX</dd> </dl> </dd> 
<dt>Format newc</dt> 
<dd> <dl> 
<dt><code>hdrcharset</code></dt> 
<dd>The value is used as a character set name that will be used when translating file names.</dd> </dl> </dd> 
<dt>Format odc</dt> 
<dd> <dl> 
<dt><code>hdrcharset</code></dt> 
<dd>The value is used as a character set name that will be used when translating file names.</dd> </dl> </dd> 
<dt>Format pwb</dt> 
<dd> <dl> 
<dt><code>hdrcharset</code></dt> 
<dd>The value is used as a character set name that will be used when translating file names.</dd> </dl> </dd> 
<dt>Format pax</dt> 
<dd> <dl> 
<dt><code>align</code></dt> 
<dd>Pad the extended header of each regular file so that the file data that follows begins on a multiple of the given number of bytes within the uncompressed archive stream. The value must be a power of two and a multiple of 512. Because the alignment is applied to the uncompressed stream, it is independent of any compression filter: the decompressed archive is aligned regardless of whether the archive is compressed. This allows tools to share file contents out of an uncompressed archive (or an uncompressed copy of one) using reflinks or <a href="/docs/linux/man/2-copy_file_range/">copy_file_range</a>(2), at the cost of some extra padding. Files shorter than the alignment are not padded.</dd> 
<dt><code>hdrcharset</code></dt> 
<dd>The value is used as a character set name that will be used when translating file, group and user names. The value is one of “BINARY” or “UTF-8”. With “BINARY” there is no character conversion, with “UTF-8” names are converted to UTF-8.</dd> 
<dt><code>xattrheader</code></dt> 
<dd>When storing extended attributes, this option configures which headers should be written. The value is one of “all”, “LIBARCHIVE”, or “SCHILY”. By default, both “LIBARCHIVE.xattr” and “SCHILY.xattr” headers are written.</dd> </dl> </dd> 
<dt>Format ustar</dt> 
<dd> <dl> 
<dt><code>hdrcharset</code></dt> 
<dd>The value is used as a character set name that will be used when translating file, group and user names.</dd> </dl> </dd> 
<dt>Format v7tar</dt> 
<dd> <dl> 
<dt><code>hdrcharset</code></dt> 
<dd>The value is used as a character set name that will be used when translating file, group and user names.</dd> </dl> </dd> 
<dt>Format warc</dt> 
<dd> <dl> 
<dt><code>omit-warcinfo</code></dt> 
<dd>Set to “true” to disable output of the warcinfo record.</dd> </dl> </dd> 
<dt>Format xar</dt> 
<dd> <dl> 
<dt><code>checksum</code>=<var>type</var></dt> 
<dd>Use <var>type</var> as file checksum method. Supported values are “none”, “md5”, “sha1” (default), “sha256”, and “sha512”.</dd> 
<dt><code>compression</code>=<var>type</var></dt> 
<dd>Use <var>type</var> as compression method. Supported values are “none”, “bzip2”, “gzip” (default), “lzma” and “xz”.</dd> 
<dt><code>compression_level</code></dt> 
<dd>The value is a decimal integer from 1 to 9 specifying the compression level.</dd> 
<dt><code>toc-checksum</code>=<var>type</var></dt> 
<dd>Use <var>type</var> as table of contents checksum method. Supported values are “none”, “md5”, “sha1” (default), “sha256”, and “sha512”.</dd> </dl> </dd> 
<dt>Format zip</dt> 
<dd> <dl> 
<dt><code>compression</code></dt> 
<dd>The value is either “store”, “deflate”, “bzip2”, “lzma”, “xz”, or “zstd” to indicate how the following entries should be compressed. Note that this setting is ignored for directories, symbolic links, and other special entries.</dd> 
<dt><code>compression-level</code></dt> 
<dd>The value is interpreted as a decimal integer specifying the compression level. Values between 0 and 9 are supported. A compression level of 0 switches the compression method to “store”, other values will enable “deflate”, “bzip2”, “lzma”, or “zstd” compression (in order of priority, depending on what libraries are linked) with the given level.</dd> 
<dt><code>threads</code></dt> 
<dd>The value is interpreted as a decimal integer specifying the number of threads to use for compression. It is supported only for “xz” or “zstd” compression and ignored for any other. A threads value of 0 is a special one requesting to detect and use as many threads as the number of active physical CPU cores.</dd> 
<dt><code>encryption</code></dt> 
<dd>Enable encryption using traditional zip encryption.</dd> 
<dt><code>encryption</code>=<var>type</var></dt> 
<dd>Use <var>type</var> as encryption type. Supported values are “zipcrypt” (traditional zip encryption), “aes128” (WinZip AES-128 encryption) and “aes256” (WinZip AES-256 encryption).</dd> 
<dt><code>experimental</code></dt> 
<dd>This boolean option enables or disables experimental Zip features that may not be compatible with other Zip implementations.</dd> 
<dt><code>fakecrc32</code></dt> 
<dd>This boolean option disables CRC calculations. All CRC fields are set to zero. It should not be used except for testing purposes.</dd> 
<dt><code>hdrcharset</code></dt> 
<dd>The value is used as a character set name that will be used when translating file names.</dd> 
<dt><code>zip64</code></dt> 
<dd>Zip64 extensions provide additional file size information for entries larger than 4 GiB. They also provide extended file offset and archive size information when archives exceed 4 GiB. By default, the Zip writer selectively enables these extensions only as needed. In particular, if the file size is unknown, the Zip writer will include Zip64 extensions to guard against the possibility that the file might be larger than 4 GiB. <p>Setting this boolean option will force the writer to use Zip64 extensions even for small files that would not otherwise require them. This is primarily useful for testing.</p> <p>Disabling this option with <code>!zip64</code> will force the Zip writer to avoid Zip64 extensions: It will reject files with size greater than 4 GiB, it will reject any new entries once the total archive size reaches 4 GiB, and it will not use Zip64 extensions for files with unknown size. In particular, this can improve compatibility when generating archives where the entry sizes are not known in advance.</p> </dd> </dl> </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example creates an archive write handle to create a gzip-compressed ISO9660 format image. The two options here specify that the ISO9660 archive will use <var>kernel.img</var> as the boot image for El Torito booting, and that the gzip compressor should use the maximum compression level.</p> <pre>a = archive_write_new();
archive_write_add_filter_gzip(a);
archive_write_set_format_iso9660(a);
archive_write_set_options(a, &quot;boot=kernel.img,compression=9&quot;);
archive_write_open_filename(a, filename, blocksize);</pre> <h2>ERRORS</h2>
<p>More detailed error codes and textual descriptions are available from the <code>archive_errno</code>() and <code>archive_error_string</code>() functions.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_read_set_options(3), archive_write(3), libarchive(3)</p> <h2>HISTORY</h2>
<p>The <code>libarchive</code> library first appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>The options support for libarchive was originally implemented by Michihiro NAKAJIMA.</p>
