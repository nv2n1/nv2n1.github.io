---
title: "globus_url_scheme_x_gass_cache(3)"
name: "globus_url_scheme_x_gass_cache"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_url_scheme_x_gass_cache/"
description: "globus_url – URL String Parser"
---

<p>globus_url – URL String Parser</p>
<p> <br/> - URL String Parser.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct globus_url_t Parsed URLs.</p><h3>Enumerations</h3><p>enum globus_url_scheme_t { GLOBUS_URL_SCHEME_FTP =0, GLOBUS_URL_SCHEME_GSIFTP, GLOBUS_URL_SCHEME_HTTP, GLOBUS_URL_SCHEME_HTTPS, GLOBUS_URL_SCHEME_LDAP, GLOBUS_URL_SCHEME_FILE, GLOBUS_URL_SCHEME_X_NEXUS, GLOBUS_URL_SCHEME_X_GASS_CACHE, GLOBUS_URL_SCHEME_UNKNOWN, GLOBUS_URL_SCHEME_SSHFTP, GLOBUS_URL_NUM_SCHEMES } URL Schemes.</p><h3>Functions</h3><pre><code>int globus_url_parse (const char *url_string, globus_url_t *url)
int globus_url_parse_rfc1738 (const char *url_string, globus_url_t *url)
int globus_url_parse_loose (const char *url_string, globus_url_t *url)
int globus_url_destroy (globus_url_t *url)
int globus_url_get_scheme (const char *url_string, globus_url_scheme_t *scheme_type)
int globus_url_copy (globus_url_t *dst, const globus_url_t *src)</code></pre><h2>Detailed Description</h2>
<p>URL String Parser.</p>
<p>The Globus URL functions provide a simple mechanism for parsing a URL string into a data structure, and for determining the scheme of an URL string.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_url_scheme_t</b></h3>
<p>URL Schemes. The Globus URL library supports a set of URL schemes (protocols). This enumeration can be used to quickly dispatch a parsed URL based on a constant value.</p>

<p><b>See also</b></p>
<p><b>globus_url_t::scheme_type</b></p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_URL_SCHEME_FTP </i></b></dt> 
<dd>File Transfer Protocol</dd> 
<dt><b><i>GLOBUS_URL_SCHEME_GSIFTP </i></b></dt> 
<dd>GSI-enhanced File Transfer Protocol</dd> 
<dt><b><i>GLOBUS_URL_SCHEME_HTTP </i></b></dt> 
<dd>HyperText Transfer Protocol</dd> 
<dt><b><i>GLOBUS_URL_SCHEME_HTTPS </i></b></dt> 
<dd>Secure HyperText Transfer Protocol</dd> 
<dt><b><i>GLOBUS_URL_SCHEME_LDAP </i></b></dt> 
<dd>Lightweight Directory Access Protocol</dd> 
<dt><b><i>GLOBUS_URL_SCHEME_FILE </i></b></dt> 
<dd>File Location</dd> 
<dt><b><i>GLOBUS_URL_SCHEME_X_NEXUS </i></b></dt> 
<dd>Nexus endpoint</dd> 
<dt><b><i>GLOBUS_URL_SCHEME_X_GASS_CACHE </i></b></dt> 
<dd>GASS Cache Entry</dd> 
<dt><b><i>GLOBUS_URL_SCHEME_UNKNOWN </i></b></dt> 
<dd>Any other URL of the form <b>scheme</b>://<b>something</b></dd> 
<dt><b><i>GLOBUS_URL_NUM_SCHEMES </i></b></dt> 
<dd>Total number of URL schemes supported</dd>
</dl> <h2>Function Documentation</h2> <h3>int globus_url_copy (<b>globus_url_t</b> * dst, const <b>globus_url_t</b> * src)</h3>
<p>Create a copy of an URL structure.</p>

<p>This function copies the contents of a url structure into another.</p>

<p><b>Parameters</b></p>
<p><i>dst</i> The URL structure to be populated with a copy of the contents of src.
<br/>
<i>src</i> The original URL.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The URL was successfully copied.
<br/>
<i>GLOBUS_URL_ERROR_NULL_URL</i> One of the URLs was GLOBUS_NULL.
<br/>
<i>GLOBUS_URL_ERROR_OUT_OF_MEMORY;</i> The library was unable to allocate memory to create the the <b>globus_url_t</b> contents.</p> <h3>int globus_url_destroy (<b>globus_url_t</b> * url)</h3>
<p>Destroy a <b>globus_url_t</b> structure.</p>

<p>This function frees all memory associated with a <b>globus_url_t</b> structure.</p>

<p><b>Parameters</b></p>
<p><i>url</i> The url structure to destroy</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The URL was successfully destroyed.</p> <h3>int globus_url_get_scheme (const char * url_string, <b>globus_url_scheme_t</b> * scheme_type)</h3>
<p>Get the scheme of an URL.</p>

<p>This function determines the scheme type of the url string, and populates the variable pointed to by second parameter with that value. This performs a less expensive parsing than <b>globus_url_parse()</b> and is suitable for applications which need only to choose a handler based on the URL scheme.</p>

<p><b>Parameters</b></p>
<p><i>url_string</i> The string containing the URL.
<br/>
<i>scheme_type</i> A pointer to a <b>globus_url_scheme_t</b> which will be set to the scheme.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The URL scheme was recognized, and scheme_type has been updated.
<br/>
<i>GLOBUS_URL_ERROR_BAD_SCHEME</i> The URL scheme was not recognized.</p> <h3>int globus_url_parse (const char * url_string, <b>globus_url_t</b> * url)</h3>
<p>Parse a string containing a URL into a <b>globus_url_t</b></p>

<p><b>Parameters</b></p>
<p><i>url_string</i> String to parse
<br/>
<i>url</i> Pointer to <b>globus_url_t</b> to be filled with the fields of the url</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The string was successfully parsed.
<br/>
<i>GLOBUS_URL_ERROR_NULL_STRING</i> The url_string was GLOBUS_NULL.
<br/>
<i>GLOBUS_URL_ERROR_NULL_URL</i> The URL pointer was GLOBUS_NULL.
<br/>
<i>GLOBUS_URL_ERROR_BAD_SCHEME</i> The URL scheme (protocol) contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_USER</i> The user part of the URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_PASSWORD</i> The password part of the URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_HOST</i> The host part of the URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_PORT</i> The port part of the URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_PATH</i> The path part of the URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_DN</i> -9 The DN part of an LDAP URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_ATTRIBUTES</i> -10 The attributes part of an LDAP URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_SCOPE</i> -11 The scope part of an LDAP URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_FILTER</i> -12 The filter part of an LDAP URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_OUT_OF_MEMORY</i> -13 The library was unable to allocate memory to create the the <b>globus_url_t</b> contents.
<br/>
<i>GLOBUS_URL_ERROR_INTERNAL_ERROR</i> -14 Some unexpected error occurred parsing the URL.</p> <h3>int globus_url_parse_loose (const char * url_string, <b>globus_url_t</b> * url)</h3>
<p>Parse a string containing a URL into a <b>globus_url_t</b> Looser restrictions on characters allowed in the path part of the URL.</p>

<p><b>Parameters</b></p>
<p><i>url_string</i> String to parse
<br/>
<i>url</i> Pointer to <b>globus_url_t</b> to be filled with the fields of the url</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The string was successfully parsed.
<br/>
<i>GLOBUS_URL_ERROR_NULL_STRING</i> The url_string was GLOBUS_NULL.
<br/>
<i>GLOBUS_URL_ERROR_NULL_URL</i> The URL pointer was GLOBUS_NULL.
<br/>
<i>GLOBUS_URL_ERROR_BAD_SCHEME</i> The URL scheme (protocol) contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_USER</i> The user part of the URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_PASSWORD</i> The password part of the URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_HOST</i> The host part of the URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_PORT</i> The port part of the URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_PATH</i> The path part of the URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_DN</i> -9 The DN part of an LDAP URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_ATTRIBUTES</i> -10 The attributes part of an LDAP URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_SCOPE</i> -11 The scope part of an LDAP URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_FILTER</i> -12 The filter part of an LDAP URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_OUT_OF_MEMORY</i> -13 The library was unable to allocate memory to create the the <b>globus_url_t</b> contents.
<br/>
<i>GLOBUS_URL_ERROR_INTERNAL_ERROR</i> -14 Some unexpected error occurred parsing the URL.</p> <h3>int globus_url_parse_rfc1738 (const char * url_string, <b>globus_url_t</b> * url)</h3>
<p>Parse a string containing a URL into a <b>globus_url_t</b></p>

<p><b>Parameters</b></p>
<p><i>url_string</i> String to parse
<br/>
<i>url</i> Pointer to <b>globus_url_t</b> to be filled with the fields of the url</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> The string was successfully parsed.
<br/>
<i>GLOBUS_URL_ERROR_NULL_STRING</i> The url_string was GLOBUS_NULL.
<br/>
<i>GLOBUS_URL_ERROR_NULL_URL</i> The URL pointer was GLOBUS_NULL.
<br/>
<i>GLOBUS_URL_ERROR_BAD_SCHEME</i> The URL scheme (protocol) contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_USER</i> The user part of the URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_PASSWORD</i> The password part of the URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_HOST</i> The host part of the URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_PORT</i> The port part of the URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_PATH</i> The path part of the URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_DN</i> -9 The DN part of an LDAP URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_ATTRIBUTES</i> -10 The attributes part of an LDAP URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_SCOPE</i> -11 The scope part of an LDAP URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_BAD_FILTER</i> -12 The filter part of an LDAP URL contained invalid characters.
<br/>
<i>GLOBUS_URL_ERROR_OUT_OF_MEMORY</i> -13 The library was unable to allocate memory to create the the <b>globus_url_t</b> contents.
<br/>
<i>GLOBUS_URL_ERROR_INTERNAL_ERROR</i> -14 Some unexpected error occurred parsing the URL.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
