---

title: "curl_global_init_mem(3)"
name: "curl_global_init_mem"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_global_init_mem/"
description: "curl_global_init_mem – global libcurl initialization with memory callbacks"
---

<p>curl_global_init_mem – global libcurl initialization with memory callbacks</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_global_init_mem(long flags,
                              curl_malloc_callback m,
                              curl_free_callback f,
                              curl_realloc_callback r,
                              curl_strdup_callback s,
                              curl_calloc_callback c);</code></pre><h2>DESCRIPTION</h2>
<p>This function works exactly as <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i> with one addition: it allows the application to set callbacks to replace the otherwise used internal memory functions.</p>
<p>If you are using libcurl from multiple threads or libcurl was built with the threaded resolver option then the callback functions must be thread-safe. The threaded resolver is a common build option to enable (and in some cases the default) so we strongly urge you to make your callback functions thread-safe.</p>
<p>All callback arguments must be set to valid function pointers. The prototypes for the given callbacks must match these:</p>
<dl> 
<dt>void *malloc_callback(size_t size);</dt> 
<dd>To replace malloc()</dd> 
<dt>void free_callback(void *ptr);</dt> 
<dd>To replace free()</dd> 
<dt>void *realloc_callback(void *ptr, size_t size);</dt> 
<dd>To replace realloc()</dd> 
<dt>char *strdup_callback(const char *str);</dt> 
<dd>To replace strdup()</dd> 
<dt>void *calloc_callback(size_t nmemb, size_t size);</dt> 
<dd>To replace calloc() <p>This function is otherwise the same as <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i>, please refer to that man page for documentation.</p> </dd>
</dl> <h2>CAUTION</h2>
<p>Manipulating these gives considerable powers to the application to severely screw things up for libcurl. Take care.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>extern void *malloc_cb(size_t);
extern void free_cb(void *);
extern void *realloc_cb(void *, size_t);
extern char *strdup_cb(const char *);
extern void *calloc_cb(size_t, size_t);
int main(void)
{
  CURLcode result;
  result = curl_global_init_mem(CURL_GLOBAL_DEFAULT, malloc_cb,
                                free_cb, realloc_cb,
                                strdup_cb, calloc_cb);
  if(result == CURLE_OK) {
    /* use libcurl, then before exiting... */
    curl_global_cleanup();
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.12.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_global_cleanup/">curl_global_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a></b>(3)</p>
