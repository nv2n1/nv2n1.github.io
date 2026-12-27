---

title: "globus_gass_cache_get_cache_type_string(3)"
name: "globus_gass_cache_get_cache_type_string"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gass_cache_get_cache_type_string/"
description: "globus_gass_cache – Globus GASS Cache"
---

<p>globus_gass_cache – Globus GASS Cache</p>
<p> <br/> - Globus GASS Cache.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define GLOBUS_GASS_CACHE_MODULE (&amp;globus_i_gass_cache_module)
module_descriptor</code></pre><h3>Typedefs</h3><pre><code>typedef struct globus_i_gass_cache_t * globus_gass_cache_t
GASS Cache Handle.</code></pre><h3>Functions</h3><p>int globus_gass_cache_open (const char *cache_directory_path, globus_gass_cache_t *cache_handlep) Open a GASS Cache. int globus_gass_cache_close (globus_gass_cache_t *cache_handlep) Close a cache handle. int globus_gass_cache_add (globus_gass_cache_t cache_handle, const char *url, const char *tag, globus_bool_t create, unsigned long *timestamp, char **local_filename) Add a tag to an URL in the cache. int globus_gass_cache_add_done (globus_gass_cache_t cache_handle, const char *url, const char *tag, unsigned long timestamp) Complete adding a cache entry and unlock it. int globus_gass_cache_query (globus_gass_cache_t cache_handle, const char *url, const char *tag, globus_bool_t wait_for_lock, unsigned long *timestamp, char **local_filename, globus_bool_t *is_locked) Query the GASS Cache. int globus_gass_cache_delete_start (globus_gass_cache_t cache_handle, const char *url, const char *tag, unsigned long *timestamp) Remove a cache tag. int globus_gass_cache_delete (globus_gass_cache_t cache_handle, const char *url, const char *tag, unsigned long timestamp, globus_bool_t is_locked) Remove one instance of the tag from the cache entry's tag list. int globus_gass_cache_cleanup_tag (globus_gass_cache_t cache_handle, const char *url, const char *tag) Remove a tag from a cache entry. int globus_gass_cache_cleanup_tag_all (globus_gass_cache_t cache_handle, char *tag) Remove a tag from all cache entries</p><p>Remove all instances of the tag from the cache entry's tag list. If there are no more tags in the tag list, then remove this cache entry and delete the associated local cache file. If the cache entry is locked with the same tag as is passed to this function, then the entry is unlocked after removing the tags. Otherwise, the cache entry's lock is left untouched. " int globus_gass_cache_mangle_url (const globus_gass_cache_t cache_handle, const char *url, char **mangled_url, int *length) Convert a URL to a string suitable as a file path. int globus_gass_cache_mangle_tag (const globus_gass_cache_t cache_handle, const char *tag, char **mangled_tag, int *length) Convert a tag to a string suitable as a file path. int globus_gass_cache_get_cache_dir (const globus_gass_cache_t cache_handle, char **cache_dir) Get the GASS Cache's root directory. int globus_gass_cache_get_dirs (const globus_gass_cache_t cache_handle, const char *url, const char *tag, char **global_root, char **local_root, char **tmp_root, char **log_root, char **global_dir, char **local_dir) Get the set of directories used by a GASS Cache. int globus_gass_cache_get_cache_type_string (const globus_gass_cache_t cache_handle, char **cache_type) Get the type of GASS Cache directory layout. const char * globus_gass_cache_error_string (int error_code) Look up the error string corresponding to a GASS Cache error.</p><h2>Detailed Description</h2>
<p>Globus GASS Cache.</p>
<p>The GASS cache management API is part of the Globus module called &quot;GASS&quot;, (Global Access to Secondary Storage) The GASS cache management API defines calls for manipulating a local file cache.</p>

<p>Each cache entry can be locked during addition and deletion to allow for atomic handling of the cache file contents.</p>

<p>Each cache entry also has an associated timestamp. This timestamp is independent of the local cache file's modification time. Rather, the cache entry timestamp is maintained by the user. It can, for example, be used to keep track of the timestamp of a remote file that is associated with the cache entry.</p>

<p>Note: all timestamps are as seconds since the epoch. (01 Jan 1970, 00:00 GMT)</p>

<p>The following functions are part of the API:</p>

<ul> <li><b>globus_gass_cache_open()</b></li> <li><b>globus_gass_cache_close()</b></li> <li><b>globus_gass_cache_add()</b></li> <li><b>globus_gass_cache_add_done()</b></li> <li><b>globus_gass_cache_delete_start()</b></li> <li><b>globus_gass_cache_delete()</b></li> <li><b>globus_gass_cache_cleanup_tag()</b></li> <li><b>globus_gass_cache_cleanup_tag_all()</b></li> <li><b>globus_gass_cache_mangle_url()</b></li> <li><b>globus_gass_cache_mangle_tag()</b></li> <li><b>globus_gass_cache_get_dirs()</b></li> <li><b>globus_gass_cache_get_cache_dir()</b></li>
</ul> <h2>Typedef Documentation</h2> <h3>typedef struct globus_i_gass_cache_t* <b>globus_gass_cache_t</b></h3>
<p>GASS Cache Handle. Data structure used to store information concerning an open cache directory. This structure MUST NOT be modified directly, but passed to the globus_gass_cache functions</p> <h2>Function Documentation</h2> <h3>int globus_gass_cache_add (<b>globus_gass_cache_t</b> cache_handle, const char * url, const char * tag, globus_bool_t create, unsigned long * timestamp, char ** local_filename) [extern]</h3>
<p>Add a tag to an URL in the cache. Create a new cache file or add a tag on it.</p>

<p>If the URL is already in the cache but is locked, then this call will block until the cache entry is unlocked, then will proceed with the subsequent operations.</p>

<p>If the URL is already in the cache and unlocked, then add the tag to the cache entry's tag list, return the local cache filename in *local_filename, return the entry's current timestamp in *timestamp, lock the cache entry, and return GLOBUS_GASS_CACHE_ADD_EXISTS.</p>

<p>If the URL is not in the cache, and create==GLOBUS_TRUE, then create a new unique empty local cache file, add it to the cache with the specified tag, return the filename in *local_filename, return *timestamp set to GLOBUS_GASS_CACHE_TIMESTAMP_UNKNOWN, lock the cache entry, and return GLOBUS_GASS_CACHE_ADD_NEW.</p>

<p>If the URL is not in the cache, and create==GLOBUS_FALSE, then do not add it to the cache, and return GLOBUS_GASS_CACHE_URL_NOT_FOUND.</p>

<p>If this function returns GLOBUS_GASS_CACHE_ADD_EXISTS or GLOBUS_GASS_CACHE_ADD_NEW, then <b>globus_gass_cache_add_done()</b> or <b>globus_gass_cache_delete()</b> must be subsequently called to unlock the cache entry.</p>

<p>Subsequent calls to <b>globus_gass_cache_add()</b> and <b>globus_gass_cache_delete_start()</b> on the same cache and url, made either from this process or another, will block until the cache entry is unlocked.</p>

<p>If tag==NULL, then a tag with the value &quot;null&quot; will be added to the cache entry's tag list.</p>

<p>The same tag can be used multiple times, in which case this tag will be added to the entry's tag list multiple times.</p>

<p>Note: It is recommended that proglobus_grams started via GLOBUS_GRAM pass a tag value of getenv(&quot;GLOBUS_GRAM_JOB_CONTACT&quot;), since upon completion of a job GLOBUS_GRAM will automatically cleanup entries with this tag.</p>

<p><b>Note</b></p>
<p>the local_filename MUST be free by the user in a subsequent operation, using free()</p>
<p><b>Parameters</b></p>
<p><i>cache_handle</i> Handle to the opened cache directory to use.
<br/>
<i>url</i> URL of the file to be cached. It is used as the main key to the cache entries.
<br/>
<i>tag</i> Tag specifying which job is/are using the cache. This is usually the GLOBUS_GRAM_JOB_CONTACT. Can be NULL or empty; the tag &quot;null&quot; is then used. create - Tells if the cache entry should be created if it is not already existing.
<br/>
<i>create</i> Flag to create if it does not already exist.
<br/>
<i>timestamp</i> Timestamp of the cached file, set by globus_gass_cache_done(), (or <b>globus_gass_cache_delete()</b> ).
<br/>
<i>local_filename</i> Path the the local file caching the file specified by &quot;url&quot;. NULL if &quot;url&quot; not yet cached and creation not requested (create false).</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_GASS_CACHE_URL_NOT_FOUND</li> <li>GLOBUS_GASS_CACHE_ADD_NEW</li> <li>GLOBUS_GASS_CACHE_ADD_EXISTS</li> <li>or any of the defined gass error code.</li>
</ul> <h3>int globus_gass_cache_add_done (<b>globus_gass_cache_t</b> cache_handle, const char * url, const char * tag, unsigned long timestamp) [extern]</h3>
<p>Complete adding a cache entry and unlock it. <b>globus_gass_cache_add_done()</b> MUST be called after <b>globus_gass_cache_add()</b>, to set the timestamp in the cache entry for the URL, and then unlock the cache entry. (The only case it does not need to be called is if <b>globus_gass_cache_add()</b> has returned GLOBUS_GASS_CACHE_URL_NOT_FOUND, of course.</p>

<p><b>Parameters</b></p>
<p><i>cache_handle</i> Handle to the opened cache directory to use.
<br/>
<i>url</i> URL of the cached file to set as &quot;done&quot; (unlock)
<br/>
<i>tag</i> Tag specifying which job has locked the cache and must therefore be unlocked. It is an error to call this function with a tag which does not currently own the cache lock.
<br/>
<i>timestamp</i> Timestamp of the cached file.</p>
<p><b>Returns</b></p>
<p><b>globus_gass_cache_add_done()</b> returns GLOBUS_SUCCESS or any of the defined GASS Cache error codes.</p> <h3>int globus_gass_cache_cleanup_tag (<b>globus_gass_cache_t</b> cache_handle, const char * url, const char * tag) [extern]</h3>
<p>Remove a tag from a cache entry. Remove all instances of the tag from the cache entry's tag list. If there are no more tags in the tag list, then remove this cache entry and delete the associated local cache file. If the cache entry is locked with the same tag as is passed to this function, then the entry is unlocked after removing the tags. Otherwise, the cache entry's lock is left untouched.</p>

<p>This function does not block on a locked reference.</p>

<p><b>Note</b></p>
<p>The GLOBUS_GRAM job manager will automatically call this function with a tag of getenv(&quot;GLOBUS_GRAM_JOB_CONTACT&quot;) upon completion of a job.</p>
<p><b>Parameters</b></p>
<p><i>cache_handle</i> Handle to the opened cache directory to use.
<br/>
<i>url</i> URL of the file to be cached. It is used as the main key to the cache entries.
<br/>
<i>tag</i> Tag specifying which job is/are using the cache. This is usually the GLOBUS_GRAM_JOB_CONTACT. Can be NULL or empty; the tag &quot;null&quot; is then used.</p>
<p><b>Returns</b></p>
<p>The <b>globus_gass_cache_cleanup_tag()</b> function returns GLOBUS_SUCCESS or any of the defined GASS Cache error codes.</p> <h3>int globus_gass_cache_cleanup_tag_all (<b>globus_gass_cache_t</b> cache_handle, char * tag) [extern]</h3>
<p>Remove a tag from all cache entries</p>

<p>Remove all instances of the tag from the cache entry's tag list. If there are no more tags in the tag list, then remove this cache entry and delete the associated local cache file. If the cache entry is locked with the same tag as is passed to this function, then the entry is unlocked after removing the tags. Otherwise, the cache entry's lock is left untouched. This function does not block on a locked reference. This function differs from <b>globus_gass_cache_cleanup_tag()</b> in that this cleans up <b>all</b> URLs related with this tag.</p>

<p><b>Note</b></p>
<p>The GLOBUS_GRAM job manager will automatically call this function with a tag of getenv(&quot;GLOBUS_GRAM_JOB_CONTACT&quot;) upon completion of a job.</p>
<p><b>Parameters</b></p>
<p><i>cache_handle</i> Handle to the opened cache directory to use.
<br/>
<i>tag</i> Tag specifying which job is/are using the cache. This is usually the GLOBUS_GRAM_JOB_CONTACT. Can be NULL or empty; the tag &quot;null&quot; is then used.</p>
<p><b>Returns</b></p>
<p>The <b>globus_gass_cache_cleanup_tag_all()</b> function returns GLOBUS_SUCCESS or any of the defined GASS Cache error codes.</p> <h3>int globus_gass_cache_close (<b>globus_gass_cache_t</b> * cache_handlep)</h3>
<p>Close a cache handle. Close (NOT delete) a previously opened cache:</p>
<ul> <li>close the opened files and</li> <li>free the memory allocated for the cache_handle.</li> <li>mark the handle as &quot;not initialized&quot;.</li>
</ul>
<p>Parameters: cache_handle: Handle to the opened cache directory to use.</p>

<p>cache_handle-&gt;is_init set to &quot;not initialized&quot; and all the files opened bu globus_gass_cache_open are closed .</p>

<p>Returns: GLOBUS_SUCCESS or error code: GLOBUS_GASS_CACHE_ERROR_CACHE_NOT_OPENED</p> <h3>int globus_gass_cache_delete (<b>globus_gass_cache_t</b> cache_handle, const char * url, const char * tag, unsigned long timestamp, globus_bool_t is_locked) [extern]</h3>
<p>Remove one instance of the tag from the cache entry's tag list. If there are no more tags in the tag list, then remove this cache entry and delete the associated local cache file.</p>

<p>Otherwise, update the timestamp to the passed value.</p>

<p>This call will leave the cache entry unlocked.</p>

<p>If is_locked==GLOBUS_TRUE, then this cache entry was locked during a previous call to <b>globus_gass_cache_add()</b> or <b>globus_gass_cache_delete_start()</b>. The cache file should be locked by the corresponding url/tag, or an error is returned. If it is locked by the corresponding url/tag, then the normal operation occur, without blocking (remove one instance from the tag update the timestamp and unlock the cache).</p>

<p>If is_locked==GLOBUS_FALSE, eventually wait the cache is not locked any more, and then proceed with the normal operations.(remove one instance from the tag list and update the timestamp).</p>

<p><b>Parameters</b></p>
<p><i>cache_handle</i> Handle to the opened cache directory to use.
<br/>
<i>url</i> URL of the file to be cached. It is used as the main key to the cache entries.
<br/>
<i>tag</i> Tag specifying which job is/are using the cache. This is usually the GLOBUS_GRAM_JOB_CONTACT. Can be NULL or empty; the tag &quot;null&quot; is then used.
<br/>
<i>timestamp</i> Timestamp of the cached file.
<br/>
<i>is_locked</i> Indicate if this cache entry was locked during a previous call to <b>globus_gass_cache_add()</b> or <b>globus_gass_cache_delete_start()</b>.</p>
<p><b>Returns</b></p>
<p>The <b>globus_gass_cache_delete()</b> function returns GLOBUS_SUCCESS or any of the defined GASS Cache error codes.</p> <h3>int globus_gass_cache_delete_start (<b>globus_gass_cache_t</b> cache_handle, const char * url, const char * tag, unsigned long * timestamp) [extern]</h3>
<p>Remove a cache tag. Lock the cache entry for the URL, and return the cache entry's current timestamp in *timestamp. This function will block if the data file is already locked, until it is unlocked.</p>

<p><b>Parameters</b></p>
<p><i>cache_handle</i> Handle to the opened cache directory to use.
<br/>
<i>url</i> URL of the cached file to set as &quot;done&quot; (unlock)
<br/>
<i>tag</i> Tag specifying which job has locked the cache and must therefore be unlocked. It is an error to call this function with a tag which does not currently own the cache lock.
<br/>
<i>timestamp</i> Timestamp of the cached file, set by globus_gass_cache_done(), (or <b>globus_gass_cache_delete()</b> ).</p>
<p><b>Returns</b></p>
<p>The <b>globus_gass_cache_delete_start()</b> function returns GLOBUS_SUCCESS or any of the defined GASS Cache error code.</p> <h3>const char * globus_gass_cache_error_string (int error_code) [extern]</h3>
<p>Look up the error string corresponding to a GASS Cache error. Return a pointer on an error description string.</p>

<p><b>Parameters</b></p>
<p><i>error_code</i> error code returned by a previously called globus_gass_cache function.</p>
<p><b>Returns</b></p>
<p>The <b>globus_gass_cache_error_string()</b> function returns a pointer to an error message, or NULL if error_code is invalid.</p> <h3>int globus_gass_cache_get_cache_dir (const <b>globus_gass_cache_t</b> cache_handle, char ** cache_dir) [extern]</h3>
<p>Get the GASS Cache's root directory. Get a the root cache of directory. This is exported for use in the globus_gass_cache program.</p>

<p><b>Parameters</b></p>
<p><i>cache_handle</i> Handle to the opened cache directory to use.
<br/>
<i>cache_dir</i> Pointer to the cache directory</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GASS_CACHE_ERROR_NO_MEMORY</i> No memory</p> <h3>int globus_gass_cache_get_cache_type_string (const <b>globus_gass_cache_t</b> cache_handle, char ** cache_type) [extern]</h3>
<p>Get the type of GASS Cache directory layout. Get a string which describes the cache type (&quot;normal&quot; or &quot;flat&quot;)</p>

<p><b>Parameters</b></p>
<p><i>cache_handle</i> Handle to the opened cache directory to use.
<br/>
<i>cache_type</i> Pointer to the strdup()ed string</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GASS_CACHE_ERROR_NO_MEMORY</i> No memory</p> <h3>int globus_gass_cache_get_dirs (const <b>globus_gass_cache_t</b> cache_handle, const char * url, const char * tag, char ** global_root, char ** local_root, char ** tmp_root, char ** log_root, char ** global_dir, char ** local_dir) [extern]</h3>
<p>Get the set of directories used by a GASS Cache. Gets a bunch of directories. This is exported for use in the globus_gass_cache program.</p>

<p><b>Parameters</b></p>
<p><i>cache_handle</i> Handle to the opened cache directory to use.
<br/>
<i>url</i> The incoming URL
<br/>
<i>tag</i> The incoming tag
<br/>
<i>local_root</i> Pointer to the &quot;local root&quot; directory
<br/>
<i>global_root</i> Pointer to the &quot;global root&quot; directory
<br/>
<i>tmp_root</i> Pointer to the &quot;tmp root&quot; directory
<br/>
<i>log_root</i> Pointer to the root log directory
<br/>
<i>local_dir</i> Pointer to the related &quot;local&quot; directory
<br/>
<i>global_dir</i> Pointer to the related &quot;global&quot; directory</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GASS_CACHE_ERROR_NO_MEMORY</i> No memory</p> <h3>int globus_gass_cache_mangle_tag (const <b>globus_gass_cache_t</b> cache_handle, const char * tag, char ** mangled_tag, int * length) [extern]</h3>
<p>Convert a tag to a string suitable as a file path. Mangles the given tag into a chunk suitable for using as a file / path name. This is exported for use in the globus_gass_cache program.</p>

<p><b>Parameters</b></p>
<p><i>cache_handle</i> Handle to the opened cache directory to use.
<br/>
<i>tag</i> The incoming tag to mangle (NULL-terminated)
<br/>
<i>mangled_tag</i> Pointer to the output string; a buffer for the real string is malloc()ed for the application. If mangled is NULL, then no such buffer is allocated, and no mangled string is created. This can be useful to just get the length of the mangled string.
<br/>
<i>length</i> A pointer to the length of the resulting string. If NULL, this is not assigned to.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GASS_CACHE_ERROR_NO_MEMORY</i> No memory</p> <h3>int globus_gass_cache_mangle_url (const <b>globus_gass_cache_t</b> cache_handle, const char * url, char ** mangled_url, int * length) [extern]</h3>
<p>Convert a URL to a string suitable as a file path. Mangles the given URL into a chunk suitable for using as a file / path name. This is exported for use in the globus_gass_cache program.</p>

<p><b>Parameters</b></p>
<p><i>cache_handle</i> Handle to the opened cache directory to use.
<br/>
<i>url</i> The incoming URL to mangle (NULL-terminated)
<br/>
<i>mangled_url</i> Pointer to the output string; a buffer for the real string is malloc()ed for the application. If mangled is NULL, then no such buffer is allocated, and no mangled string is created. This can be useful to just get the length of the mangled string.
<br/>
<i>length</i> A pointer to the length of the resulting string. If NULL, this is not assigned to.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GASS_CACHE_ERROR_NO_MEMORY</i> No memory</p> <h3>int globus_gass_cache_open (const char * cache_directory_path, <b>globus_gass_cache_t</b> * cache_handlep)</h3>
<p>Open a GASS Cache. Open the cache specified by the cache_directory_path argument, and return a cache handle that can be used in subsequent cache calls.</p>

<p>If cache_directory_path is NULL, then use the value contained in the GLOBUS_GASS_CACHE_DEFAULT environment variable if it is defined, otherwise use ~/.globus_gass_cache.</p>

<p>The cache_directory_path must be a directory. If it is a file, this call will fail with a non-0 return value.</p>

<p>If the specified directory does not exist, then this call will create the directory.</p>

<p><b>Parameters</b></p>
<p><i>cache_directory_path</i> Path to the cache directory to open. Can be NULL (see above)
<br/>
<i>cache_handlep</i> Structure containning all the necessary information to access the cache (file names, descriptor,...) (see globus_gass_gache.h) Some files are also opened: <b>globus_gass_cache_close()</b> must be called subsequently to close those files. This parameter is modified by the <b>globus_gass_cache_open()</b></p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_GASS_CACHE_ERROR_CACHE_ALREADY_OPENED</i> Handle already opened
<br/>
<i>GLOBUS_GASS_CACHE_ERROR_NAME_TOO_LONG</i> Path name too long
<br/>
<i>GLOBUS_GASS_CACHE_ERROR_NO_HOME</i> Can't find home directory for default cache path</p> <h3>int globus_gass_cache_query (<b>globus_gass_cache_t</b> cache_handle, const char * url, const char * tag, globus_bool_t wait_for_lock, unsigned long * timestamp, char ** local_filename, globus_bool_t * is_locked) [extern]</h3>
<p>Query the GASS Cache. Query if an item is in the cache</p>

<p>This call will block only if wait_for_lock is GLOBUS_TRUE</p>

<p><b>Parameters</b></p>
<p><i>cache_handle</i> Handle to the opened cache directory to use.
<br/>
<i>url</i> URL of the file to query. It is used as the main key to the cache entries.
<br/>
<i>tag</i> Tag specifying which job is/are using the cache. This is usually the GLOBUS_GRAM_JOB_CONTACT. Can be NULL or empty; the tag &quot;null&quot; is then used.
<br/>
<i>wait_for_lock</i> If GLOBUS_TRUE, wait for any lock existing lock to be released. If GLOBUS_FALSE, doesn't wait for a lock to be released.
<br/>
<i>timestamp</i> Timestamp of the cached file, set by globus_gass_cache_done(), (or <b>globus_gass_cache_delete()</b> ).
<br/>
<i>local_filename</i> Path the the local file caching the file specified by &quot;url&quot;. NULL if &quot;url&quot; not yet cached and creation not requested (create false).
<br/>
<i>is_locked</i> GLOBUS_TRUE if the file is currently (at return time) locked.</p>
<p><b>Returns</b></p>
<p>The <b>globus_gass_cache_query()</b> function returns GLOBUS_SUCCESS, GLOBUS_GASS_CACHE_URL_NOT_FOUND, or any of the defined gass error code.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gass_cache from the source code.</p>
