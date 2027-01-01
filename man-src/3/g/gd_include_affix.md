---
title: "gd_include_affix(3)"
name: "gd_include_affix"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_include_affix/"
description: "gd_include, gd_include_affix, gd_include_ns – add a format specification fragment to a Dirfile"
---

<p>gd_include, gd_include_affix, gd_include_ns – add a format specification fragment to a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_include(DIRFILE *dirfile, const char *include_file, int parent_fragment, unsigned long flags);
int gd_include_affix(DIRFILE *dirfile, const char *include_file, int parent_fragment, const char *prefix, const char *suffix, unsigned long flags);
int gd_include_ns(DIRFILE *dirfile, const char *include_file, int parent_fragment, const char *namespace, unsigned long flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_include_affix</b>() function adds the format specification fragment given by the path <i>include_file</i> to the specified dirfile, possibly creating the fragment, using the affixes specified. This occurs as if, in the existing fragment indexed by <i>parent_fragment</i>, the following directive were present:</p>
<dl> 
 
<dd><b>/INCLUDE</b> <i>&lt;include_file&gt; &lt;prefix&gt; &lt;suffix&gt;</i></dd>
</dl>
<p>(see <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)). The <i>prefix</i> may include a namespace, separated from the rest of the prefix, which may be the empty string, by a dot (<i>.</i>). If a parser callback function had been specified when the dirfile was opened using <b>gd_cbopen</b>(3), or added later with <b>gd_parser_callback</b>(3), this callback function will be called if a syntax error is encountered while parsing the included fragment.</p>
<p>Passing NULL as <i>prefix</i> or <i>suffix</i> is the same as using the empty string (ie. the corresponding affix is empty).</p>
<p>The function <b>gd_include</b>() is equivalent to calling <b>gd_include_affix</b>() with both <i>prefix</i> and <i>suffix</i> equal to NULL.</p>
<p>The function <b>gd_include_ns</b>() is equivalent to calling <b>gd_include_affix</b>() with <i>suffix</i> equal to NULL and <i>prefix</i> equal to <i>namespace</i> concatenated with a trailing dot.</p>
<p>The <i>flags</i> argument should be a bitwise-or'd collection of zero or more of the following flags:</p>
<p><b>GD_ARM_ENDIAN</b></p>
<dl> 
<dt><b>GD_NOT_ARM_ENDIAN</b></dt> 
<dd>Specifies that double precision floating point raw data on disk are, or are not, stored in the middle-endian format used by older ARM processors. <p>These flag only set the default endianness, and will be overridden when an <b>/ENDIAN</b> directive specifies the byte sex of <b>RAW</b> fields, unless <b>GD_FORCE_ENDIAN</b> is also specified.</p> <p>On every platform, one of these flags (<b>GD_NOT_ARM_ENDIAN</b> on all but middle-ended ARM systems) indicates the native behaviour of the platform. That symbol will equal zero, and may be omitted.</p> </dd>
</dl>
<p><b>GD_BIG_ENDIAN</b></p>
<dl> 
<dt><b>GD_LITTLE_ENDIAN</b></dt> 
<dd>Specifies the default byte sex of raw data stored on disk to be either big-endian (most significant byte first) or little-endian (least significant byte first). Omitting both flags indicates the default should be the native endianness of the platform. <p>Unlike the ARM endianness flags above, neither of these symbols is ever zero. Specifying both these flags together will cause the library to assume that the endianness of the data is opposite to that of the native architecture, whatever that might be.</p> <p>These flag only set the default endianness, and will be overridden when an <b>/ENDIAN</b> directive specifies the byte sex of <b>RAW</b> fields, unless <b>GD_FORCE_ENDIAN</b> is also specified.</p> </dd> 
<dt><b>GD_CREAT</b></dt> 
<dd>An empty fragment will be created, if one does not already exist. The fragment will have mode <b>S_IRUSR</b> | <b>S_IWUSR</b> | <b>S_IRGRP</b> | <b>S_IWGRP</b> | <b>S_IROTH</b> | <b>S_IWOTH</b> (0666), modified by the caller's umask value (see <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2)).</dd> 
<dt><b>GD_EXCL</b></dt> 
<dd>Ensure that this call creates a new fragment: when specified along with <b>GD_CREAT</b>, the call will fail if the file specified by <i>include_file</i> already exists. If <b>GD_CREAT</b> is not specified, this flag is ignord. This flag suffers from all the limitations of the <b>O_EXCL</b> flag as indicated in <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</dd> 
<dt><b>GD_FORCE_ENCODING</b></dt> 
<dd>Specifies that <b>/ENCODING</b> directives (see <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)) found in the fragment should be ignored. The encoding scheme specified in <i>flags</i> will be used instead (see below).</dd> 
<dt><b>GD_FORCE_ENDIAN</b></dt> 
<dd>Specifies that <b>/ENDIAN</b> directives (see <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)) found in the fragment should be ignored. When specified with one of <b>GD_BIG_ENDIAN</b> or <b>GD_LITTLE_ENDIAN</b>, the indicated endianness will be assumed. If this flag is specified with neither of those flags, the fragment will be assumed to have the endianness of the native architecture.</dd> 
<dt><b>GD_IGNORE_DUPS</b></dt> 
<dd>If the fragment specifies more than one field with the same name, or a field with the same name as an existing field, all but one of them will be ignored by the parser. Without this flag, parsing would fail with the <b>GD_E_FORMAT</b> error, possibly resulting in invocation of the registered callback function. Which of the duplicate fields is kept is not specified, nor whether an existing field takes precedence over a new one or not. As a result, this flag is typically only useful in the case where identical copies of a field specification line are present. <p>No indication is provided to indicate whether a duplicate field has been discarded. If finer grained control is required, the caller should handle <b>GD_E_FORMAT_DUPLICATE</b> suberrors itself with an appropriate callback function.</p> </dd> 
<dt><b>GD_IGNORE_REFS</b></dt> 
<dd>If the dirfile currently has a reference field (either because one was specified explicitly, or else because the first <b>RAW</b> field was used), <b>/REFERENCE</b> directives in the included fragment will be ignored. Otherwise, a <b>/REFERENCE</b> directive in the included fragment will replace the current reference field in the dirfile.</dd> 
<dt><b>GD_PEDANTIC</b></dt> 
<dd>Specifies that unrecognised lines found during the parsing of the fragment should always cause a fatal error. Without this flag, if a <b>VERSION</b> directive (see <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)) indicates that the fragment being opened conforms Standards Version newer than the version understood by the library, unrecognised lines will be silently ignored.</dd> 
<dt><b>GD_TRUNC</b></dt> 
<dd>If <i>include_file</i> already exists, it will be truncated before opening. If the file does not exist, this flag is ignored.  </dd>
</dl>
<p>The <i>flags</i> argument may also be bitwise or'd with one of the following symbols indicating the default encoding scheme of the fragment. Like the endianness flags, the choice of encoding here is ignored if the encoding is specified in the fragment itself, unless <b>GD_FORCE_ENCODED</b> is also specified. If none of these symbols is present, <b>GD_AUTO_ENCODED</b> is assumed, unless this call results in creation or truncation of the fragment. In that case, <b>GD_UNENCODED</b> is assumed. See <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5) for details on dirfile encoding schemes.</p>
<dl> 
<dt><b>GD_AUTO_ENCODED</b></dt> 
<dd>Specifies that the encoding type is not known in advance, but should be detected by the GetData library. Detection is accomplished by searching for raw data files with extensions appropriate to the encoding scheme. This method will notably fail if the the library is called via <b>gd_putdata</b>(3) to create a previously non-existent raw field unless a read is first successfully performed on the dirfile. Once the library has determined the encoding scheme for the first time, it remembers it for subsequent calls.</dd> 
<dt><b>GD_BZIP2_ENCODED</b></dt> 
<dd>Specifies that raw data files are compressed using the Burrows-Wheeler block sorting text compression algorithm and Huffman coding, as implemented in the bzip2 format.</dd> 
<dt><b>GD_FLAC_ENCODED</b></dt> 
<dd>Specifies that raw data files are compressed using the Free Lossless Audio Coded (FLAC).</dd> 
<dt><b>GD_GZIP_ENCODED</b></dt> 
<dd>Specifies that raw data files are compressed using Lempel-Ziv coding (LZ77) as implemented in the gzip format.</dd> 
<dt><b>GD_LZMA_ENCODED</b></dt> 
<dd>Specifies that raw data files are compressed using the Lempel-Ziv Markov Chain Algorithm (LZMA) as implemented in the xz container format.</dd> 
<dt><b>GD_SIE_ENCODED</b></dt> 
<dd>Specified that raw data files are sample-index encoded, similar to run-length encoding, suitable for data that change rarely.</dd> 
<dt><b>GD_SLIM_ENCODED</b></dt> 
<dd>Specifies that raw data files are compressed using the slimlib library.</dd> 
<dt><b>GD_TEXT_ENCODED</b></dt> 
<dd>Specifies that raw data files are encoded as text files containing one data sample per line.</dd> 
<dt><b>GD_UNENCODED</b></dt> 
<dd>Specifies that raw data files are not encoded, but written verbatim to disk.</dd> 
<dt><b>GD_ZZIP_ENCODED</b></dt> 
<dd>Specifies that raw data files are compressed using the DEFLATE algorithm. All raw data files for a given fragment are collected together and stored in a PKZIP archive called raw.zip.</dd> 
<dt><b>GD_ZZSLIM_ENCODED</b></dt> 
<dd>Specifies that raw data files are compressed using a combinations of compression schemes: first files are slim-compressed, as with the <b>GD_SLIM_ENCODED</b> scheme, and then they are collected together and compressed (again) into a PKZIP archive called raw.zip, as in the <b>GD_ZZIP_ENCODED</b> scheme.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, these functions return the format specification index of the newly added fragment. On error, they return a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The supplied dirfile was opened in read-only mode.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The supplied parent fragment index was out of range.</dd> 
<dt><b>GD_E_BAD_REFERENCE</b></dt> 
<dd>The reference field specified by a <b>/REFERENCE</b> directive in the fragment (see <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)) was not found, or was not a <b>RAW</b> field. In this case, the included fragment will still be added to the dirfile, but the <b>/REFERENCE</b> directive will be ignored.</dd> 
<dt><b>GD_E_CALLBACK</b></dt> 
<dd>The registered callback function returned an unrecognised response.</dd> 
<dt><b>GD_E_FORMAT</b></dt> 
<dd>A syntax error occurred in the fragment.</dd> 
<dt><b>GD_E_LINE_TOO_LONG</b></dt> 
<dd>The parser encountered a line in the format specification longer than it was able to deal with. Lines are limited by the storage size of <b>ssize_t</b>. On 32-bit systems, this limits format specification lines to 2**31 characters. The limit is larger on 64-bit systems.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occured while trying to read or create the fragment.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the parent fragment was protected from change.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>dirfile_include</b>() function appeared in GetData-0.4.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_include</b>().</p>
<p>The <b>gd_include_affix</b>() function appeared in GetData-0.8.0.</p>
<p>In GetData-0.10.0, the error return from these functions changed from -1 to a negative-valued error code. The <b>gd_include_ns</b>() function also appeared in this release.</p>
<p>See <b>gd_open</b>(3) for history of the flags.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_alter_affixes</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_fragmentname</b>(3), <b>gd_nfragments</b>(3), <b>gd_open</b>(3), <b>gd_parser_callback</b>(3), <b>gd_reference</b>(3), <b>gd_uninclude</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
