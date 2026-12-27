---
title: "libpsl(3)"
name: "libpsl"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpsl/"
description: "libpsl – Public Suffix List library functions"
---

<p>libpsl – Public Suffix List library functions</p> <h2>STABILITY LEVEL</h2>
<p>Stable, unless otherwise indicated</p> <h2>FUNCTIONS</h2>
<table> <tr> <td>psl_ctx_t *</td> <td>psl_load_file ()</td> </tr> <tr> <td>psl_ctx_t *</td> <td>psl_load_fp ()</td> </tr> <tr> <td>psl_ctx_t *</td> <td>psl_latest ()</td> </tr> <tr> <td>const psl_ctx_t *</td> <td>psl_builtin ()</td> </tr> <tr> <td>void</td> <td>psl_free ()</td> </tr> <tr> <td>int</td> <td>psl_is_public_suffix ()</td> </tr> <tr> <td>int</td> <td>psl_is_public_suffix2 ()</td> </tr> <tr> <td>const char *</td> <td>psl_unregistrable_domain ()</td> </tr> <tr> <td>const char *</td> <td>psl_registrable_domain ()</td> </tr> <tr> <td>int</td> <td>psl_suffix_count ()</td> </tr> <tr> <td>int</td> <td>psl_suffix_exception_count ()</td> </tr> <tr> <td>int</td> <td>psl_suffix_wildcard_count ()</td> </tr> <tr> <td>time_t</td> <td>psl_builtin_file_time ()</td> </tr> <tr> <td>const char *</td> <td>psl_builtin_sha1sum ()</td> </tr> <tr> <td>const char *</td> <td>psl_builtin_filename ()</td> </tr> <tr> <td>int</td> <td>psl_builtin_outdated ()</td> </tr> <tr> <td>int</td> <td>psl_is_cookie_domain_acceptable ()</td> </tr> <tr> <td>const char *</td> <td>psl_dist_filename ()</td> </tr> <tr> <td>const char *</td> <td>psl_get_version ()</td> </tr> <tr> <td>int</td> <td>psl_check_version_number ()</td> </tr> <tr> <td>psl_error_t</td> <td>psl_str_to_utf8lower ()</td> </tr> <tr> <td>void</td> <td>psl_free_string ()</td> </tr>
</table>
 <h2>TYPES AND VALUES</h2>
<table> <tr> <td>#define</td> <td>PSL_API</td> </tr> <tr> <td>#define</td> <td>PSL_VERSION</td> </tr> <tr> <td>#define</td> <td>PSL_VERSION_MAJOR</td> </tr> <tr> <td>#define</td> <td>PSL_VERSION_MINOR</td> </tr> <tr> <td>#define</td> <td>PSL_VERSION_NUMBER</td> </tr> <tr> <td>#define</td> <td>PSL_VERSION_PATCH</td> </tr> <tr> <td>#define</td> <td>PSL_TYPE_ICANN</td> </tr> <tr> <td>#define</td> <td>PSL_TYPE_PRIVATE</td> </tr> <tr> <td>#define</td> <td>PSL_TYPE_NO_STAR_RULE</td> </tr> <tr> <td>#define</td> <td>PSL_TYPE_ANY</td> </tr> <tr> <td>enum</td> <td>psl_error_t</td> </tr> <tr> <td>typedef</td> <td>psl_ctx_t</td> </tr>
</table>
 <h2>INCLUDES</h2> <pre>#include &lt;libpsl.h&gt;</pre> <h2>DESCRIPTION</h2>
<p><b>Public Suffix List</b>[1] library functions.</p> <h2>FUNCTIONS</h2> <h3>psl_load_file ()</h3> <pre>psl_ctx_t *
psl_load_file (<i>const </i><i></i><b>char</b><i> *fname</i>);</pre> <p>This function loads the public suffixes file named <i>fname</i> . To free the allocated resources, call <b>psl_free()</b>.</p>
<p>The suffixes are expected to be UTF-8 encoded (lowercase + NFKC) if they are international.</p>
<p><b>Parameters</b> <br/>
</p> <table> <tr> <td> fname</td> <td> Name of PSL file</td> <td> </td> </tr>
</table>
 <p><b>Returns</b> <br/>
</p> <p>Pointer to a PSL context or NULL on failure.</p> <p>Since: 0.1</p> <h3>psl_load_fp ()</h3> <pre>psl_ctx_t *
psl_load_fp (<i></i><b>FILE</b><i> *fp</i>);</pre> <p>This function loads the public suffixes from a FILE pointer. To free the allocated resources, call <b>psl_free()</b>.</p>
<p>The suffixes are expected to be UTF-8 encoded (lowercase + NFKC) if they are international.</p>
<p><b>Parameters</b> <br/>
</p> <table> <tr> <td> fp</td> <td> FILE pointer</td> <td> </td> </tr>
</table>
 <p><b>Returns</b> <br/>
</p> <p>Pointer to a PSL context or NULL on failure.</p> <p>Since: 0.1</p> <h3>psl_latest ()</h3> <pre>psl_ctx_t *
psl_latest (<i>const </i><i></i><b>char</b><i> *fname</i>);</pre> <p>This function loads the the latest available PSL data from either</p>

<p>•<i>fname</i> (application specific filename, may be NULL)</p>

<p>•location specified during built-time (filename from ./configure --with-psl-distfile)</p>

<p>•built-in PSL data (generated from ./configure --with-psl-file)</p>

<p>•location of built-in data (filename from ./configure --with-psl-file)</p>
<p>If none of the above is available, the function returns NULL.</p>
<p>To free the allocated resources, call <b>psl_free()</b>.</p>
<p><b>Parameters</b> <br/>
</p> <table> <tr> <td> fname</td> <td> Name of PSL file or NULL</td> <td> </td> </tr>
</table>
 <p><b>Returns</b> <br/>
</p> <p>Pointer to a PSL context or NULL on failure.</p> <p>Since: 0.16</p> <h3>psl_builtin ()</h3> <pre>const psl_ctx_t *
psl_builtin (<i></i><b>void</b>);</pre> <p>This function returns the PSL context that has been generated and built in at compile-time. You don't have to free the returned context explicitly.</p>
<p>The builtin data also contains punycode entries, one for each international domain name.</p>
<p>If the generation of built-in data has been disabled during compilation, NULL will be returned. When using the builtin psl context, you can provide UTF-8 (lowercase + NFKC) or ASCII/ACE (punycode) representations of domains to functions like <b>psl_is_public_suffix()</b>.</p>
<p><b>Returns</b> <br/>
</p> <p>Pointer to the built in PSL data or NULL if this data is not available.</p> <p>Since: 0.1</p> <h3>psl_free ()</h3> <pre>void
psl_free (<i></i><b>psl_ctx_t</b><i> *psl</i>);</pre> <p>This function frees the the PSL context that has been retrieved via <b>psl_load_fp()</b> or <b>psl_load_file()</b>.</p>
<p><b>Parameters</b> <br/>
</p> <table> <tr> <td> psl</td> <td> PSL context pointer</td> <td> </td> </tr>
</table>
 <p>Since: 0.1</p> <h3>psl_is_public_suffix ()</h3> <pre>int
psl_is_public_suffix (<i>const </i><i></i><b>psl_ctx_t</b><i> *psl</i>,
                      <i>const </i><i></i><b>char</b><i> *domain</i>);</pre> <p>This function checks if <i>domain</i> is a public suffix by the means of the <b>Mozilla Public Suffix List</b>[2].</p>
<p>For cookie domain checking see <b>psl_is_cookie_domain_acceptable()</b>.</p>
<p>International <i>domain</i> names have to be either in UTF-8 (lowercase + NFKC) or in ASCII/ACE format (punycode). Other encodings likely result in incorrect return values. Use helper function <b>psl_str_to_utf8lower()</b> for normalization <i>domain</i> .</p>
<p><i>psl</i> is a context returned by either <b>psl_load_file()</b>, <b>psl_load_fp()</b> or <b>psl_builtin()</b>.</p>
<p><b>Parameters</b> <br/>
</p> <table> <tr> <td> psl</td> <td> PSL context</td> <td> </td> </tr> <tr> <td> domain</td> <td> Domain string</td> <td> </td> </tr>
</table>
 <p><b>Returns</b> <br/>
</p> <p>1 if domain is a public suffix, 0 if not.</p> <p>Since: 0.1</p> <h3>psl_is_public_suffix2 ()</h3> <pre>int
psl_is_public_suffix2 (<i>const </i><i></i><b>psl_ctx_t</b><i> *psl</i>,
                       <i>const </i><i></i><b>char</b><i> *domain</i>,
                       <i></i><b>int</b><i> type</i>);</pre> <p>This function checks if <i>domain</i> is a public suffix by the means of the <b>Mozilla Public Suffix List</b>[2].</p>
<p><i>type</i> specifies the PSL section where to perform the lookup. Valid values are PSL_TYPE_PRIVATE, PSL_TYPE_ICANN, PSL_TYPE_NO_STAR_RULE, and PSL_TYPE_ANY.</p>
<p>PSL_TYPE_NO_STAR_RULE switches of the 'prevailing star rule' (see <b>List</b>[3] under 'Algorithm' 2.). Applying the flag means that TLDs not explicitly listed in the PSL are *not* treated as public suffixes.</p>
<p>International <i>domain</i> names have to be either in UTF-8 (lowercase + NFKC) or in ASCII/ACE format (punycode). Other encodings likely result in incorrect return values. Use helper function <b>psl_str_to_utf8lower()</b> for normalization <i>domain</i> .</p>
<p><i>psl</i> is a context returned by either <b>psl_load_file()</b>, <b>psl_load_fp()</b> or <b>psl_builtin()</b>.</p>
<p><b>Parameters</b> <br/>
</p> <table> <tr> <td> psl</td> <td> PSL context</td> <td> </td> </tr> <tr> <td> domain</td> <td> Domain string</td> <td> </td> </tr> <tr> <td> type</td> <td> Domain type</td> <td> </td> </tr>
</table>
 <p><b>Returns</b> <br/>
</p> <p>1 if domain is a public suffix, 0 if not.</p> <p>Since: 0.1</p> <h3>psl_unregistrable_domain ()</h3> <pre>const char *
psl_unregistrable_domain (<i>const </i><i></i><b>psl_ctx_t</b><i> *psl</i>,
                          <i>const </i><i></i><b>char</b><i> *domain</i>);</pre> <p>This function finds the longest public suffix part of <i>domain</i> by the means of the <b>Mozilla Public Suffix List</b>[2].</p>
<p>International <i>domain</i> names have to be either in UTF-8 (lowercase + NFKC) or in ASCII/ACE format (punycode). Other encodings likely result in incorrect return values. Use helper function <b>psl_str_to_utf8lower()</b> for normalization <i>domain</i> .</p>
<p><i>psl</i> is a context returned by either <b>psl_load_file()</b>, <b>psl_load_fp()</b> or <b>psl_builtin()</b>.</p>
<p><b>Parameters</b> <br/>
</p> <table> <tr> <td> psl</td> <td> PSL context</td> <td> </td> </tr> <tr> <td> domain</td> <td> Domain string</td> <td> </td> </tr>
</table>
 <p><b>Returns</b> <br/>
</p> <p>Pointer to longest public suffix part of <i>domain</i> or NULL if <i>domain</i> does not contain a public suffix (or if <i>psl</i> is NULL).</p> <p>Since: 0.1</p> <h3>psl_registrable_domain ()</h3> <pre>const char *
psl_registrable_domain (<i>const </i><i></i><b>psl_ctx_t</b><i> *psl</i>,
                        <i>const </i><i></i><b>char</b><i> *domain</i>);</pre> <p>This function finds the shortest private suffix part of <i>domain</i> by the means of the <b>Mozilla Public Suffix List</b>[2].</p>
<p>International <i>domain</i> names have to be either in UTF-8 (lowercase + NFKC) or in ASCII/ACE format (punycode). Other encodings likely result in incorrect return values. Use helper function <b>psl_str_to_utf8lower()</b> for normalization <i>domain</i> .</p>
<p><i>psl</i> is a context returned by either <b>psl_load_file()</b>, <b>psl_load_fp()</b> or <b>psl_builtin()</b>.</p>
<p><b>Parameters</b> <br/>
</p> <table> <tr> <td> psl</td> <td> PSL context</td> <td> </td> </tr> <tr> <td> domain</td> <td> Domain string</td> <td> </td> </tr>
</table>
 <p><b>Returns</b> <br/>
</p> <p>Pointer to shortest private suffix part of <i>domain</i> or NULL if <i>domain</i> does not contain a private suffix (or if <i>psl</i> is NULL).</p> <p>Since: 0.1</p> <h3>psl_suffix_count ()</h3> <pre>int
psl_suffix_count (<i>const </i><i></i><b>psl_ctx_t</b><i> *psl</i>);</pre> <p>This function returns number of public suffixes maintained by <i>psl</i> . The number of exceptions within the Public Suffix List are not included.</p>
<p>If the information is not available, the return value is -1 (since 0.19). This is the case with DAFSA blobs or if <i>psl</i> is NULL.</p>
<p><b>Parameters</b> <br/>
</p> <table> <tr> <td> psl</td> <td> PSL context pointer</td> <td> </td> </tr>
</table>
 <p><b>Returns</b> <br/>
</p> <p>Number of public suffixes entries in PSL context or -1 if this information is not available.</p> <p>Since: 0.1</p> <h3>psl_suffix_exception_count ()</h3> <pre>int
psl_suffix_exception_count (<i>const </i><i></i><b>psl_ctx_t</b><i> *psl</i>);</pre> <p>This function returns number of public suffix exceptions maintained by <i>psl</i> .</p>
<p>If the information is not available, the return value is -1 (since 0.19). This is the case with DAFSA blobs or if <i>psl</i> is NULL.</p>
<p><b>Parameters</b> <br/>
</p> <table> <tr> <td> psl</td> <td> PSL context pointer</td> <td> </td> </tr>
</table>
 <p><b>Returns</b> <br/>
</p> <p>Number of public suffix exceptions in PSL context or -1 if this information is not available.</p> <p>Since: 0.1</p> <h3>psl_suffix_wildcard_count ()</h3> <pre>int
psl_suffix_wildcard_count (<i>const </i><i></i><b>psl_ctx_t</b><i> *psl</i>);</pre> <p>This function returns number of public suffix wildcards maintained by <i>psl</i> .</p>
<p>If the information is not available, the return value is -1 (since 0.19). This is the case with DAFSA blobs or if <i>psl</i> is NULL.</p>
<p><b>Parameters</b> <br/>
</p> <table> <tr> <td> psl</td> <td> PSL context pointer</td> <td> </td> </tr>
</table>
 <p><b>Returns</b> <br/>
</p> <p>Number of public suffix wildcards in PSL context or -1 if this information is not available.</p> <p>Since: 0.10.0</p> <h3>psl_builtin_file_time ()</h3> <pre>time_t
psl_builtin_file_time (<i></i><b>void</b>);</pre> <p>This function returns the mtime of the Public Suffix List file that has been built in.</p>
<p>If the generation of built-in data has been disabled during compilation, 0 will be returned.</p>
<p><b>Returns</b> <br/>
</p> <p>time_t value or 0.</p> <p>Since: 0.1</p> <h3>psl_builtin_sha1sum ()</h3> <pre>const char *
psl_builtin_sha1sum (<i></i><b>void</b>);</pre> <p>This function returns the SHA1 checksum of the Public Suffix List file that has been built in. The returned string is in lowercase hex encoding, e.g. &quot;2af1e9e3044eda0678bb05949d7cca2f769901d8&quot;.</p>
<p>If the generation of built-in data has been disabled during compilation, an empty string will be returned.</p>
<p><b>Returns</b> <br/>
</p> <p>String containing SHA1 checksum or an empty string.</p> <p>Since: 0.1</p> <h3>psl_builtin_filename ()</h3> <pre>const char *
psl_builtin_filename (<i></i><b>void</b>);</pre> <p>This function returns the file name of the Public Suffix List file that has been built in.</p>
<p>If the generation of built-in data has been disabled during compilation, an empty string will be returned.</p>
<p><b>Returns</b> <br/>
</p> <p>String containing the PSL file name or an empty string.</p> <p>Since: 0.1</p> <h3>psl_builtin_outdated ()</h3> <pre>int
psl_builtin_outdated (<i></i><b>void</b>);</pre> <p>This function checks if the built-in data is older than the file it has been created from. If it is, it might be a good idea for the application to reload the PSL. The mtime is taken as reference.</p>
<p>If the PSL file does not exist, it is assumed that the built-in data is not outdated.</p>
<p><b>Returns</b> <br/>
</p> <p>1 if the built-in is outdated, 0 otherwise.</p> <p>Since: 0.10.0</p> <h3>psl_is_cookie_domain_acceptable ()</h3> <pre>int
psl_is_cookie_domain_acceptable (<i>const </i><i></i><b>psl_ctx_t</b><i> *psl</i>,
                                 <i>const </i><i></i><b>char</b><i> *hostname</i>,
                                 <i>const </i><i></i><b>char</b><i> *cookie_domain</i>);</pre> <p>This helper function checks whether <i>cookie_domain</i> is an acceptable cookie domain value for the request <i>hostname</i> .</p>
<p>For international domain names both, <i>hostname</i> and <i>cookie_domain</i> , have to be either in UTF-8 (lowercase + NFKC) or in ASCII/ACE (punycode) format. Other encodings or mixing UTF-8 and punycode likely result in incorrect return values.</p>
<p>Use helper function <b>psl_str_to_utf8lower()</b> for normalization of <i>hostname</i> and <i>cookie_domain</i> .</p>
<p>Hint for Windows users: Please make sure the calling application has called <b>WSAStartup()</b> before calling <b>psl_is_cookie_domain_acceptable()</b>.</p>
<p>Examples:</p>

<p>1.Cookie domain 'example.com' would be acceptable for hostname 'www.example.com', but '.com' or 'com' would NOT be acceptable since 'com' is a public suffix.</p>

<p>2.Cookie domain 'his.name' would be acceptable for hostname 'remember.his.name', but NOT for 'forgot.his.name' since 'forgot.his.name' is a public suffix.</p>
<p><b>Parameters</b> <br/>
</p> <table> <tr> <td> psl</td> <td> PSL context pointer</td> <td> </td> </tr> <tr> <td> hostname</td> <td> The request hostname.</td> <td> </td> </tr> <tr> <td> cookie_domain</td> <td> The domain value from a cookie</td> <td> </td> </tr>
</table>
 <p><b>Returns</b> <br/>
</p> <p>1 if acceptable, 0 if not acceptable.</p> <p>Since: 0.1</p> <h3>psl_dist_filename ()</h3> <pre>const char *
psl_dist_filename (<i></i><b>void</b>);</pre> <p>This function returns the file name of the distribution/system PSL data file. This file will be considered by <b>psl_latest()</b>.</p>
<p>Return the filename that is set by ./configure --with-psl-distfile, or an empty string.</p>
<p><b>Returns</b> <br/>
</p> <p>String containing a PSL file name or an empty string.</p> <p>Since: 0.16</p> <h3>psl_get_version ()</h3> <pre>const char *
psl_get_version (<i></i><b>void</b>);</pre> <p>Get libpsl version.</p>
<p><b>Returns</b> <br/>
</p> <p>String containing version of libpsl.</p> <p>Since: 0.2.5</p> <h3>psl_check_version_number ()</h3> <pre>int
psl_check_version_number (<i></i><b>int</b><i> version</i>);</pre> <p>Check the given version number is at minimum the current library version number. The version number must be a hexadecimal number like 0x000a01 (V0.10.1).</p>
<p><b>Parameters</b> <br/>
</p> <table> <tr> <td> version</td> <td> Version number (hex) to check against.</td> <td> </td> </tr>
</table>
 <p><b>Returns</b> <br/>
</p> <p>Returns the library version number if the given version number is at least the version of the library, else return 0; If the argument is 0, the function returns the library version number without performing a check.</p> <p>Since: 0.11.0</p> <h3>psl_str_to_utf8lower ()</h3> <pre>psl_error_t
psl_str_to_utf8lower (<i>const </i><i></i><b>char</b><i> *str</i>,
                      <i>const </i><i></i><b>char</b><i> *encoding</i>,
                      <i>const </i><i></i><b>char</b><i> *locale</i>,
                      <i></i><b>char</b><i> **lower</i>);</pre> <p>This helper function converts a string to UTF-8 lowercase + NFKC representation. Lowercase + NFKC UTF-8 is needed as input to the domain checking functions.</p>
<p><i>lower</i> stays unchanged on error.</p>
<p>When returning PSL_SUCCESS, the return value 'lower' must be freed after usage.</p>
<p><b>Parameters</b> <br/>
</p> <table> <tr> <td> str</td> <td> string to convert</td> <td> </td> </tr> <tr> <td> encoding</td> <td> charset encoding of <i>str</i> , e.g. 'iso-8859-1' or NULL</td> <td> </td> </tr> <tr> <td> locale</td> <td> locale of <i>str</i> for to lowercase conversion, e.g. 'de' or NULL</td> <td> </td> </tr> <tr> <td> lower</td> <td> return value containing the converted string</td> <td> </td> </tr>
</table>
 <p><b>Returns</b> <br/>
</p> <p>psl_error_t value. PSL_SUCCESS: Success PSL_ERR_INVALID_ARG: <i>str</i> is a NULL value. PSL_ERR_CONVERTER: Failed to open the unicode converter with name <i>encoding</i> PSL_ERR_TO_UTF16: Failed to convert <i>str</i> to unicode PSL_ERR_TO_LOWER: Failed to convert unicode to lowercase PSL_ERR_TO_UTF8: Failed to convert unicode to UTF-8 PSL_ERR_NO_MEM: Failed to allocate memory</p> <p>Since: 0.4</p> <h3>psl_free_string ()</h3> <pre>void
psl_free_string (<i></i><b>char</b><i> *str</i>);</pre> <p>This function <b>free()</b>'s the memory allocated by <b>psl_str_to_utf8lower()</b> when returning a lowercase string</p>
<p><b>Parameters</b> <br/>
</p> <table> <tr> <td> str</td> <td> pointer to lowercase string returned by <b>psl_str_to_utf8lower()</b></td> <td> </td> </tr>
</table>
 <p>Since: 0.19</p> <h2>TYPES AND VALUES</h2> <h3>PSL_API</h3> <pre>#  define PSL_API __attribute__ ((__visibility__(&quot;default&quot;)))</pre> <h3>PSL_VERSION</h3> <pre>#define PSL_VERSION &quot;0.23.3&quot;</pre> <h3>PSL_VERSION_MAJOR</h3> <pre>#define PSL_VERSION_MAJOR 0</pre> <h3>PSL_VERSION_MINOR</h3> <pre>#define PSL_VERSION_MINOR 23</pre> <h3>PSL_VERSION_NUMBER</h3> <pre>#define PSL_VERSION_NUMBER 0x001703</pre> <h3>PSL_VERSION_PATCH</h3> <pre>#define PSL_VERSION_PATCH 3</pre> <h3>PSL_TYPE_ICANN</h3> <pre>#define PSL_TYPE_ICANN        (1&lt;&lt;0)</pre> <h3>PSL_TYPE_PRIVATE</h3> <pre>#define PSL_TYPE_PRIVATE      (1&lt;&lt;1)</pre> <h3>PSL_TYPE_NO_STAR_RULE</h3> <pre>#define PSL_TYPE_NO_STAR_RULE (1&lt;&lt;2)</pre> <h3>PSL_TYPE_ANY</h3> <pre>#define PSL_TYPE_ANY          (PSL_TYPE_ICANN | PSL_TYPE_PRIVATE)</pre> <h3>enum psl_error_t</h3>
<p>Return codes for PSL functions. Negative return codes mean failure. Positive values are reserved for non-error return codes.</p>
<p><b>Members</b> <br/>
</p> <table> <tr> <td> PSL_SUCCESS</td> <td> Successful return.</td> <td> </td> </tr> <tr> <td> PSL_ERR_INVALID_ARG</td> <td> Invalid argument.</td> <td> </td> </tr> <tr> <td> PSL_ERR_CONVERTER</td> <td> Failed to open libicu utf-16 converter.</td> <td> </td> </tr> <tr> <td> PSL_ERR_TO_UTF16</td> <td> Failed to convert to utf-16.</td> <td> </td> </tr> <tr> <td> PSL_ERR_TO_LOWER</td> <td> Failed to convert utf-16 to lowercase.</td> <td> </td> </tr> <tr> <td> PSL_ERR_TO_UTF8</td> <td> Failed to convert utf-16 to utf-8.</td> <td> </td> </tr> <tr> <td> PSL_ERR_NO_MEM</td> <td> Failed to allocate memory.</td> <td> </td> </tr>
</table>
 <h3>psl_ctx_t</h3> <pre>typedef struct psl_ctx_st psl_ctx_t;</pre> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Public Suffix List</dd>
</dl>
<p>https://publicsuffix.org/</p>
<dl> 
<dt> 2.</dt> 
<dd>Mozilla Public Suffix List</dd>
</dl>
<p>https://publicsuffix.org</p>
<dl> 
<dt> 3.</dt> 
<dd>List</dd>
</dl>
<p>https://publicsuffix.org/list</p>
