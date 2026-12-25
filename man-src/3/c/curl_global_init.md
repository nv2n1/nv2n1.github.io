---

title: "curl_global_init(3)"
name: "curl_global_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_global_init/"
description: "curl_global_init – global libcurl initialization"
---

<p>curl_global_init – global libcurl initialization</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_global_init(long flags);</code></pre><h2>DESCRIPTION</h2>
<p>This function sets up the program environment that libcurl needs. Think of it as an extension of the library loader.</p>
<p>This function must be called at least once within a program (a program is all the code that shares a memory space) before the program calls any other function in libcurl. The environment it sets up is constant for the life of the program and is the same for every program, so multiple calls have the same effect as one call.</p>
<p>The flags option is a bit pattern that tells libcurl exactly what features to init, as described below. Set the desired bits by ORing the values together. In normal operation, you must specify CURL_GLOBAL_ALL. Do not use any other value unless you are familiar with it and mean to control internal operations of libcurl.</p>
<p>This function is thread-safe on most platforms. Then <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i> has the <i>threadsafe</i> feature set (added in 7.84.0).</p>
<p>If this is not thread-safe (the bit mentioned above is not set), you must not call this function when any other thread in the program (i.e. a thread sharing the same memory) is running. This does not only mean other threads that use libcurl. Because <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i> calls functions of other libraries that are similarly thread-unsafe, it could conflict with any other thread that uses these other libraries.</p>
<p>If you are initializing libcurl from a Windows DLL you should not initialize it from <i>DllMain</i> or a static initializer because Windows holds the loader lock during that time and it could cause a deadlock.</p>
<p>See the description in <i><a href="/docs/linux/man/3-libcurl/">libcurl</a>(3)</i> of global environment requirements for details of how to use this function.</p> <h2>FLAGS</h2>
<dl> 
<dt>CURL_GLOBAL_ALL</dt> 
<dd>Initialize everything possible. This sets all known bits except <b>CURL_GLOBAL_ACK_EINTR</b>.</dd> 
<dt>CURL_GLOBAL_SSL</dt> 
<dd>(This flag's presence or absence serves no meaning since 7.57.0. The description below is for older libcurl versions.) <p>Initialize SSL.</p> <p>The implication here is that if this bit is not set, the initialization of the SSL layer needs to be done by the application or at least outside of libcurl. The exact procedure how to do SSL initialization depends on the TLS backend libcurl uses.</p> <p>Doing TLS based transfers without having the TLS layer initialized may lead to unexpected behaviors.</p> </dd> 
<dt>CURL_GLOBAL_WIN32</dt> 
<dd>Initialize the Win32 socket libraries. <p>The implication here is that if this bit is not set, the initialization of Winsock has to be done by the application or you risk getting undefined behaviors. This option exists for when the initialization is handled outside of libcurl so there is no need for libcurl to do it again.</p> </dd> 
<dt>CURL_GLOBAL_NOTHING</dt> 
<dd>Initialize nothing extra. This sets no bit.</dd> 
<dt>CURL_GLOBAL_DEFAULT</dt> 
<dd>A sensible default. It initializes both SSL and Win32. Right now, this equals the functionality of the <b>CURL_GLOBAL_ALL</b> mask.</dd> 
<dt>CURL_GLOBAL_ACK_EINTR</dt> 
<dd>This bit has no point since 7.69.0 but its behavior is instead the default. <p>Before 7.69.0: when this flag is set, curl acknowledges EINTR condition when connecting or when waiting for data. Otherwise, curl waits until full timeout elapses.</p> </dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLcode result;
  result = curl_global_init(CURL_GLOBAL_DEFAULT);
  if(result == CURLE_OK) {
    /* use libcurl, then before exiting... */
    curl_global_cleanup();
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.8</p> <h2>RETURN VALUE</h2>
<p>If this function returns non-zero, something went wrong and you cannot use the other curl functions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_global_cleanup/">curl_global_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_global_init_mem/">curl_global_init_mem</a></b>(3), <b>curl_global_sslset</b>(3), <b>curl_global_trace</b>(3), <b><a href="/docs/linux/man/3-libcurl/">libcurl</a></b>(3)</p>
