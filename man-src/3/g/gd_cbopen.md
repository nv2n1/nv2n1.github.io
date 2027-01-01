---
title: "gd_cbopen(3)"
name: "gd_cbopen"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_cbopen/"
description: "gd_open, gd_cbopen – open or create a Dirfile"
---

<p>gd_open, gd_cbopen – open or create a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
DIRFILE* gd_open(const char *dirfilename, unsigned long flags);
DIRFILE* gd_cbopen(const char *dirfilename, unsigned long flags, gd_parser_callback_t sehandler, void *extra);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_cbopen</b>() function opens or creates the dirfile specified by <i>dirfilename</i>, returning a DIRFILE object associated with it. Opening a dirfile will cause the library to read and parse the dirfile's format specification (see <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)).</p>
<p>If not NULL, <i>sehandler</i> should be a pointer to a function which will be called whenever a syntax error is encountered during parsing the format specification. Specify NULL for this parameter if no callback function is to be used. The caller may use this function to correct the error or modify the error handling of the format specification parser. See <b>The Callback Function</b> section below for details on this function. The <i>extra</i> argument allows the caller to pass data to the callback function. The pointer will be passed to the callback function verbatim.</p>
<p>The <b>gd_open</b>() function is equivalent to <b>gd_cbopen</b>(), with <i>sehandler</i> and <i>extra</i> set to NULL.</p>
<p>The <i>flags</i> argument should include one of the <i>access modes</i>: <b>GD_RDONLY</b> (read-only) or <b>GD_RDWR</b> (read-write), and may also contain zero or more of the following flags, bitwise-or'd together:</p>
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
<dd>An empty dirfile will be created, if one does not already exist. This will create both the dirfile directory and an empty format specification file called <i>format</i>. If the call creates a dirfile, then the specified access mode is ignored: a newly-created DIRFILE is always opened with access mode <b>GD_RDWR</b>, even if <b>GD_RDONLY</b> had been specified. <p>The directory will have have mode <b>S_IRWXU</b> | <b>S_IRWXG</b> | <b>S_IRWXO</b> (0777), modified by the caller's umask value (see <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2)). The <i>format</i> file will have mode <b>S_IRUSR</b> | <b>S_IWUSR</b> | <b>S_IRGRP</b> | <b>S_IWGRP</b> | <b>S_IROTH</b> | <b>S_IWOTH</b> (0666), also modified by the caller's umask. The owner of the dirfile directory and <i>format</i> file will be the effective user ID of the caller. Group ownership follows the rules outlined in <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2).</p> </dd> 
<dt><b>GD_EXCL</b></dt> 
<dd>Ensure that this call creates a dirfile: when specified along with <b>GD_CREAT</b>, the call will fail if the dirfile specified by <i>dirfilename</i> already exists. If <b>GD_CREAT</b> is not specified, this flag is ignored. This flag suffers from all the limitations of the <b>O_EXCL</b> flag as indicated in <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</dd> 
<dt><b>GD_FORCE_ENCODING</b></dt> 
<dd>Specifies that <b>/ENCODING</b> directives (see <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)) found in the dirfile format specification should be ignored. The encoding scheme specified in <i>flags</i> will be used instead (see below).</dd> 
<dt><b>GD_FORCE_ENDIAN</b></dt> 
<dd>Specifies that <b>/ENDIAN</b> directives (see <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)) found in the dirfile format specification should be ignored. All raw data will be assumed to have the byte sex indicated through the presence or absence of the <b>GD_ARM_ENDIAN</b>, <b>GD_BIG_ENDIAN</b>, <b>GD_LITTLE_ENDIAN</b>, and <b>GD_NOT_ARM_ENDIAN</b> flags.</dd> 
<dt><b>GD_IGNORE_DUPS</b></dt> 
<dd>If the dirfile format metadata specifies more than one field with the same name, all but one of them will be ignored by the parser. Without this flag, parsing would fail with the <b>GD_E_FORMAT</b> error, possibly resulting in invocation of the registered callback function. Which of the duplicate fields is kept is not specified. As a result, this flag is typically only useful in the case where identical copies of a field specification line are present. <p>No indication is provided to indicate whether a duplicate field has been discarded. If finer grained control is required, the caller should handle <b>GD_E_FORMAT_DUPLICATE</b> suberrors itself with an appropriate callback function.</p> </dd> 
<dt><b>GD_PEDANTIC</b></dt> 
<dd>Reject dirfiles which don't conform to the Dirfile Standards. See the <b>Standards Compliance</b> section below for full details.</dd> 
<dt><b>GD_PERMISSIVE</b></dt> 
<dd>Allow non-compliant format specification syntax, even when given along with a conflicting <b>/VERSION</b> directive. See the <b>Standards Compliance</b> section below for full details.</dd> 
<dt><b>GD_PRETTY_PRINT</b></dt> 
<dd>When dirfile metadata are flushed to disk (either explicitly via <b>gd_metaflush</b>(3), <b>gd_rewrite_fragment</b>(3), or <b>gd_flush</b>(3) or implicitly by closing the dirfile), an attempt will be made to create a nicer looking format specification (from a human-readable standpoint). What this explicitly means is not part of the API, and any particular behaviour should not be relied on. If the dirfile is opened read-only, this flag is ignored.</dd> 
<dt><b>GD_TRUNC</b></dt> 
<dd>If <i>dirfilename</i> specifies an already existing dirfile, it will be truncated before opening. Since <b>gd_cbopen</b>() decides whether <i>dirfilename</i> specifies an existing dirfile before attempting to parse the dirfile, <i>dirfilename</i> is considered to specify an existing dirfile if it refers to a directory containing a regular file called <b>format</b>, regardless of the content or form of that file. <p>Truncation occurs by deleting every regular file and symlink in the specified directory, whether the files were referred to by the dirfile before truncation or not. Accordingly, this flag should be used with caution. Unless <b>GD_TRUNCSUB</b> is also specified, subdirectories are left untouched. Notably, this operation does not consider directories used in <b>/INCLUDE</b> directives. If the dirfile does not exist, this flag is ignored.</p> </dd> 
<dt><b>GD_TRUNCSUB</b></dt> 
<dd>If specified along with <b>GD_TRUNC</b>, truncation will descend into subdirectories, deleting all regular files and symlinks recursively. It does not descend into directories pointed to by symbolic links: in these cases, just the symlink itself is deleted. If specified without an accompanying <b>GD_TRUNC</b>, this flag is ignored.</dd> 
<dt><b>GD_VERBOSE</b></dt> 
<dd>Specifies that whenever an error is triggered by the library when working on this dirfile, the corresponding error string, which can be retrieved by calling <b>gd_error_string</b>(3), should be written on the caller's standard error stream (<b><a href="/docs/linux/man/3-stderr/">stderr</a></b>(3)) by GetData. The error string may be prefixed by a string specified by the caller; see <b>gd_verbose_prefix</b>(3). Without this flag, GetData writes nothing to standard error. (GetData never writes to standard output.)</dd>
</dl>
<p>Those flags which affect the operation of the library beyond this call itself may be modified later using the <b>gd_flags</b>(3) function.</p>
<p>The <i>flags</i> argument may also be bitwise or'd with one of the following symbols indicating the default encoding scheme of the dirfile. Like the endianness flags, the choice of encoding here is ignored if the encoding is specified in the dirfile itself, unless <b>GD_FORCE_ENCODED</b> is also specified. If none of these symbols is present, <b>GD_AUTO_ENCODED</b> is assumed, unless the <b>gd_cbopen</b>() call results in creation or truncation of the dirfile. In that case, <b>GD_UNENCODED</b> is assumed. See <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5) for details on dirfile encoding schemes.</p>
<dl> 
<dt><b>GD_AUTO_ENCODED</b></dt> 
<dd>Specifies that the encoding type is not known in advance, but should be detected by the GetData library. Detection is accomplished by searching for raw data files with extensions appropriate to the encoding scheme. This method will notably fail if the the library is called via <b><a href="/docs/linux/man/3-putdata/">putdata</a></b>(3) to create a previously non-existent raw field unless a read is first successfully performed on the dirfile. Once the library has determined the encoding scheme for the first time, it remembers it for subsequent calls.</dd> 
<dt><b>GD_BZIP2_ENCODED</b></dt> 
<dd>Specifies that raw data files are compressed using the Burrows-Wheeler block sorting text compression algorithm and Huffman coding, as implemented in the bzip2 format.</dd> 
<dt><b>GD_FLAC_ENCODED</b></dt> 
<dd>Specifies that raw data files are compressed using the Free Lossless Audio Coded (FLAC).</dd> 
<dt><b>GD_GZIP_ENCODED</b></dt> 
<dd>Specifies that raw data files are compressed using Lempel-Ziv coding (LZ77) as implemented in the gzip format.</dd> 
<dt><b>GD_LZMA_ENCODED</b></dt> 
<dd>Specifies that raw data files are compressed using the Lempel-Ziv Markov Chain Algorithm (LZMA) as implemented in the xz container format.</dd> 
<dt><b>GD_SLIM_ENCODED</b></dt> 
<dd>Specifies that raw data files are compressed using the slimlib library.</dd> 
<dt><b>GD_SIE_ENCODED</b></dt> 
<dd>Specified that raw data files are sample-index encoded, similar to run-length encoding, suitable for data that change rarely.</dd> 
<dt><b>GD_TEXT_ENCODED</b></dt> 
<dd>Specifies that raw data files are encoded as text files containing one data sample per line.</dd> 
<dt><b>GD_UNENCODED</b></dt> 
<dd>Specifies that raw data files are not encoded, but written as simply binary data to disk.</dd> 
<dt><b>GD_ZZIP_ENCODED</b></dt> 
<dd>Specifies that raw data files are compressed using the DEFLATE algorithm. All raw data files for a given fragment are collected together and stored in a PKZIP archive called raw.zip.</dd> 
<dt><b>GD_ZZSLIM_ENCODED</b></dt> 
<dd>Specifies that raw data files are compressed using a combinations of compression schemes: first files are slim-compressed, as with the <b>GD_SLIM_ENCODED</b> scheme, and then they are collected together and compressed (again) into a PKZIP archive called raw.zip, as in the <b>GD_ZZIP_ENCODED</b> scheme.  </dd>
</dl> <h3>Standards Compliance</h3>
<p>The latest Dirfile Standards Version which this release of GetData understands is provided in the preprocessor macro <b>GD_DIRFILE_STANDARDS_VERSION</b> defined in getdata.h. GetData is able to open and parse any dirfile which conforms to this Standards Version, or to any earlier Version. The <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5) manual page lists the changes between Standards Versions.</p>
<p>The GetData parser can operate in two modes: a <i>permissive</i> mode, in which much non-Standards-compliant syntax is allowed, and a <i>pedantic</i> mode, in which the parser adheres strictly to the Standards. The mode made change during the parsing of a dirfile. If <b>GD_PEDANTIC</b> is passed to <b>gd_cbopen</b>(), the parser will start parsing the format specification in <i>pedantic</i> mode, otherwise it will start in <i>permissive</i> mode.</p>
<p><i>Permissive</i> mode is provided primarily to allow GetData to be used on dirfiles which conform to no single Standard, but which were accepted by the GetData parser in previous versions. It is notably lax regarding reserved field names, and field name characters, the mixing of old and new data type specifiers, and generally ignores the presence of <b>/VERSION</b> directives. In read-write mode, <i>permissive</i> mode should be used with caution, as it can cause unintentional corruption of dirfile metadata on write, if the heuristics in the parser incorrectly guessed the intention of non-compliant syntax. In <i>permissive</i> mode, actual syntax errors are still reported as such.</p>
<p>In <i>pedantic</i> mode, the parser conforms to one specific Standards Version. This target version may change any number of times in the course of scanning a single format specification. If invoked using the <b>GD_PEDANTIC</b> flag, the parser will start in <i>pedantic</i> mode with a target version equal to <b>GD_DIRFILE_STANDARDS_VERSION</b>. Whenever a <b>/VERSION</b> directive is encountered in the format specification, the target version is changed to the Standards Version specified. When encountering a <b>/VERSION</b> directive in <i>permissive</i> mode, the parser will switch to <i>pedantic</i> mode, unless the <b>GD_PERMISSIVE</b> flag was passed to <b>gd_cbopen</b>(), in which case no mode switch will take place.</p>
<p>Independent of the mode of the parser when parsing the format specification, GetData will calculate a list of Standards Versions to which the parsed metadata conform to. The <b>gd_dirfile_standards</b>(3) function can provide this information, and also specify the desired Standards Version for writing format metadata back to disk.</p>
 <h3>The Callback Function</h3>
<p>The caller-supplied <i>sehandler</i> function is called whenever the format specification parser encounters a syntax error (<i>i.e.</i> whenever it would return the <b>GD_E_FORMAT</b> error). This callback may be used to correct the error, or to tell the parser how to recover from it.</p>
<p>This function should take two pointers as arguments, and return an <b>int</b>:</p> <p><b>int </b><i>sehandler</i><b>(gd_parser_data_t *</b><i>pdata</i><b>, void *</b><i>extra</i><b>);</b></p> <p>The <i>extra</i> parameter is the pointer supplied to <b>gd_cbopen</b>(), passed verbatim to this function. It can be used to pass caller data to the callback. GetData does not inspect this pointer, not even to check its validity. If the caller needs to pass no data to the callback, it may be NULL.</p>
<p>The <b>gd_parser_data_t</b> type is a structure with at least the following members:</p>

<pre>typedef struct {
  const DIRFILE* dirfile;
  int suberror;
  int linenum;
  const char* filename;
  char* line;
  size_t buflen;
  ...
} gd_parser_data_t;</pre><p>The <i>pdata</i><b>-&gt;</b><i>dirfile</i> member will be a pointer to a DIRFILE object suitable only for passing to <b>gd_error_string</b>(). Notably, the caller should not assume this pointer will be the same as the pointer eventually returned by <b>gd_cbopen</b>(), nor that it will be valid after the callback function returns.</p>
<p>The <i>pdata</i><b>-&gt;</b><i>suberror</i> parameter will be one of the following symbols indicating the type of syntax error encountered:</p>
<dl> 
<dt><b>GD_E_FORMAT_ALIAS</b></dt> 
<dd>The parent specified for a meta field was an alias.</dd> 
<dt><b>GD_E_FORMAT_BAD_LINE</b></dt> 
<dd>The line was indecipherable. Typically this means that the line contained neither a reserved word, nor a field type.</dd> 
<dt><b>GD_E_FORMAT_BAD_NAME</b></dt> 
<dd>The specified field name was invalid.</dd> 
<dt><b>GD_E_FORMAT_BAD_SPF</b></dt> 
<dd>The samples-per-frame of a RAW field was out-of-range.</dd> 
<dt><b>GD_E_FORMAT_BAD_TYPE</b></dt> 
<dd>The data type of a RAW field was unrecognised.</dd> 
<dt><b>GD_E_FORMAT_BITNUM</b></dt> 
<dd>The first bit of a BIT field was out-of-range.</dd> 
<dt><b>GD_E_FORMAT_BITSIZE</b></dt> 
<dd>The last bit of a BIT field was out-of-range.</dd> 
<dt><b>GD_E_FORMAT_CHARACTER</b></dt> 
<dd>An invalid character was found in the line, or a character escape sequence was malformed.</dd> 
<dt><b>GD_E_FORMAT_DUPLICATE</b></dt> 
<dd>The specified field name already exists.</dd> 
<dt><b>GD_E_FORMAT_ENDIAN</b></dt> 
<dd>The byte sex specified by an <b>/ENDIAN</b> directive was unrecognised.</dd> 
<dt><b>GD_E_FORMAT_LITERAL</b></dt> 
<dd>An unexpected character was encountered in a complex literal.</dd> 
<dt><b>GD_E_FORMAT_LOCATION</b></dt> 
<dd>The parent of a metafield was defined in another fragment.</dd> 
<dt><b>GD_E_FORMAT_META_META</b></dt> 
<dd>An attempt was made to use a metafield as the parent to a new metafield.</dd> 
<dt><b>GD_E_FORMAT_METARAW</b></dt> 
<dd>An attempt was made to add a RAW metafield.</dd> 
<dt><b>GD_E_FORMAT_MPLEXVAL</b></dt> 
<dd>A MPLEX specification has a negative period.</dd> 
<dt><b>GD_E_FORMAT_N_FIELDS</b></dt> 
<dd>The number of fields of a LINCOM field was out-of-range.</dd> 
<dt><b>GD_E_FORMAT_N_TOK</b></dt> 
<dd>An insufficient number of tokens was found on the line.</dd> 
<dt><b>GD_E_FORMAT_NO_FIELD</b></dt> 
<dd>The parent of a metafield was not found.</dd> 
<dt><b>GD_E_FORMAT_NUMBITS</b></dt> 
<dd>The number of bits of a BIT field was out-of-range.</dd> 
<dt><b>GD_E_FORMAT_PROTECT</b></dt> 
<dd>The protection level specified by a <b>/PROTECT</b> directive was unrecognised.</dd> 
<dt><b>GD_E_FORMAT_RES_NAME</b></dt> 
<dd>A field was specified with the reserved name <i>INDEX</i> (or with the reserved name <i>FILEFRAM</i> in a dirfile conforming to Standards Version 5 or earlier).</dd> 
<dt><b>GD_E_FORMAT_UNTERM</b></dt> 
<dd>The last token of the line was unterminated.</dd> 
<dt><b>GD_E_FORMAT_WINDOP</b></dt> 
<dd>The operation in a WINDOW field was not recognised.</dd>
</dl>
<p><i>pdata</i><b>-&gt;</b><i>filename</i> and <i>pdata</i><b>-&gt;</b><i>linenum</i> members contains the pathname of the fragment and line number where the syntax error was encountered. The first line in a fragment is line one.</p>
<p>The <i>pdata</i><b>-&gt;</b><i>line</i> member contains a copy of the line containing the syntax error. This line may be freely modified by the callback function. It will then be reparsed if the callback function returns the symbol <b>GD_SYNTAX_RESCAN</b> (see below). The size of the memory buffer, which may be greater than the length of the actual string, is provided in <i>pdata</i><b>-&gt;</b><i>buflen,</i> and space is available for at least <b>GD_MAX_LINE_LENGTH</b> bytes.</p>
<p>If the callback function returns <b>GD_SYNTAX_RESCAN</b>, then a different buffer, which may be larger, may be used to hold the new string, by assigning a pointer to the new buffer to <i>pdata</i><b>-&gt;</b><i>line.</i> This buffer will be deallocated by the library using the <i>free</i> function specified through <b>gd_alloc_funcs</b>(3), or else <b><a href="/docs/linux/man/3-free/">free</a></b>(3) by default. Do not deallocate the original buffer passed to the callback through <i>pdata</i><b>-&gt;</b><i>line:</i> it, too, will be deallocated by the library.</p>
<p>The callback function should return one of the following symbols, which tells the parser how to subsequently handle the error:</p>
<dl> 
<dt><b>GD_SYNTAX_ABORT</b></dt> 
<dd>The parser should immediately abort parsing the format specification and fail with the error <b>GD_E_FORMAT</b>. This is the default behaviour, if no callback function is provided (or if the parser is invoked by calling <b>gd_open</b>()).</dd> 
<dt><b>GD_SYNTAX_CONTINUE</b></dt> 
<dd>The parser should continue parsing the format specification. However, once parsing has finished, the parser will fail with the error <b>GD_E_FORMAT</b>, even if no further syntax errors are encountered. This behaviour may be used by the caller to identify all lines containing syntax errors in the format specification, instead of just the first one.</dd> 
<dt><b>GD_SYNTAX_IGNORE</b></dt> 
<dd>The parser should ignore the line containing the syntax error completely, and carry on parsing the format specification. If no further errors are encountered, the dirfile will be successfully opened.</dd> 
<dt><b>GD_SYNTAX_RESCAN</b></dt> 
<dd>The parser should rescan the <i>line</i> argument, which replaces the line which originally contained the syntax error. The line is assumed to have been corrected by the callback function. If the line still contains a syntax error, the callback function will be called again. <p>Note: the line is not corrected on disk; however, the caller may subsequently correct the fragment on disk by calling <b>gd_rewrite_fragment</b>(3).</p> </dd>
</dl>
<p>The callback function handles only syntax errors. The parser may still abort early, if a different kind of library error is encountered. Furthermore, although a line may contain more than one syntax error, the parser will only ever report one syntax error per line, even if the callback function returns <b>GD_SYNTAX_CONTINUE</b>.</p>
 <h2>RETURN VALUE</h2>
<p>A call to <b>gd_cbopen</b>() or <b>gd_open</b>() always returns a pointer to a newly allocated DIRFILE object, except in instances when it is unable to allocate memory for the DIRFILE object itself, in which case it will return NULL. The DIRFILE object is an opaque structure containing the parsed dirfile metadata.</p>
<p>If an error occurred, these functions will store a negative-valued error code in the returned DIRFILE, which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The library was asked to truncate a dirfile opened read-only (i.e. <b>GD_TRUNC</b> was specified in <i>flags</i> along with <b>GD_RDONLY</b>).</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_REFERENCE</b></dt> 
<dd>The reference field specified by a <b>/REFERENCE</b> directive in the format specification (see <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)) was not found, or was not a <b>RAW</b> field.</dd> 
<dt><b>GD_E_CALLBACK</b></dt> 
<dd>The registered callback function, <i>sehandler</i>, returned an unrecognised response.</dd> 
<dt><b>GD_E_CREAT</b></dt> 
<dd>The library was unable to create the dirfile.</dd> 
<dt><b>GD_E_EXISTS</b></dt> 
<dd>The dirfile already exists and both <b>GD_CREAT</b> and <b>GD_EXCL</b> were specified.</dd> 
<dt><b>GD_E_FORMAT</b></dt> 
<dd>A syntax error occurred in the format specification. See also <b>The Callback Function</b> section above.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>The dirfile format file, or another file that it includes, could not be read, or <i>dirfilename</i> does not specify a valid dirfile.</dd> 
<dt><b>GD_E_LINE_TOO_LONG</b></dt> 
<dd>The parser encountered a line in the format specification longer than it was able to deal with. Lines are limited by the storage size of <b>ssize_t</b>. On 32-bit systems, this limits format specification lines to 2**31 bytes. The limit is larger on 64-bit systems.</dd>
</dl>
<p>A DIRFILE which is returned from a failed open is flagged as invalid, meaning most functions it is passed to will faill with the error <b>GD_E_BAD_DIRFILE</b>. A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
<p>When no longer needed, the caller should de-allocate any returned DIRFILE object by calling <b>gd_close</b>(3), or <b>gd_discard</b>(3), even if the open failed.</p>
 <h2>BUGS</h2>
<p>When working with dirfiles conforming to Standards Versions 4 and earlier (before the introduction of the <b>/ENDIAN</b> directive), GetData assumes the dirfile has native byte sex, even though, officially, these early Standards stipulated data to be little-endian. This is necessary since, in the absence of an explicit <b>/VERSION</b> directive, it is often impossible to determine the intended Standards Version of a dirfile, and the current behaviour is to assume native byte sex for modern dirfiles lacking <b>/ENDIAN</b>. To read an old, little-ended dirfile on a big-ended platform, an <b>/ENDIAN</b> directive should be added to the format specification, or else <b>GD_LITTLE_ENDIAN</b> should be specified by the caller.</p>
<p>GetData's parser assumes it is running on an ASCII-compatible platform. Format specification parsing will fail gloriously on an EBCDIC platform.</p>
 <h2>HISTORY</h2>
<p>The <b>dirfile_open</b>() function appeared in GetData-0.3.0. The only supported flags were <b>GD_BIG_ENDIAN</b>, <b>GD_CREAT</b>, <b>GD_EXCL</b>, <b>GD_FORCE_ENDIAN</b>, <b>GD_LITTLE_ENDIAN</b>, <b>GD_PEDANTIC</b>, <b>GD_RDONLY</b>, <b>GD_RDWR</b>, and <b>GD_TRUNC</b>.</p>
<p>The <b>GD_AUTO_ENCODED</b>, <b>GD_FORCE_ENCODING</b>, <b>GD_SLIM_ENCODED</b>, <b>GD_TEXT_ENCODED</b>, <b>GD_UNECODED</b>, and <b>GD_VERBOSE</b> flags appeared in GetData-0.4.0.</p>
<p>The <b>dirfile_cbopen</b>() function and the <b>GD_BZIP2_ENCODED</b>, <b>GD_GZIP_ENCODED</b>, and <b>GD_IGNORE_DUPS</b> flags appeared in GetData-0.5.0.</p>
<p>The <b>GD_PRETTY_PRINT</b> and <b>GD_LZMA_ENCODED</b> flags appeared in GetData-0.6.0.</p>
<p>In GetData-0.7.0 these functions were renamed to <b>gd_open</b>() and <b>gd_cbopen</b>(). The <b>GD_ARM_ENDIAN</b>, <b>GD_NOT_ARM_ENDIAN</b>, and <b>GD_PERMISSIVE</b> flags also appeared in this release.</p>
<p>The <b>GD_SIE_ENCODED</b>, <b>GD_TRUNCSUB</b>, <b>GD_ZZIP_ENCODED</b>, and <b>GD_ZZSLIM_ENCODED</b> flags appeared in GetData-0.8.0.</p>
<p>The <b>GD_FLAC_ENCODED</b> flag appeared in GetData-0.9.0.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_alloc_funcs</b>(3), <b>gd_close</b>(3), <b>gd_dirfile_standards</b>(3), <b>gd_discard</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_flags</b>(3), <b>gd_getdata</b>(3), <b>gd_include</b>(3), <b>gd_parser_callback</b>(3), <b>gd_verbose_prefix</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
