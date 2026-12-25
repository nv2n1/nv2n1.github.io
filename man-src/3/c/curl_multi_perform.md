---

title: "curl_multi_perform(3)"
name: "curl_multi_perform"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_perform/"
description: "curl_multi_perform – run all transfers until it would block"
---

<p>curl_multi_perform – run all transfers until it would block</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_perform(CURLM *multi_handle, int *running_handles);</code></pre><h2>DESCRIPTION</h2>
<p>This function performs transfers on all the added handles that need attention in a non-blocking fashion. The easy handles have previously been added to the multi handle with <i><a href="/docs/linux/man/3-curl_multi_add_handle/">curl_multi_add_handle</a>(3)</i>.</p>
<p>When an application has found out there is data available for the multi_handle or a timeout has elapsed, the application should call this function to read/write whatever there is to read or write right now etc. <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i> returns as soon as the reads/writes are done. This function does not require that there actually is any data available for reading or that data can be written, it can be called as a precaution. It stores the number of handles that still transfer data in the second argument's integer-pointer.</p>
<p>If the amount of <i>running_handles</i> is changed from the previous call (or is less than the amount of easy handles you have added to the multi handle), you know that there is one or more transfers less &quot;running&quot;. You can then call <i><a href="/docs/linux/man/3-curl_multi_info_read/">curl_multi_info_read</a>(3)</i> to get information about each individual completed transfer, and that returned info includes CURLcode and more. If an added handle fails quickly, it may never be counted as a running_handle. You could use <i><a href="/docs/linux/man/3-curl_multi_info_read/">curl_multi_info_read</a>(3)</i> to track actual status of the added handles in that case.</p>
<p>When <i>running_handles</i> is set to zero (0) on the return of this function, there is no longer any transfers in progress.</p>
<p>When this function returns error, the state of all transfers are uncertain and they cannot be continued. <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i> should not be called again on the same multi handle after an error has been returned, unless first removing all the handles and adding new ones.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  int still_running;
  CURLM *multi = curl_multi_init();
  CURL *curl = curl_easy_init();
  if(curl) {
    curl_multi_add_handle(multi, curl);
    for(;;) {
      CURLMcode mresult = curl_multi_perform(multi, &amp;still_running);
      if(mresult != CURLM_OK) {
        fprintf(stderr, &quot;curl_multi_perform() failed, code %d.\n&quot;,
                (int)mresult);
        break;
      }
      if(!still_running) {
        break;
      }
      /* wait for activity, timeout or &quot;nothing&quot; */
      mresult = curl_multi_poll(multi, NULL, 0, 1000, NULL);
      if(mresult != CURLM_OK) {
        fprintf(stderr, &quot;curl_multi_poll() failed, code %d.\n&quot;, (int)mresult);
        break;
      }
    } /* if there are still transfers, loop */
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.6</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p>
<p>This function returns errors regarding the whole multi stack. Problems on individual transfers may have occurred even when this function returns <i>CURLM_OK</i>. Use <i><a href="/docs/linux/man/3-curl_multi_info_read/">curl_multi_info_read</a>(3)</i> to figure out how individual transfers did.</p> <h2>TYPICAL USAGE</h2>
<p>Most applications use <i>curl_multi_poll(3)</i> to make libcurl wait for activity on any of the ongoing transfers. As soon as one or more file descriptor has activity or the function times out, the application calls <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_multi_add_handle/">curl_multi_add_handle</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_fdset/">curl_multi_fdset</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_info_read/">curl_multi_info_read</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_init/">curl_multi_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_wait/">curl_multi_wait</a></b>(3), <b><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a></b>(3)</p>
