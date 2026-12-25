---

title: "curl_global_cleanup(3)"
name: "curl_global_cleanup"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_global_cleanup/"
description: "curl_global_cleanup – global libcurl cleanup"
---

<p>curl_global_cleanup – global libcurl cleanup</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
void curl_global_cleanup(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function releases resources acquired by <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i>.</p>
<p>You should call <i><a href="/docs/linux/man/3-curl_global_cleanup/">curl_global_cleanup</a>(3)</i> once for each call you make to <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i>, after you are done using libcurl.</p>
<p>This function is thread-safe since libcurl 7.84.0 if <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i> has the CURL_VERSION_THREADSAFE feature bit set (most platforms).</p>
<p>If this is not thread-safe, you must not call this function when any other thread in the program (i.e. a thread sharing the same memory) is running. This does not only mean other threads that use libcurl. Because <i><a href="/docs/linux/man/3-curl_global_cleanup/">curl_global_cleanup</a>(3)</i> calls functions of other libraries that are similarly thread-unsafe, it could conflict with any other thread that uses these other libraries.</p>
<p>See the description in <i><a href="/docs/linux/man/3-libcurl/">libcurl</a>(3)</i> of global environment requirements for details of how to use this function.</p> <h2>CAUTION</h2>
<p><i><a href="/docs/linux/man/3-curl_global_cleanup/">curl_global_cleanup</a>(3)</i> does not block waiting for any libcurl-created threads to terminate (such as threads used for name resolving). If a module containing libcurl is dynamically unloaded while libcurl-created threads are still running then your program may crash or other corruption may occur. We recommend you do not run libcurl from any module that may be unloaded dynamically. This behavior may be addressed in the future.</p>
<p>libcurl may not be able to fully clean up after multi-threaded OpenSSL depending on how OpenSSL was built and loaded as a library. It is possible in some rare circumstances a memory leak could occur unless you implement your own OpenSSL thread cleanup. Refer to <i>libcurl-thread(3)</i>.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  curl_global_init(CURL_GLOBAL_DEFAULT);
  /* use libcurl, then before exiting... */
  curl_global_cleanup();
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.8</p> <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a></b>(3), <b><a href="/docs/linux/man/3-libcurl/">libcurl</a></b>(3), <b>libcurl-thread</b>(3)</p>
