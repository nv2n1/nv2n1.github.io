---
title: "curl_multi_get_handles(3)"
name: "curl_multi_get_handles"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_get_handles/"
description: "curl_multi_get_handles – return all added easy handles"
---

<p>curl_multi_get_handles – return all added easy handles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURL **curl_multi_get_handles(CURLM *multi_handle);</code></pre><h2>DESCRIPTION</h2>
<p>Returns an array with pointers to all added easy handles. The end of the list is marked with a NULL pointer.</p>
<p>Even if there is not a single easy handle added, this still returns an array but with only a single NULL pointer entry.</p>
<p>The returned array contains all the handles that are present at the time of the call. As soon as a handle has been removed from or a handle has been added to the multi handle after the handle array was returned, the two data points are out of sync.</p>
<p>The order of the easy handles within the array is not guaranteed.</p>
<p>The returned array may not be overwritten and must be freed with a call to <i><a href="/docs/linux/man/3-curl_free/">curl_free</a>(3)</i> after use.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  /* init a multi stack */
  CURLM *multi = curl_multi_init();
  CURL *curl = curl_easy_init();
  if(curl) {
    /* add the transfer */
    curl_multi_add_handle(multi, curl);
    /* extract all added handles */
    CURL **list = curl_multi_get_handles(multi);
    if(list) {
      int i;
      /* remove all added handles */
      for(i = 0; list[i]; i++) {
        curl_multi_remove_handle(multi, list[i]);
      }
      curl_free(list);
    }
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.4.0</p> <h2>RETURN VALUE</h2>
<p>Returns NULL on failure. Otherwise it returns a pointer to an allocated array.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_multi_add_handle/">curl_multi_add_handle</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_init/">curl_multi_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_remove_handle/">curl_multi_remove_handle</a></b>(3)</p>
