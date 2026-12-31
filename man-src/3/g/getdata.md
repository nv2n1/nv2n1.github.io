---

title: "getdata(3)"
name: "getdata"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdata/"
description: "GetData – Perl bindings to the GetData library for Dirfile access"
---

<p>GetData – Perl bindings to the GetData library for Dirfile access</p> <h2>SYNOPSIS</h2>
<pre><code>  use GetData;
  my $DIRFILE = GetData::open("./dirfile/", $GetData::RDONLY);
  # the following calls are equivalent
  my $data = GetData::getdata($DIRFILE, "field", 5, 0, 1,
                              $GetData::UINT8);
  my $data = $DIRFILE-&gt;getdata("field", 5, 0, 1, $GetData::UINT8);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides simple, lightweight bindings from Perl to the C GetData library. It provides a simple mapping between public C functions and Perl methods. All C functions and constants are replicated in the GetData package. These methods have the same name as their C counterparts, excluding the C namespace prefix `gd_' (or `GD_', for C preprocessor constants).</p>
<p>The dirfile lvalue returned by GetData::open is a simplistic object. Any GetData method which takes a dirfile as a parameter, may instead be called as method of the dirfile object itself. (See the synopsis above for an example.) Dirfile metadata entries (which are C structs of type gd_entry_t) are represented as simple hashes.</p>
<p>By default, GetData does not export any symbols. All symbols in the GetData package may be exported with:</p>

<pre>  use GetData &quot;all&quot;;
</pre>
<p>but this is discouraged, as it will overwrite useful things like &amp;CORE::open.</p>
<p>Throughout the module, complex data are generally represented as &quot;Math::Complex&quot; objects, but may be simplified to ordinary floating point numbers if the imaginary part is zero.</p> <h2>CONSTANTS</h2>
<p>The module defines a large number of symbolic constants used by the API which mirror the constants defined in the C API. The &quot;constants&quot; tag may be used to export just the constants from the module, if desired. Some genericly useful sets of constants are discussed below. Other constants are discussed in the method descriptions where they are used.</p> <h3>Data Types</h3>
<p>GetData knows the following data types:</p>
<dl> 
<dt>$GetData::NULL</dt> 
<dd>the null data type, which returns no data.</dd> 
<dt>$GetData::UINT8</dt> 
<dd>unsigned 8-bit integer</dd> 
<dt>$GetData::INT8</dt> 
<dd>signed (two's complement) 8-bit integer</dd> 
<dt>$GetData::UINT16</dt> 
<dd>unsigned 16-bit integer</dd> 
<dt>$GetData::INT16</dt> 
<dd>signed (two's complement) 16-bit integer</dd> 
<dt>$GetData::UINT32</dt> 
<dd>unsigned 32-bit integer</dd> 
<dt>$GetData::INT32</dt> 
<dd>signed (two's complement) 32-bit integer</dd> 
<dt>$GetData::UINT64</dt> 
<dd>unsigned 64-bit integer</dd> 
<dt>$GetData::INT64</dt> 
<dd>signed (two's complement) 64-bit integer</dd> 
<dt>$GetData::FLOAT32</dt> 
<dd>IEEE-754 standard 32-bit single precision floating point number</dd> 
<dt>$GetData::FLOAT64</dt> 
<dd>IEEE-754 standard 64-bit double precision floating point number</dd> 
<dt>$GetData::COMPLEX64</dt> 
<dd>FORTRAN and C99 conformant 64-bit single precision floating point complex number</dd> 
<dt>$GetData::COMPLEX128</dt> 
<dd>FORTRAN and C99 conformant 128-bit double precision floating point complex number</dd>
</dl> <h3>Encoding Types</h3>
<p>The following encoding types are known by GetData:</p>

<p>$GetData::BZIP2_ENCODED, $GetData::FLAC_ENCODED, $GetData::GZIP_ENCODED, $GetData::LZMA_ENCODED, $GetData::SIE_ENCODED, $GetData::SLIM_ENCODED, $GetData::TEXT_ENCODED, $GetData::ZZIP_ENCODED, $GetData::ZZSLIM_ENCODED, $GetData::UNENCODED.</p>
<p>Details of these encoding types are given in the <b><a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a></b>(5) manual page.</p> <h3>Entry Types</h3>
<p>The following symbols are used to indicate entry types:</p>

<p>$GetData::NO_ENTRY, $GetData::BIT_ENTRY, $GetData::CARRAY_ENTRY, $GetData::CONST_ENTRY, $GetData::DIVIDE_ENTRY, $GetData::INDEX_ENTRY, $GetData::LINCOM_ENTRY, $GetData::LINTERP_ENTRY, $GetData::MPLEX_ENTRY, $GetData::MULTIPLY_ENTRY, $GetData::PHASE_ENTRY, $GetData::POLYNOM_ENTRY, $GetData::RAW_ENTRY, $GetData::RECIP_ENTRY, $GetData::SBIT_ENTRY, $GetData::STRING_ENTRY, $GetData::WINDOW_ENTRY</p>
<p>Of these, $GetData::NO_ENTRY is used to flag invalid entry types and $GetData::INDEX_ENTRY is used only for the implicit <b>INDEX</b> field. See <b>gd_entry</b>(3) and <b><a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a></b>(5) for details of the other entry types.</p> <h3>WINDOW Operators</h3>
<p>The following symbols are used to indicate WINDOW operators:</p>

<p>$GetData::WINDOP_EQ, $GetData::WINDOP_GE, $GetData::WINDOP_GT, $GetData::WINDOP_LE, $GetData::WINDOP_LT, $GetData::WINDOP_NE, $GetData::WINDOP_CLR, $GetData::WINDOP_SET.</p> <h2>INPUT DATA</h2>
<p>Functions which take sets of data as input (add_carray, madd_carray, put_carray, put_carray_slice, and putdata) accept data in a number of ways. The arguments specifying the data always appear at the end of the argument list. They are represented as &quot;{DATA...}&quot; in the method descriptions below. Input data arguments are parsed as follows.</p>
<dl> 
<dt>1.</dt> 
<dd>If the first data argument is undef, then it is ignored and all subsequent arguments are taken as data:  <pre>    $dirfile-&gt;putdata(&quot;field_code&quot;, $first_frame, $first_sample,
                      undef, @data)
    </pre> <p>or</p>  <pre>    $dirfile-&gt;putdata(&quot;field_code&quot;, $first_frame, $first_sample,
                      undef, $data[0], $data[1], $data[2], ...)
    </pre> </dd> 
<dt>2.</dt> 
<dd>Otherwise, if the first data argument is a reference to an array, the array is taken as data (and any further arguments are ignored):  <pre>    $dirfile-&gt;putdata(&quot;field_code&quot;, $first_frame, $first_sample,
                      \@data)
    </pre> </dd> 
<dt>3.</dt> 
<dd>Otherwise, if only two arguments make up the data argument list, and the second is a reference to an array, the first is taken as a type code specifing the conversion type, and the second is taken as the data:  <pre>    $dirfile-&gt;putdata(&quot;field_code&quot;, $first_frame, $first_sample,
                      $GetData::UINT8, \@data)
    </pre> </dd> 
<dt>4.</dt> 
<dd>Otherwise, if only two arguments make up the data argument list, and the second is not a reference to an array, the first is, again, taken as a type code, and the second is assumed to be a packed string containing the data in a format appropriate for the type code specified:  <pre>    $packed_data = pack(&quot;C&quot;, @data)
    $dirfile-&gt;putdata(&quot;field_code&quot;, $first_frame, $first_sample,
                      $GetData::UINT8, $packed_data)
    </pre> </dd> 
<dt>5.</dt> 
<dd>Otherwise, finally, the data argument list elements are simply taken as data themselves:  <pre>    $dirfile-&gt;putdata(&quot;field_code&quot;, $first_frame, $first_sample,
                      @data)
    </pre> <p>or</p>  <pre>    $dirfile-&gt;putdata(&quot;field_code&quot;, $first_frame, $first_sample,
                      $data[0], $data[1], $data[2], ...)
    </pre> </dd>
</dl>
<p>GetData internally converts the Perl data into a format readable by the C API. In cases 3 and 4 above, the type the data is converted into is specified explicitly in the call. In the other cases, GetData must guess an appropriate C type into which to convert the data. It does so by looking at the first data value:</p>
<ul> <li>if the value is a &quot;Math::Complex&quot; object, the data are converted to double precision complex data (&quot;COMPLEX128&quot;)</li> <li>if the value is an integer, the data are converted to a 64-bit signed integer (&quot;INT64&quot;)</li> <li>otherwise, the data are converted to a double precision float (&quot;FLOAT64&quot;).</li>
</ul>
<p>Of the above methods, the first is only necessary when the data array has only two elements, and so would be mistaken for method four if specified without the initial undef. Furthermore, the fourth method is typically the most efficient, since the packed data scalar can often be used as the input to the C API without need for type conversion.</p> <h2>ENTRY HASHES</h2>
<p>The replacement for the &quot;gd_entry_t&quot; object of the C API is a simple hash. The key names are the same as the names of the &quot;gd_entry_t&quot; members. (See <b>gd_entry</b>(3) for details).</p>
<p>In entry hashes returned by GetData, only those keys appropriate for the entry type specified will be present. Entry hashes passed to GetData from the caller may have other keys than those required by the entry type. They will be ignored.</p>
<p>The value associated with the &quot;field_type&quot; key will be one of the symbols listed under &quot;Entry Types&quot; above. For entry types which have (potentially) more than one input field (DIVIDE, LINCOM, MPLEX, MULTIPLY, WINDOW), the value associated with the &quot;in_fields&quot; key will be a list of strings, regardless of how many elements it has; other entry types which provide &quot;in_fields&quot; will be a scalar, even though the key name is still plural.</p>
<p>Elements of the &quot;scalar&quot; array which are undef indicate literal parameters (equivalent to &quot;NULL&quot; in the &quot;gd_entry_t&quot;'s &quot;scalar&quot; member). Similarly, undef is used in &quot;scalar_ind&quot; where the C API uses -1, to indicate CONST fields, instead of CARRAYs.</p> <h2>NON-MEMBER FUNCTIONS</h2>
<dl> 
<dt>encoding_support ($ENCODING)</dt> 
<dd>Returns $GetData::RDWR if the library can both read and write the specified encoding, $GetData::RDONLY if it can only read, or -1 otherwise. $ENCODING should be one of the encoding symbols listed above in the &quot;Encoding Types&quot; section.</dd>
</dl> <h2>DIRFILE CREATION METHODS</h2>
<dl> 
<dt>open ($DIRFILENAME, $FLAGS, $SEHANDLER=undef, $EXTRA=undef)</dt> 
<dd>Create or open a Dirfile database called $DIRFILENAME. $FLAGS should be either $GetData::RDONLY (for read-only access) or $GetData::RDWR (for read-write access), optionally bitwise or'd with any of the following flags:</dd>
</dl> 
<p>$GetData::ARM_ENDIAN, $GetData::BIG_ENDIAN, $GetData::CREAT, $GetData::EXCL, $GetData::FORCE_ENCODING, $GetData::FORCE_ENDIAN, $GetData::IGNORE_DUPS, $GetData::IGNORE_REFS, $GetData::LITTLE_ENDIAN, $GetData::NOT_ARM_ENDIAN, $GetData::PEDANTIC, $GetData::PERMISSIVE, $GetData::PRETTY_PRINT, $GetData::TRUNC, $GetData::TRUNCSUB, $GetData::VERBOSE,</p> <p>and at most one of the encoding symbols listed above in the &quot;Encoding Types&quot; section or else $GetData::AUTO_ENCODED indicating that GetData should attempt to automatically determine the encoding. The meaning of the dirfile flags may be found in the <b>gd_cbopen</b>(3) manual page.</p>
<p>$SEHANDLER is a Perl callback function which will be executed whenever a syntax error is encountered. It may be undef, if no callback is desired. When called, $SEHANDLER will be passed two arguments. The first is a reference to a hash containing the parser data. The second is the $EXTRA scalar passed to this method. $SEHANDLER is called in scalar context, and should return either:</p>
<dl> 
<dt>•</dt> 
<dd>an integer, one of the symbolic constants:</dd>
</dl> 
<p>$GetData::SYNTAX_ABORT, $GetData::SYNTAX_CONTINUE, $GetData::SYNTAX_IGNORE, $GetData::SYNTAX_RESCAN;</p> <p>(see <b>gd_cbopen</b>(3) for their meaning), or</p> <ul> <li>a string containing the corrected line, in which case $GetData::SYNTAX_RESCAN is assumed; or,</li> <li>a reference to a list consisting of an integer, one of the &quot;$GetData::SYNTAX_...&quot; constants listed above, and then, optionally, a string containing the corrected line.</li>
</ul> <p>This function always returns a Dirfile object, even if the call failed; the caller should use the returned dirfile's error() method to test for success. On error, the returned object will be flagged as invalid.</p> <dl> 
<dt>invalid_dirfile ()</dt> 
<dd>This function always returns a newly created, but invalid, Dirfile object. Unlike an invalid dirfile created (either accidentally or purposefully) using open(), the dirfile returned by this function always has a zero error code. See <b>gd_invalid_dirfile</b>(3).</dd>
</dl> <h2>DIRFILE OBJECT METHODS</h2>
<p>The following methods all operate on a dirfile object returned by one of the above methods and can either be called as:</p>

<pre>  $GetData::method($dirfile, ...)
</pre>
<p>or else, as</p>

<pre>  $dirfile-&gt;method(...)
</pre>
<p>without change in operation.</p> <h3>List of Methods</h3>
<dl> 
<dt>$dirfile-&gt;add_carray ($FIELD_NAME, $DATA_TYPE, $FRAGMENT_INDEX, {DATA...})</dt> 
<dd>Adds a new CARRAY field called $FIELD_NAME to the metadata fragment indexed by $FRAGMENT_INDEX. The storage type of the CARRAY is given by $DATA_TYPE, which should be one of the symbols listed above under &quot;Data Types&quot;. The value of the CARRAY is then set to the data given in the &quot;{DATA...}&quot; argument list, which also determines its length. See the &quot;Input Data&quot; section above for details on the allowed forms of &quot;{DATA...}&quot;. See <b>gd_add_carray</b>(3).</dd> 
<dt>$dirfile-&gt;add_const ($FIELD_NAME, $DATA_TYPE, [$VALUE, $FRAGMENT_INDEX])</dt> 
<dd>Adds a new CONST field called $FIELD_NAME to the metadata fragment indexed by $FRAGMENT_INDEX, or to the primary format file if omitted. The $DATA_TYPE argument indicates the storage type, which should be one of the symbols listed above under &quot;Data Types&quot;. If given, the value of the field is set to $VALUE, otherwise the field will be initialised to zero. See <b>gd_add_const</b>(3).</dd> 
<dt>$dirfile-&gt;aliases ($FIELD_CODE)</dt> 
<dd>In scalar context, returns the number of aliases of $FIELD_CODE. In list context, returns an array of alias names for $FIELD_CODE. See <b>gd_naliases</b>(3) and <b>gd_aliases</b>(3).</dd> 
<dt>$dirfile-&gt;carrays ($RETURN_TYPE)</dt> 
<dd>Returns the value of all carrays (excluding metafields) in the dirfile after converting them to the return type $RETURN_TYPE, which should be one of the symbols listed under &quot;Data Types&quot; above. If called in scalar context, returns a reference to an array of packed string data. If called in list context, returns an array of arrays of unpacked data. See <b>gd_carrays</b>(3).</dd> 
<dt>$dirfile-&gt;close ()</dt> 
<dd>Closes the dirfile, writing changes to disk. Upon successful completion, the dirfile object will be invalidated, prohibiting further operation on it. A dirfile which is destroyed by garbage collection is discarded (see &quot;discard&quot; below). This function should be called if metadata need to be written to disk before the object goes out of scope. See <b>gd_close</b>(3).</dd> 
<dt>$dirfile-&gt;constants ($RETURN_TYPE)</dt> 
<dd>Returns the value of all constants (excluding metafields) in the dirfile after converting them to the return type $RETURN_TYPE, which should be one of the symbols listed under &quot;Data Types&quot; above. If called in scalar context, returns a packed string containing the data. If called in list context, the data will be unpacked and returned as an array. See <b>gd_constants</b>(3).</dd> 
<dt>$dirfile-&gt;discard ()</dt> 
<dd>Closes the dirfile, ignoring changes to metadata, but writing changed data to disk. Upon successful completion, the dirfile object will be invalidated, prohibiting further operation on it. This function is called automatically by the dirfile destructor, and need not be called explicitly. To save the metadata on close, use &quot;close&quot;. See <b>gd_discard</b>(3).</dd> 
<dt>$dirfile-&gt;entry ($FIELD_CODE)</dt> 
<dd>If called in scalar context, returns the entry type of $FIELD_CODE, one of the symbols listed above under &quot;Entry Types&quot;. In array context, returns a hash describing the indicated field. See <b>gd_entry_type</b>(3) and <b>gd_entry</b>(3).</dd> 
<dt>$dirfile-&gt;match_entries ($REGEX, $FRAGMENT, $TYPE, $FLAGS)</dt> 
<dd>In scalar context, returns the number of entries matching the supplied criteria. In list context, returns an array of the names of the entries. If $REGEX is not undef, it is a regular expression which is matched against entry names. <p><b>NB:</b> The regular expression handling is done in the underlying C library, not in Perl. As a result, using Perl's regex grammar in $REGEX usually won't work as desired. If the C GetData library has Perl-Compatible Regular Expression (PCRE) support, the $GetData::REGEX_PCRE flag can be used to select a regular expression grammar which is very similar to Perl's own.</p> <p>If $FRAGMENT is not $GetData::ALL_FRAGMENTS or undef, only entries defined in the specified fragment are searched. If $TYPE is one of the entry types listed above under &quot;Entry Types&quot;, only entries of that type are considered. Alternatley, $TYPE may be one of:</p> </dd>
</dl> 
<p>$GetData::ALL_ENTRIES, $GetData::SCALAR_ENTRIES, $GetData::VECTOR_ENTRIES.</p> <p>Setting $TYPE to undef is equivalent to setting it to $GetData::ALL_ENTRIES. If not undef, which is treated as zero, $FLAGS should be zero or more of the following flags:</p>

<p>$GetData::ENTRIES_HIDDEN, $GetData::ENTRIES_NOALIAS, $GetData::REGEX_PCRE, $GetData::REGEX_EXTENDED, $GetData::REGEX_ICASE, $GetData::REGEX_CASELESS, $GetData::REGEX_JAVASCRIPT, $GetData::REGEX_UNICODE</p> <p>See <b>gd_match_entries</b>(3) for the meaning of these symbols.</p> <dl> 
<dt>$dirfile-&gt;entry_list ($PARENT, $TYPE, $FLAGS)</dt> 
<dd>In scalar context, returns the number of entries matching the supplied criteria. In list context, returns an array of the names of the entries. If $PARENT is undef, top-level entries are considered, otherwise meta entries under $PARENT are considered. For $TYPE and $FLAGS, see &quot;$dirfile-&quot;match_entries&gt; above (the regex flags listed there are ignored by this function), and also <b>gd_nentries</b>(3) and <b>gd_entry_list</b>(3).</dd> 
<dt>$dirfile-&gt;error ()</dt> 
<dd>Returns the error code of the last operation on this dirfile. See <b>gd_error</b>(3).</dd> 
<dt>$dirfile-&gt;error_string ()</dt> 
<dd>Returns a string describing the error encountered (if any) by the last operation on this dirfile. See <b>gd_error_string</b>(3).</dd> 
<dt>$dirfile-&gt;field_list ()</dt> 
<dd>Equivalent to: &quot;$dirfile-&gt;entry_list(undef, undef, undef)&quot;.</dd> 
<dt>$dirfile-&gt;field_list_by_type ($TYPE)</dt> 
<dd>Equivalent to: &quot;$dirfile-&gt;entry_list(undef, $TYPE, undef)&quot;.</dd> 
<dt>$dirfile-&gt;fragment_affixes ($FRAGMENT_INDEX)</dt> 
<dd>Returns an array containing the prefix (first) and suffix (second) of the fragment indexed by $FRAGMENT_INDEX. See <b>gd_fragment_affixes</b>(3).</dd> 
<dt>$dirfile-&gt;fragments ()</dt> 
<dd>In scalar context, returns the number of metadata fragments in the dirfile. In list context, returns an array of pathnames to the fragments on disk, in the order that they're indexed. See <b>gd_nfragments</b>(3) and <b>gd_fragmentname</b>(3).</dd> 
<dt>$dirfile-&gt;get_carray ($FIELD_CODE, $RETURN_TYPE)</dt> 
<dd>Returns the value of the CARRAY named $FIELD_CODE after converting its elements to the return type $RETURN_TYPE, which should be one of the symbols listed under &quot;Data Types&quot; above. If $RETURN_TYPE is $GetData::NULL, in scalar context this function returns undef. Otherwise, if called in scalar context, returns a packed string containing the data. If called in list context, the data will be unpacked and returned as an array. See <b>gd_get_carray</b>(3).</dd> 
<dt>$dirfile-&gt;get_carray_slice ($FIELD_CODE, $START, $LEN, $RETURN_TYPE)</dt> 
<dd>Returns the value of a portion of the CARRAY named $FIELD_CODE after converting its elements to the return type $RETURN_TYPE, which should be one of the symbols listed under &quot;Data Types&quot; above. The first element returned is given by $START, and the number of elements by $LEN. If $RETURN_TYPE is $GetData::NULL, in scalar context this function returns undef. Otherwise, if called in scalar context, returns a packed string containing the data. If called in list context, the data will be unpacked and returned as an array. Less data than requested may be returned, if insufficient data exist. See <b>gd_get_carray_slice</b>(3).</dd> 
<dt>$dirfile-&gt;get_constant ($FIELD_CODE, $RETURN_TYPE)</dt> 
<dd>Returns the value of the CONST named $FIELD_CODE after converting it to the return type $RETURN_TYPE, which should be one of the symbols listed under &quot;Data Types&quot; above. If $RETURN_TYPE is $GetData::NULL, returns undef on success. See <b>gd_get_constant</b>(3).</dd> 
<dt>$dirfile-&gt;getdata ($FIELD_CODE, $FIRST_FRAME, $FIRST_SAMP, $NUM_FRAMES, $NUM_SAMP, $RETURN_TYPE)</dt> 
<dd>Returns data from the field specified by $FIELD_CODE after converting them to the return type $RETURN_TYPE, which should be one of the symbols listed under &quot;Data Types&quot; above. The first sample returned is $FIRST_SAMP samples after the start of $FIRST_FRAME and the amount of data returned is $NUM_FRAMES frames plus $NUM_SAMP samples. If $RETURN_TYPE is $GetData::NULL, in scalar context this function returns the number of samples read. Otherwise, if called in scalar context, it returns a string of packed data. If called in array context, the data will be unpacked and returned as an array. Complex data are returned as &quot;Math::Complex&quot; objects. See <b>gd_getdata</b>(3).</dd> 
<dt>$dirfile-&gt;get_string ($FIELD_CODE)</dt> 
<dd>Returns the value of the STRING named $FIELD_CODE. See <b>gd_get_string</b>(3).</dd> 
<dt>$dirfile-&gt;include ($FILE, $PARENT_FRAGMENT, $FLAGS, [$PREFIX, $SUFFIX])</dt> 
<dd>Includes the fragment metadata file $FILE under the fragment indexed by $PARENT_FRAGMENT. $FLAGS should be a bitwise or'd collection of zero or more of the following flags:</dd>
</dl> 
<p>$GetData::BIG_ENDIAN, $GetData::CREAT, $GetData::EXCL, $GetData::FORCE_ENCODING, $GetData::FORCE_ENDIAN, $GetData::IGNORE_DUPS, $GetData::IGNORE_REFS, $GetData::LITTLE_ENDIAN, $GetData::PEDANTIC, $GetData::TRUNC,</p> <p>and at most one of the encoding symbols listed above in the &quot;Encoding Types&quot; section or else $GetData::AUTO_ENCODED indicating that GetData should attempt to automatically determine the encoding. If $PREFIX or $SUFFIX are omitted or undef, the added fragment will contain no such affix. See <b>gd_include_affix</b>(3).</p> <dl> 
<dt>$dirfile-&gt;madd_carray ($PARENT, $FIELD_NAME, $DATA_TYPE, {DATA...})</dt> 
<dd>Adds a new CARRAY metafield called $FIELD_NAME under the parent field $PARENT. The storage type of the CARRAY is given by $DATA_TYPE, which should be one of the symbols listed above under &quot;Data Types&quot;. The value of the CARRAY is then set to the data given in the &quot;{DATA...}&quot; argument list, which also determines its length. See the &quot;Input Data&quot; section above for details on the allowed forms of &quot;{DATA...}&quot;. See <b>gd_madd_carray</b>(3).</dd> 
<dt>$dirfile-&gt;madd_const ($PARENT, $FIELD_NAME, $DATA_TYPE, [$VALUE])</dt> 
<dd>Adds a new CONST metafield called $FIELD_NAME under the field $PARENT. The $DATA_TYPE argument indicates the storage type, which should be one of the symbols listed above under &quot;Data Types&quot;. If given, the value of the field is set to $VALUE, otherwise the field will be initialised to zero. See <b>gd_madd_const</b>(3).</dd> 
<dt>$dirfile-&gt;mcarrays ($PARENT, $RETURN_TYPE)</dt> 
<dd>Behaves analogously to carrays() (<i>q.v.</i>), but returns CARRAYs which are metafields under the parent specified by $PARENT.</dd> 
<dt>$dirfile-&gt;mconstants ($PARENT, $RETURN_TYPE)</dt> 
<dd>Behaves analogously to constants() (<i>q.v.</i>), but returns CONSTs which are metafields under the parent specified by $PARENT.</dd> 
<dt>$dirfile-&gt;mfield_list ($PARENT)</dt> 
<dd>Equivalent to &quot;$dirfile-&gt;entry_list($PARENT, undef, undef)&quot;.</dd> 
<dt>$dirfile-&gt;mfield_list_by_type ($PARENT, $TYPE)</dt> 
<dd>Equivalent to &quot;$dirfile-&gt;entry_list($PARENT, $TYPE, undef)&quot;.</dd> 
<dt>$dirfile-&gt;mstrings ($PARENT)</dt> 
<dd>Behaves analogously to strings() (<i>q.v.</i>), but returns STRINGs which are metafields under the parent specified by $PARENT.</dd> 
<dt>$dirfile-&gt;mvector_list ($PARENT)</dt> 
<dd>Equivalent to: <br/> $dirfile-&gt;entry_list($PARENT, $GetData::VECTOR_ENTRIES, undef).</dd> 
<dt>$dirfile-&gt;parser_callback ($SEHANDLER, $EXTRA=undef)</dt> 
<dd>Sets the registered parser callback function for the dirfile to $SEHANDLER, or to nothing if undef, and updates the $EXTRA parameter. See <b>gd_parser_callback</b>(3).</dd> 
<dt>$dirfile-&gt;put_carray ($FIELD_CODE, {DATA...})</dt> 
<dd>Sets the value of the CARRAY named $FIELD_CODE to the values contained in the &quot;{DATA...}&quot; argument list. See the &quot;Input Data&quot; section above for details on the allowed forms of &quot;{DATA...}&quot;. See <b>gd_put_carray</b>(3).</dd> 
<dt>$dirfile-&gt;put_carray_slice ($FIELD_CODE, $START, {DATA...})</dt> 
<dd>Sets a value of the portion of the CARRAY named $FIELD_CODE beginning with element numbered $START to the values contained in the &quot;{DATA...}&quot; argument list. See the &quot;Input Data&quot; section above for details on the allowed forms of &quot;{DATA...}&quot;. See <b>gd_put_carray_slice</b>(3).</dd> 
<dt>$dirfile-&gt;put_constant ($FIELD_CODE, $DATUM)</dt> 
<dd>Sets the value of the CONST field $FIELD_CODE to the value $DATUM. See <b>gd_put_constant</b>(3).</dd> 
<dt>$dirfile-&gt;putdata ($FIELD_CODE, $FIRST_FRAME, $FIRST_SAMPLE, {DATA...})</dt> 
<dd>Sets a portion of the vector given by $FIELD_CODE to the values contained in the &quot;{DATA...}&quot; argument list. The first sample written is $FIRST_SAMPLE samples after the start of $FIRST_FRAME. See the &quot;Input Data&quot; section above for details on the allowed forms of &quot;{DATA...}&quot;. See <b>gd_putdata</b>(3).</dd> 
<dt>$dirfile-&gt;strings ()</dt> 
<dd>In scalar context, returns the number of STRING fields. In list context, returns an array of strings containing the values of all the STRING fields. See <b>gd_strings</b>(3).</dd> 
<dt>$dirfile-&gt;strtok ($STRING)</dt> 
<dd>Tokenises $STRING, returning an array of tokens. See <b>gd_strtok</b>(3).</dd> 
<dt>$dirfile-&gt;vector_list ()</dt> 
<dd>Equivalent to: <br/> $dirfile-&gt;entry_list(undef, $GetData::VECTOR_ENTRIES, undef).</dd>
</dl> <h3>Other Methods</h3>
<p>For the most part, following methods behave identically to their C API counterpart. See the corresponding C API manual page for details. Different behaviour, if any, is indicated.</p>
<dl> 
<dt>$dirfile-&gt;add ($ENTRY)</dt> 
<dd>$ENTRY should be a reference to an entry hash; see &quot;ENTRY HASHES&quot; above.</dd> 
<dt>$dirfile-&gt;add_alias ($FIELD_CODE, $TARGET, [$FRAGMENT_INDEX])</dt> 
<dd>$FRAGMENT_INDEX = 0 is assumed if not specified.</dd> 
<dt>$dirfile-&gt;add_bit ($FIELD_CODE, $IN_FIELD, $BITNUM, $NUMBITS, [$FRAGMENT_INDEX])</dt> 
<dd>$FRAGMENT_INDEX = 0 is assumed if not specified.</dd> 
<dt>$dirfile-&gt;add_divide ($FIELD_CODE, $IN_FIELD1, $IN_FIELD2, [$FRAGMENT_INDEX])</dt> 
<dd>$FRAGMENT_INDEX = 0 is assumed if not specified.</dd> 
<dt>$dirfile-&gt;add_lincom ($FIELD_CODE, $N_FIELDS, $IN_FIELDS, $M, $B, [$FRAGMENT_INDEX])</dt> 
<dd>$IN_FIELDS, $M, and $B should be references to arrays of the appropriate length. The elements of $M and $B may be of any numerical type, including &quot;Math::Complex&quot;. $FRAGMENT_INDEX = 0 is assumed if not specified.</dd> 
<dt>$dirfile-&gt;add_linterp ($FIELD_CODE, $IN_FIELD, $TABLE, [$FRAGMENT_INDEX])</dt> 
<dd>$FRAGMENT_INDEX = 0 is assumed if not specified.</dd> 
<dt>$dirfile-&gt;add_mplex ($FIELD_CODE, $IN_FIELD, $COUNT_FIELD, $COUNT_VAL, $COUNT_MAX, [$FRAGMENT_INDEX])</dt> 
<dd>$FRAGMENT_INDEX = 0 is assumed if not specified.</dd> 
<dt>$dirfile-&gt;add_multiply ($FIELD_CODE, $IN_FIELD1, $IN_FIELD2, [$FRAGMENT_INDEX])</dt> 
<dd>$FRAGMENT_INDEX = 0 is assumed if not specified.</dd> 
<dt>$dirfile-&gt;add_phase ($FIELD_CODE, $IN_FIELD, $SHIFT, [$FRAGMENT_INDEX])</dt> 
<dd>$FRAGMENT_INDEX = 0 is assumed if not specified.</dd> 
<dt>$dirfile-&gt;add_polynom ($FIELD_CODE, $POLY_ORD, $IN_FIELD, $A, [$FRAGMENT_INDEX])</dt> 
<dd>$A should be a reference to an array of numbers (of any numerical type, including &quot;Math::Complex&quot;) of the appropriate length. $FRAGMENT_INDEX = 0 is assumed if not specified.</dd> 
<dt>$dirfile-&gt;add_raw ($FIELD_CODE, $DATA_TYPE, $SPF, [$FRAGMENT_INDEX])</dt> 
<dd>$DATA_TYPE should be one of the symbols listed under &quot;Data Types&quot; above. $FRAGMENT_INDEX = 0 is assumed if not specified.</dd> 
<dt>$dirfile-&gt;add_recip ($FIELD_CODE, $IN_FIELD, $DIVIDEND, [$FRAGMENT_INDEX])</dt> 
<dd>$DIVIDEND may be of any numerical type, including &quot;Math::Complex&quot;. $FRAGMENT_INDEX = 0 is assumed if not specified.</dd> 
<dt>$dirfile-&gt;add_sbit ($FIELD_CODE, $IN_FIELD, $BITNUM, $NUMBITS, [$FRAGMENT_INDEX])</dt> 
<dd>$FRAGMENT_INDEX = 0 is assumed if not specified.</dd> 
<dt>$dirfile-&gt;add_spec ($LINE, [$FRAGMENT_INDEX])</dt> 
<dd>$FRAGMENT_INDEX = 0 is assumed if not specified.</dd> 
<dt>$dirfile-&gt;add_string ($FIELD_CODE, $VALUE, [$FRAGMENT_INDEX])</dt> 
<dd>$FRAGMENT_INDEX = 0 is assumed if not specified.</dd> 
<dt>$dirfile-&gt;add_window ($FIELD_CODE, $IN_FIELD, $CHECK_FIELD, $WINDOP, $THRESHOLD, [$FRAGMENT_INDEX])</dt> 
<dd>$WINDOP should be one of the symbols listed under &quot;WINDOW Operators&quot; above. $FRAGMENT_INDEX = 0 is assumed if not specified.</dd> 
<dt>$dirfile-&gt;alias_target ($FIELD_CODE)</dt> 
 
<dt>$dirfile-&gt;alter_affixes ($FRAGMENT_INDEX, $PREFIX, [$SUFFIX])</dt> 
<dd>If $PREFIX or $SUFFIX are undef, or if $SUFFIX is omitted, that affix is not changed.</dd> 
<dt>$dirfile-&gt;alter_bit ($FIELD_CODE, [$IN_FIELD, $BITNUM, $NUMBITS])</dt> 
<dd>Arguments not given or set to undef are not changed. Additionally, if &quot;$BITNUM == -1&quot;, or &quot;$NUMBITS == 0&quot;, that parameter is not changed.</dd> 
<dt>$dirfile-&gt;alter_carray ($FIELD_CODE, $CONST_TYPE, $ARRAY_LEN)</dt> 
<dd>$CONST_TYPE should be one of the symbols listed under &quot;Data Types&quot; above.</dd> 
<dt>$dirfile-&gt;alter_const ($FIELD_CODE, [$CONST_TYPE])</dt> 
<dd>If $CONST_TYPE is omitted, or equal to $GetData::NULL, it is not changed; otherwise, it should be one of the symbols listed under &quot;Data Types&quot; above.</dd> 
<dt>$dirfile-&gt;alter_divide ($FIELD_CODE, [$IN_FIELD1, $IN_FIELD2])</dt> 
<dd>Arguments not given or set to undef are not changed.</dd> 
<dt>$dirfile-&gt;alter_encoding ($ENCODING, [$FRAGMENT_INDEX, $RECODE])</dt> 
<dd>Both $FRAGMENT_INDEX and $RECODE default to 0 if not given.</dd> 
<dt>$dirfile-&gt;alter_endianness ($BYTE_SEX, [$FRAGMENT_INDEX, $RECODE])</dt> 
<dd>Both $FRAGMENT_INDEX and $RECODE default to 0 if not given.</dd> 
<dt>$dirfile-&gt;alter_entry ($FIELD_CODE, $ENTRY, [$RECODE])</dt> 
<dd>$ENTRY should be a reference to an entry hash; see &quot;ENTRY HASHES&quot; above. If not given, $RECODE defaults to 0.</dd> 
<dt>$dirfile-&gt;alter_frameoffset ($OFFSET, [$FRAGMENT_INDEX, $RECODE])</dt> 
<dd>Both $FRAGMENT_INDEX and $RECODE default to 0 if not given.</dd> 
<dt>$dirfile-&gt;alter_lincom ($FIELD_CODE, [$N_FIELDS, $IN_FIELDS, $M, $B])</dt> 
<dd>Arguments not given or set to undef are not changed. If given, $IN_FIELDS, $M, and $B should be references to arrays of the appropriate length.</dd> 
<dt>$dirfile-&gt;alter_linterp ($FIELD_CODE, [$IN_FIELD, $TABLE, $RENAME_TABLE])</dt> 
<dd>Arguments not given or set to undef are not changed. If not given, $RENAME_TABLE defaults to 0.</dd> 
<dt>$dirfile-&gt;alter_mplex ($FIELD_CODE, [$IN_FIELD, $COUNT_FIELD, $COUNT_VAL, $COUNT_MAX])</dt> 
<dd>Arguments not given or set to undef are not changed. Additionally, if $COUNT_VAL or $COUNT_MAX are -1, that parameter is not chaged.</dd> 
<dt>$dirfile-&gt;alter_multiply ($FIELD_CODE, [$IN_FIELD1, $IN_FIELD2])</dt> 
<dd>Arguments not given or set to undef are not changed.</dd> 
<dt>$dirfile-&gt;alter_phase ($FIELD_CODE, $IN_FIELD, $SHIFT)</dt> 
<dd>If &quot;$IN_FIELD == undef&quot;, it is not changed.</dd> 
<dt>$dirfile-&gt;alter_polynom ($FIELD_CODE, [$POLY_ORD, $IN_FIELD, $A])</dt> 
<dd>Arguments not given or set to undef are not changed. Additionally, if &quot;$POLY_ORD == 0&quot;, it is not changed.</dd> 
<dt>$dirfile-&gt;alter_protection ($PROTECTION_LEVEL, $FRAGMENT_INDEX)</dt> 
 
<dt>$dirfile-&gt;alter_raw ($FIELD_CODE, [$DATA_TYPE, $SPF, $RECODE])</dt> 
<dd>Arguments not given or set to undef are not changed. Additionally, if &quot;$DATA_TYPE == $GetData::NULL&quot; or &quot;$SPF == 0&quot;, that parameter is not changed. If not given, $RECODE defaults to 0.</dd> 
<dt>$dirfile-&gt;alter_recip ($FIELD_CODE, [$IN_FIELD, $DIVIDEND])</dt> 
<dd>Arguments not given or set to undef are not changed. Additionally, if &quot;$DIVIDEND == 0&quot;, it is not changed. $DIVIDEND may be of any numerical type, including &quot;Math::Complex&quot;.</dd> 
<dt>$dirfile-&gt;alter_sbit ($FIELD_CODE, [$IN_FIELD, $BITNUM, $NUMBITS])</dt> 
<dd>Arguments not given or set to undef are not changed. Additionally, if &quot;$BITNUM == -1&quot;, or &quot;$NUMBITS == 0&quot;, that parameter is not changed.</dd> 
<dt>$dirfile-&gt;alter_spec ($LINE, [$RECODE])</dt> 
<dd>If not given, $RECODE defaults to 0.</dd> 
<dt>$dirfile-&gt;alter_window ($FIELD_CODE, $IN_FIELD, $CHECK_FIELD, $WINDOP, $THRESHOLD)</dt> 
<dd>If $IN_FIELD or $CHECK_FIELD are undef, or if $WINDOP == $GetData::WINDOP_UNK, that paremeter is not changed. Otherwise, $WINDOP should be one of the symbols listed under &quot;WINDOW Operators&quot; above.</dd> 
<dt>$dirfile-&gt;array_len ($FIELD_CODE)</dt> 
 
<dt>$dirfile-&gt;bof ($FIELD_CODE)</dt> 
 
<dt>$dirfile-&gt;delete ($FIELD_CODE, [$FLAGS])</dt> 
<dd>If not given, $FLAGS defaults to 0. Otherwise, it should be a bitwise or'd collection of zero or more of the following flags:</dd>
</dl> 
<p>$GetData::DEL_DATA, $GetData::DEL_DEREF, $GetData::DEL_FORCE, $GetData::DEL_META.</p> 
<dl> 
<dt>$dirfile-&gt;desync ([$FLAGS])</dt> 
<dd>If omitted, $FLAGS defaults to zero. Otherwise, it should be zero or more of the following flags bitwise or'd together:</dd>
</dl> 
<p>$GetData::DESYNC_PATHCHECK, $GetData::DESYNC_REOPEN.</p> 
<dl> 
<dt>$dirfile-&gt;dirfilename ()</dt> 
 
<dt>$dirfile-&gt;dirfile_standards ([$VERSION])</dt> 
<dd>In addition to a simple integer verison number, $VERSION may be one of the symbols</dd>
</dl> 
<p>$GetData::VERSION_CURRENT, $GetData::VERSION_EARLIEST, $GetData::VERSION_LATEST.</p> <p>If not given, $GetData::VERSION_CURRENT is assumed.</p> <dl> 
<dt>$dirfile-&gt;encoding ($FRAGMENT_INDEX)</dt> 
 
<dt>$dirfile-&gt;endianness ($FRAGMENT_INDEX)</dt> 
 
<dt>$dirfile-&gt;eof ($FIELD_CODE)</dt> 
 
<dt>$dirfile-&gt;error_count ()</dt> 
 
<dt>$dirfile-&gt;flags ([$SET, $RESET])</dt> 
<dd>If omitted, $SET and $RESET default to 0. Otherwise, they should be zero or more of the following flags, bitwise or'd together:</dd>
</dl> 
<p>$GetData::PRETTY_PRINT, $GetData::VERBOSE.</p> 
<dl> 
<dt>$dirfile-&gt;flush ($FIELD_CODE)</dt> 
 
<dt>$dirfile-&gt;fragment_index ($FIELD_CODE)</dt> 
 
<dt>$dirfile-&gt;fragmentname ($FRAGMENT_INDEX)</dt> 
 
<dt>$dirfile-&gt;frameoffset ($FRAGMENT_INDEX)</dt> 
 
<dt>$dirfile-&gt;framenum ($FIELD_CODE, $VALUE, [$START, $END])</dt> 
<dd>$START and $END default to 0 if not given.</dd> 
<dt>$dirfile-&gt;hidden ($FIELD_CODE)</dt> 
 
<dt>$dirfile-&gt;hide ($FIELD_CODE)</dt> 
 
<dt>$dirfile-&gt;madd ($ENTRY, $PARENT)</dt> 
<dd>$ENTRY should be a reference to an entry hash; see &quot;ENTRY HASHES&quot; above.</dd> 
<dt>$dirfile-&gt;madd_alias ($PARENT, $FIELD_CODE, $TARGET)</dt> 
 
<dt>$dirfile-&gt;madd_bit ($PARENT, $FIELD_CODE, $IN_FIELD, $BITNUM, $NUMBITS)</dt> 
 
<dt>$dirfile-&gt;madd_divide ($PARENT, $FIELD_CODE, $IN_FIELD1, $IN_FIELD2)</dt> 
 
<dt>$dirfile-&gt;madd_lincom ($PARENT, $FIELD_CODE, $N_FIELDS, $IN_FIELDS, $M, $B)</dt> 
<dd>$IN_FIELDS, $M, and $B should be references to arrays of the appropriate length. The elements of $M and $B may be of any numerical type, including &quot;Math::Complex&quot;.</dd> 
<dt>$dirfile-&gt;madd_linterp ($PARENT, $FIELD_CODE, $IN_FIELD, $TABLE)</dt> 
 
<dt>$dirfile-&gt;madd_mplex ($PARENT, $FIELD_CODE, $IN_FIELD, $COUNT_FIELD, $COUNT_VAL, $COUNT_MAX)</dt> 
 
<dt>$dirfile-&gt;madd_multiply ($PARENT, $FIELD_CODE, $IN_FIELD1, $IN_FIELD2)</dt> 
 
<dt>$dirfile-&gt;madd_phase ($PARENT, $FIELD_CODE, $IN_FIELD, $SHIFT)</dt> 
 
<dt>$dirfile-&gt;madd_polynom ($PARENT, $FIELD_CODE, $POLY_ORD, $IN_FIELD, $A)</dt> 
<dd>$A should be a reference to an array of numbers (of any numerical type, including &quot;Math::Complex&quot;) of the appropriate length.</dd> 
<dt>$dirfile-&gt;madd_recip ($PARENT, $FIELD_CODE, $IN_FIELD, $DIVIDEND)</dt> 
<dd>$DIVIDEND may be of any numerical type, including &quot;Math::Complex&quot;.</dd> 
<dt>$dirfile-&gt;madd_sbit ($PARENT, $FIELD_CODE, $IN_FIELD, $BITNUM, $NUMBITS)</dt> 
 
<dt>$dirfile-&gt;madd_spec ($LINE, $PARENT)</dt> 
 
<dt>$dirfile-&gt;madd_string ($PARENT, $FIELD_CODE, $VALUE)</dt> 
 
<dt>$dirfile-&gt;madd_window ($PARENT, $FIELD_CODE, $IN_FIELD, $CHECK_FIELD, $WINDOP, $THRESHOLD)</dt> 
<dd>$WINDOP should be one of the symbols listed under &quot;WINDOW Operators&quot; above.</dd> 
<dt>$dirfile-&gt;malter_spec ($LINE, $PARENT, [$RECODE])</dt> 
<dd>If not given, $RECODE defaults to 0.</dd> 
<dt>$dirfile-&gt;metaflush ()</dt> 
 
<dt>$dirfile-&gt;move ($FIELD_CODE, $NEW_FRAGMENT, [$MOVE_DATA])</dt> 
<dd>If not given, $FLAGS defaults to 0. Otherwise, it should be a bitwise or'd collection of zero or more of the following flags:</dd>
</dl> 
<p>$GetData::REN_DANGLE, $GetData::REN_DATA, $GetData::REN_FORCE, $GetData::REN_UPDB.</p> 
<dl> 
<dt>$dirfile-&gt;mplex_lookback ($LOOKBACK)</dt> 
 
<dt>$dirfile-&gt;native_type ($FIELD_CODE)</dt> 
<dd>The returned value will be one of the symbols listed above under &quot;Data Types&quot;.</dd> 
<dt>$dirfile-&gt;nframes ()</dt> 
 
<dt>$dirfile-&gt;parent_fragment ($FRAGMENT_INDEX)</dt> 
 
<dt>$dirfile-&gt;protection ($FRAGMENT_INDEX)</dt> 
 
<dt>$dirfile-&gt;put_string ($FIELD_CODE, $STRING)</dt> 
 
<dt>$dirfile-&gt;raw_close ($FIELD_CODE)</dt> 
 
<dt>$dirfile-&gt;raw_filename ($FIELD_CODE)</dt> 
 
<dt>$dirfile-&gt;reference ([$FIELD_CODE])</dt> 
<dd>If $FIELD_CODE is not given or undef, this function simply reports the current reference field.</dd> 
<dt>$dirfile-&gt;rename ($OLD_CODE, $NEW_NAME, [$FLAGS])</dt> 
<dd>If not given, $FLAGS defaults to 0. Otherwise, it should be a bitwise or'd collection of zero or more of the following flags:</dd>
</dl> 
<p>$GetData::REN_DANGLE, $GetData::REN_DATA, $GetData::REN_FORCE, $GetData::REN_UPDB.</p> 
<dl> 
<dt>$dirfile-&gt;rewrite_fragment ($FRAGMENT_INDEX)</dt> 
 
<dt>$dirfile-&gt;seek ($FIELD_CODE, $FRAME_NUM, $SAMPLE_NUM, [$FLAGS])</dt> 
<dd>If not given, $FLAGS defaults to $GetData::SEEK_SET. Otherwise, it should be one of:</dd>
</dl> 
<p>$GetData::SEEK_CUR, $GetData::SEEK_END, $GetData::SEEK_SET.</p> <p>Furthermore, this value should be bitwise or'd with $GetData::SEEK_WRITE if the next operation on the field is a write (via &quot;putdata&quot;).</p> <dl> 
<dt>$dirfile-&gt;spf ($FIELD_CODE)</dt> 
 
<dt>$dirfile-&gt;sync ($FIELD_CODE)</dt> 
 
<dt>$dirfile-&gt;tell ($FIELD_CODE)</dt> 
 
<dt>$dirfile-&gt;unhide ($FIELD_CODE)</dt> 
 
<dt>$dirfile-&gt;uninclude ($FRAGMENT_INDEX, [$DEL])</dt> 
<dd>If not given, $DEL defaults to 0.</dd> 
<dt>$dirfile-&gt;validate ($FIELD_CODE)</dt> 
 
<dt>$dirfile-&gt;verbose_prefix ([$PREFIX])</dt> 
<dd>If $PREFIX is omitted or undef, the prefix is removed.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012-2015 D. V. Wiebe</p>
<p>GetData is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation: either version 2.1 of the License, or (at your option) any later version.</p>
<p>GetData is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose. See the GNU Lesser General Public License for more details.</p> <h2>SEE ALSO</h2>
<p><b>Math::Complex</b>(3), <b><a href="/docs/linux/man/5-dirfile/">dirfile</a></b>(5)</p>
