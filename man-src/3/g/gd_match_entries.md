---
title: "gd_match_entries(3)"
name: "gd_match_entries"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_match_entries/"
description: "gd_match_entries – search the entry list of a Dirfile"
---

<p>gd_match_entries – search the entry list of a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
unsigned int gd_match_entries(DIRFILE *dirfile, const char *regex, int fragment, int type, unsigned int flags, const char ***entries);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_match_entries</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and all the fields satisfying the provided criteria. If <i>entries</i> is not NULL, a list of matched entries will be returned in <b>*</b><i>entries.</i></p>
<p>The match criteria are:</p>

<ul> <li>If <i>regex</i> is non-NULL, it is a regular expression to match against the entry names. Various regular expression grammars (or none) may be supported by the library. See the <b>REGULAR EXPRESSIONS</b> section below for details.</li> <li>If the <i>fragment</i> argument is <b>GD_ALL_FRAGMENTS</b>, entries defined in all fragments are matched. Otherwise only entries specified in the fragment indexed by <i>fragment</i> are matched.</li> <li>The <i>type</i> argument should be one of the following symbols indicating an explicit entry type to match:</li>
</ul> <dl> 
 
<dd><b>GD_BIT_ENTRY</b>, <b>GD_CARRAY_ENTRY</b>, <b>GD_CONST_ENTRY</b>, <b>GD_DIVIDE_ENTRY</b>, <b>GD_INDEX_ENTRY</b>, <b>GD_INDIR_ENTRY</b>, <b>GD_LINCOM_ENTRY</b>, <b>GD_LINTERP_ENTRY</b>, <b>GD_MPLEX_ENTRY</b>, <b>GD_MULTIPLY_ENTRY</b>, <b>GD_PHASE_ENTRY</b>, <b>GD_POLYNOM_ENTRY</b>, <b>GD_RAW_ENTRY</b>, <b>GD_RECIP_ENTRY</b>, <b>GD_SARRAY_ENTRY</b>, <b>GD_SBIT_ENTRY</b>, <b>GD_SINDIR_ENTRY</b>, <b>GD_STRING_ENTRY</b>, <b>GD_WINDOW_ENTRY</b>.</dd>
</dl>
<p>(<b>GD_INDEX_ENTRY</b> is a special field type for the implicit <i>INDEX</i> field) or else one of the following special symbols:</p>
<dl> 
<dt><b>GD_ALL_ENTRIES (=<b>0</b>)</b></dt> 
<dd>Match entries of all types.</dd> 
<dt><b>GD_ALIAS_ENTRIES</b></dt> 
<dd>Match only aliases. This is the only way to match aliases which do not point to valid field codes.</dd> 
<dt><b>GD_SCALAR_ENTRIES</b></dt> 
<dd>Match only scalar field types (<b>CONST</b>, <b>CARRAY</b>, <b>SARRAY</b>, <b>STRING</b>).</dd> 
<dt><b>GD_VECTOR_ENTRIES</b></dt> 
<dd>Match only numeric-valued vector field types (all field types except <b>SINDIR</b> and the scalar field types listed above).</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The <i>flags</i> argument should be zero or more of the following flags, bitwise or'd together:</dd>
</dl> <dl> 
<dt><b>GD_ENTRIES_HIDDEN</b></dt> 
<dd>Match hidden entries (see <b>gd_hidden</b>(3)): normally hidden entries are ignored;</dd> 
<dt><b>GD_ENTRIES_NOALIAS</b></dt> 
<dd>Don't match aliases: normally aliases are matched as if they had the entry type of their target.</dd>
</dl>
<p>If <i>regex</i> is non-NULL, these flags may further be bitwise-or'd with the following flags which affect the interpretation of the supplied regular expression:</p>
<dl> 
 
<dd><b>GD_REGEX_PCRE</b>, <b>GD_REGEX_EXTENDED</b>, <b>GD_REGEX_ICASE</b>, <b>GD_REGEX_CASELESS</b>, <b>GD_REGEX_JAVASCRIPT</b>, <b>GD_REGEX_UNICODE</b></dd>
</dl>
<p>See the <b>REGULAR EXPRESSIONS</b> section below for details. If <i>regex</i> is NULL, these additional regular-expression-specific flags are ignored.</p>  <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_match_entries</b>() returns the number of entries successfully matched. In this case, if <i>entries</i> is non-NULL, this function sets <b>*</b><i>entries</i> to a pointer to a list of the matching entry names. This list is terminated by a NULL pointer. Memory for the list, and for the strings it contains, is managed by GetData. None of the returned pointers should be free'd by the caller. The pointers returned are only valid until this function is called again, and the associated memory will be deallocated when <i>dirfile</i> is closed (see <b>gd_close</b>(3)).</p>
<p>If no entries match, but no error occurs, zero is returned. In this case, if <i>entries</i> is non-NULL, <b>*</b><i>entries</i> is still set to a non-NULL pointer, which points to a list containing only the terminating NULL.</p>
<p>On error, this function also returns zero. If <i>entries</i> is non-NULL, <b>*</b><i>entries</i> is set to NULL in this case (which can be used to distinguish this case from the zero-match case). This function furthermore stores a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ARGUMENT</b></dt> 
<dd>There was an error in the supplied regular expression. See the <b>REGULAR EXPRESSION</b> section below for details.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The supplied parent field code was not found, or referred to a metafield itself.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_ENTRY</b></dt> 
<dd>The <i>type</i> parameter supplied was not one of the symbols listed above.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>The <i>regex</i> parameter was non-NULL, but the library lacked support for the specified regular expression grammar. See the <b>REGULAR EXPRESSION</b> section below for details.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>REGULAR EXPRESSIONS</h2>
<p>Regular expression support in GetData is provided by external libraries and is optional. Whether a particular regular expression library is supported by GetData is determined when the library is built. Preprocessor symbols are present in getdata.h to provide compile-time support to programs building against GetData indicating what support the GetData library was built with.</p>
<p>GetData supports the following regular expression libraries:</p>
<ul> <li>The POSIX.2 regular expression library, which provides support for both basic and extended POSIX regular expressions. See <a href="/docs/linux/man/7-regex/">regex</a>(7) for details. The POSIX regular expression library is derived from Henry Spencer's original regex package found in BSD. If GetData lacks support for POSIX regular expressions, the symbol <b>GD_NO_REGEX</b> will be defined in getdata.h.</li> <li>Perl-compatible Regular Expressions (PCRE), which provides a modern, full-featured regular expression grammar. See <a href="/docs/linux/man/3-pcre/">pcre</a>(3) for details. If GetData lacks support for PCREs, the symbol <b>GD_NO_PCRE</b> will be defined in getdata.h.</li>
</ul>
<p>Support for one, both, or neither library may be enabled in the GetData library when it is built.</p>
<p>When calling <b>gd_match_entries</b>(), the choice of regular expression grammar to use is controlled by bitwise-or'ing <i>flags</i> with zero or more of the following symbols:</p>
<dl> 
<dt><b>GD_REGEX_PCRE</b></dt> 
<dd>Use the Perl-compatible Regular Expression (PCRE) library for regular expression matching. Without this flag, the POSIX regex library is used.</dd>
</dl>
<p><b>GD_REGEX_CASELESS</b></p>
<dl> 
<dt><b>GD_REGEX_ICASE</b></dt> 
<dd>Perform case-insensitive matching. These two symbols are synonyms. This is equivalent to the <b>REG_ICASE</b> flag in <b><a href="/docs/linux/man/3-regex/">regex</a></b>(3) and the <b>PCRE_CASELESS</b> flag in <b><a href="/docs/linux/man/3-pcreapi/">pcreapi</a></b>(3).</dd>
</dl>
<p>The following flags are only supported when using the PCRE library (i.e., when <b>GD_REGEX_PCRE</b> is also specified):</p>
<dl> 
<dt><b>GD_REGEX_JAVASCRIPT</b></dt> 
<dd>Enable Javascript compatibility mode in the PCRE library. This results in a regular expression grammar that mimics more closely Javascript's regular expressions than Perl's. See the <b>PCRE_JAVASCRIPT_COMPAT</b> flag in <b><a href="/docs/linux/man/3-pcreapi/">pcreapi</a></b>(3) for details.</dd> 
<dt><b>GD_REGEX_UNICODE</b></dt> 
<dd>Interpret the supplied regex, as well as the Dirfile's entry names, as UTF-8 sequences. Without this flag, they are all assumed to be ASCII sequences. When this flag is specified, the flags <b>PCRE_UTF8</b> and <b>BPCRE_BSR_UNICODE</b> are passed to the PCRE library. Without it, the flags <b>PCRE_BSR_ANYCRLF</b> is used instead. See <b><a href="/docs/linux/man/3-pcreapi/">pcreapi</a></b>(3) for details.</dd>
</dl>
<p>In addition to the above, the flags <b>PCRE_DOLLAR_ENDONLY</b> and <b>PCRE_DOTALL</b> are always passed to the PCRE library. Note, however, that the PCRE grammar also permits overriding most of these flags by specifying different options in the regex pattern itself.</p>
<p>GetData does not return captured substrings to the caller, nor does it support PCRE callouts.</p>
<p>If the caller attempts to use a regular expression library for which support has not been built into GetData, <b>GD_E_UNSUPPORTED</b> will be returned. It is always possible for the caller avoid this error at runtime by checking for <b>GD_NO_REGEX</b> or <b>GD_NO_PCRE</b> at compile time.</p>
<p>Errors returned by the regular expression compiler itself will be reported to the caller with <b>GD_E_ARGUMENT</b>.</p>
 <h2>HISTORY</h2>
<p>The <b>gd_match_entries</b>() function appeared in GetData-0.10.0.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_entry_list</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_hidden</b>(3), <b>gd_match_entries</b>(3), <b>gd_nentries</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>
