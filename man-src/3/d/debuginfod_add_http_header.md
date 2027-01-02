---
title: "debuginfod_add_http_header(3)"
name: "debuginfod_add_http_header"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debuginfod_add_http_header/"
description: "debuginfod_find_debuginfo – request debuginfo from debuginfod"
---

<p>debuginfod_find_debuginfo – request debuginfo from debuginfod</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;elfutils/debuginfod.h&gt;
Link with -ldebuginfod.
CONNECTION HANDLE
debuginfod_client *debuginfod_begin(void);
void debuginfod_end(debuginfod_client *client);
LOOKUP FUNCTIONS
int debuginfod_find_debuginfo(debuginfod_client *client,
                              const unsigned char *build_id,
                              int build_id_len,
                              char ** path);
int debuginfod_find_executable(debuginfod_client *client,
                               const unsigned char *build_id,
                               int build_id_len,
                               char ** path);
int debuginfod_find_source(debuginfod_client *client,
                           const unsigned char *build_id,
                           int build_id_len,
                           const char *filename,
                           char ** path);
int debuginfod_find_section(debuginfod_client *client,
                           const unsigned char *build_id,
                           int build_id_len,
                           const char * section,
                           char ** path);
int debuginfod_find_metadata(debuginfod_client *client,
                            const char *key,
                            const char *value,
                            char ** path);
OPTIONAL FUNCTIONS
typedef int (*debuginfod_progressfn_t)(debuginfod_client *client,
                                       long a, long b);
void debuginfod_set_progressfn(debuginfod_client *client,
                               debuginfod_progressfn_t progressfn);
int debuginfod_default_progressfn(debuginfod_client *client,
                                  long a, long b);
void debuginfod_set_verbose_fd(debuginfod_client *client,
                               int fd);
void debuginfod_set_user_data(debuginfod_client *client,
                              void *data);
void* debuginfod_get_user_data(debuginfod_client *client);
const char* debuginfod_get_url(debuginfod_client *client);
int debuginfod_add_http_header(debuginfod_client *client,
                               const char* header);
const char* debuginfod_get_headers(debuginfod_client *client);</code></pre><h2>DESCRIPTION</h2>
<p><b>debuginfod_begin</b>() creates a <b>debuginfod_client</b> connection handle that should be used with all other calls. <b>debuginfod_end</b>() should be called on the <b>client</b> handle to release all state and storage when done.</p>
<p><b>debuginfod_find_debuginfo</b>(), <b>debuginfod_find_executable</b>(), and <b>debuginfod_find_source</b>() query the debuginfod server URLs contained in <b>$DEBUGINFOD_URLS</b> (see below) for the debuginfo, executable or source file with the given <i>build_id</i>. <i>build_id</i> should be a pointer to either a null-terminated, lowercase hex string or a binary blob. If <i>build_id</i> is given as a hex string, <i>build_id_len</i> should be 0. Otherwise <i>build_id_len</i> should be the number of bytes in the binary blob.</p>
<p><b>debuginfod_find_source</b>() also requires a <i>filename</i> in order to specify a particular source file. <i>filename</i> should be an absolute path that includes the compilation directory of the CU associated with the source file. Relative path names commonly appear in the DWARF file's source directory, but these paths are relative to individual compilation unit AT_comp_dir paths, and yet an executable is made up of multiple CUs. Therefore, to disambiguate, debuginfod expects source queries to prefix relative path names with the CU compilation-directory, followed by a mandatory &quot;/&quot;.</p>
<p>Note: the caller may or may not elide <b>../</b> or <b>/./</b> or extraneous <b>///</b> sorts of path components in the directory names. debuginfod accepts both forms. Specifically, debuginfod canonicalizes path names according to RFC3986 section 5.2.4 (Remove Dot Segments), plus reducing any <b>//</b> to <b>/</b> in the path.</p>
<p><b>debuginfod_find_section</b>() queries the debuginfod server URLs contained in <b>$DEBUGINFOD_URLS</b> for the binary contents of an ELF/DWARF section contained in a debuginfo or executable file with the given <i>build_id</i>. <i>section</i> should be the name of the desired ELF/DWARF section. If a server does not support section queries, debuginfod_find_section may query the server for the debuginfo and/or executable with <i>build_id</i> in order to retrieve and extract the section.</p>
<p><b>debuginfod_find_metadata</b>() queries all debuginfod server URLs contained in <b>$DEBUGINFOD_URLS</b> for metadata for all matches of a given key/value query against files in their indexes. The resulting file is a JSON document. See the <i><a href="/docs/linux/man/1-debuginfod-find/">debuginfod-find</a>(1)</i> man page for examples of the supported types of key/value queries and their JSON results.</p>
<p>If <i>path</i> is not NULL and the query is successful, <i>path</i> is set to the path of the file in the cache. The caller must <b>free</b>() this value.</p>
<p>The URLs in <b>$DEBUGINFOD_URLS</b> may be queried in parallel. As soon as a debuginfod server begins transferring the target file all of the connections to the other servers are closed.</p>
<p>A <b>client</b> handle should be used from only one thread at a time. A handle may be reused for a series of lookups, which can improve performance due to retention of connections and caches.</p>
 <h2>RETURN VALUE</h2>
<p><b>debuginfod_begin</b> returns the <b>debuginfod_client</b> handle to use with all other calls. On error <b>NULL</b> will be returned and <b>errno</b> will be set.</p>
<p>If a find family function is successful, the resulting file is saved to the client cache and a file descriptor to that file is returned. The file descriptor points to the beginning of the file. The caller needs to <b>close</b>() this descriptor. Otherwise, a negative error code is returned.</p>
 <h2>OPTIONAL FUNCTIONS</h2>
<p>A small number of optional functions are available to tune or query the operation of the debuginfod client.</p>
 <h3>PROGRESS CALLBACK</h3>
<p>As the <b>debuginfod_find_*</b>() functions may block for seconds or longer, a progress callback function is called periodically, if configured with <b>debuginfod_set_progressfn</b>(). This function sets a new progress callback function (or NULL) for the client handle.</p>
<p>The given callback function is called from the context of each thread that is invoking any of the other lookup functions. It is given two numeric parameters that, if thought of as a numerator <i>a</i> and denominator <i>b</i>, together represent a completion fraction <i>a/b</i>. The denominator may be zero initially, until a quantity such as an exact download size becomes known.</p>
<p>The progress callback function is also the supported way to <i>interrupt</i> the download operation. (The library does <i>not</i> modify or trigger signals.) The progress callback must return 0 to continue the work, or any other value to stop work as soon as possible. Consequently, the <b>debuginfod_find_*</b>() function will likely return with an error, but might still succeed.</p>
<p><b>debuginfod_default_progressfn</b>() is the progress callback function set by the debuginfod client library when the <b>DEBUGINFOD_PROGRESS</b> environment variable is set and no progressfn is explicitly set. For more information see <b>DEBUGINFOD_PROGRESS</b> below. Custom progress callback functions may call <b>debuginfod_default_progressfn</b>() directly to report download status.</p>
 <h3>VERBOSE OUTPUT</h3>
<p>The <b>debuginfod_find_*</b>() functions may use several techniques to retrieve the requested files, through the cache or through one or multiple servers or file URLs. To show how a query is handled the <b>debuginfod_set_verbose_fd</b>() can be used to set a particular file descriptor on which verbose output is given about the query steps and eventual errors encountered.</p>
 <h3>USER DATA POINTER</h3>
<p>A single <i>void *</i> pointer associated with the connection handle may be set any time via <b>debuginfod_set_user_data</b>()<b>,</b> and retrieved via <b>debuginfod_get_user_data</b>()<b>.</b> The value is undefined if unset.</p>
 <h3>URL</h3>
<p>The URL of the current or most recent outgoing download, if known, may be retrieved via <b>debuginfod_get_url</b>() from the progressfn callback, or afterwards. It may be NULL. The resulting string is owned by the library, and must not be modified or freed. The caller should copy it if it is needed beyond the release of the client object.</p>
 <h3>HTTP HEADER</h3>
<p>Before each lookup function is initiated, a client application may add HTTP request headers. These are reset after each lookup function. <b>debuginfod_add_http_header</b>() may be called with strings of the form <b>&quot;Header: value&quot;</b>. These strings are copied by the library. A zero return value indicates success, but out-of-memory conditions may result in a non-zero <i>-ENOMEM</i>. If the string is in the wrong form <i>-EINVAL</i> will be returned.</p>
<p><i>$DEBUGINFOD_HEADERS_FILE</i> specifies a file to supply headers to outgoing requests. Each non-whitespace line of this file is handled as if <b>debuginfod_add_http_header</b>() were called on the contents.</p>
<p>Note that the current debuginfod-client library implementation uses libcurl, but you shouldn't rely on that fact. Don't use this function for replacing any standard headers, except for the User-Agent mentioned below. You can use this function to add authorization information for access control, or to provide optional headers to the server for logging purposes.</p>
<p>By default, the library adds a descriptive <i>User-Agent:</i> header to outgoing requests. If the client application adds a header with the same name, this default is suppressed.</p>
<p>During or after a lookup, a client application may call <b>debuginfod_get_headers</b>() to gather the subset of HTTP response headers received from the current or most recent debuginfod server. Only those headers prefixed with <b>X-DEBUGINFOD</b> (case-insensitive) are kept. They are returned as a single string, with each &quot;header: value&quot; terminated with a \n (not \r\n as in HTTP). It may be NULL. The resulting string is owned by the library, and must not be modified or freed. The caller should copy the returned string if it is needed beyond the release of the client object.</p>
 <h2>MACROS</h2> <h3>DEBUGINFOD_SONAME</h3>
<p>Defined to the string that could be passed to <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3) if the library is loaded at runtime, for example</p>

<pre>void *debuginfod_so = dlopen(DEBUGINFOD_SONAME, RTLD_LAZY);
</pre> <h2>SECURITY</h2>
<p>If IMA signature(s) are available from the RPMs that contain requested files, then <b>debuginfod</b> will extract those signatures into response headers, and <b>debuginfod_find_*</b>() will perform verification upon the files. Validation policy is controlled via tags inserted into $DEBUGINFOD_URLS. By default, <b>debuginfod_find_*</b>() acts in ignore mode.</p>
<p>If accessed across HTTP rather than HTTPS, the network should be trustworthy. Authentication information through the internal <i>libcurl</i> library is not currently enabled, except for the basic plaintext <i>http[s]://userid:password@hostname/</i> style. (The debuginfod server does not perform authentication, but a front-end proxy server could.)</p>
 <h2>ERRORS</h2>
<p>The following list is not comprehensive. Error codes may also originate from calls to various C Library functions.</p>

<dl> 
<dt><b>EACCESS</b></dt> 
<dd>Denied access to resource located at the URL.  </dd> 
<dt><b>ECONNREFUSED</b></dt> 
<dd>Unable to connect to remote host. Also returned when an HTTPS connection couldn't be verified (bad certificate).  </dd> 
<dt><b>ECONNRESET</b></dt> 
<dd>Unable to either send or receive network data.  </dd> 
<dt><b>EHOSTUNREACH</b></dt> 
<dd>Unable to resolve remote host.  </dd> 
<dt><b>EINVAL</b></dt> 
<dd>One or more arguments are incorrectly formatted. <i>build_id</i> may be too long (greater than 256 characters), <i>filename</i> may be empty, or a debuginfod URL is malformed.  </dd> 
<dt><b>EIO</b></dt> 
<dd>Unable to write data received from server to local file.  </dd> 
<dt><b>EMLINK</b></dt> 
<dd>Too many HTTP redirects.  </dd> 
<dt><b>ENETUNREACH</b></dt> 
<dd>Unable to initialize network connection.  </dd> 
<dt><b>ENOENT</b></dt> 
<dd>Could not find the resource located at URL. Often this error code indicates that a debuginfod server was successfully contacted but the server could not find the target file.  </dd> 
<dt><b>ENOMEM</b></dt> 
<dd>System is unable to allocate resources.  </dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>$DEBUGINFOD_URLS</b> is not defined.  </dd> 
<dt><b>ETIME</b></dt> 
<dd>Query failed due to timeout. <b>$DEBUGINFOD_TIMEOUT</b> and <b>$DEBUGINFOD_MAXTIME</b> control this.  </dd> 
<dt><b>EF2BIG</b></dt> 
<dd>Query aborted due to the file requested being too big. The <b>$DEBUGINFOD_MAXSIZE</b> controls this.  </dd> 
<dt><b>EBADMSG</b></dt> 
<dd>File content failed IMA verification against a known signer certificate.  </dd> 
<dt><b>ENOKEY</b></dt> 
<dd>File content failed IMA verification due to missing signer certificate.  </dd> 
<dt><b>ENODATA</b></dt> 
<dd>File content failed IMA verification because of a missing signature.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-debuginfod/">debuginfod</a>(8)</i></p>
