---

title: "curl_multi_info_read(3)"
name: "curl_multi_info_read"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_info_read/"
description: "curl_multi_info_read – read multi stack information"
---

<p>curl_multi_info_read – read multi stack information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMsg *curl_multi_info_read(CURLM *multi_handle, int *msgs_in_queue);</code></pre><h2>DESCRIPTION</h2>
<p>Ask the multi handle if there are any messages from the individual transfers. Messages may include information such as an error code from the transfer or the fact that a transfer is completed. More details on these should be written down as well.</p>
<p>Repeated calls to this function returns a new struct each time, until a NULL is returned as a signal that there is no more to get at this point. The integer pointed to with <i>msgs_in_queue</i> contains the number of remaining messages after this function was called.</p>
<p>When you fetch a message using this function, it is removed from the internal queue so calling this function again does not return the same message again. It instead returns new messages at each new invoke until the queue is emptied.</p>
<p><b>WARNING:</b> The data the returned pointer points to does not survive calling <i><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a>(3)</i>, <i><a href="/docs/linux/man/3-curl_multi_remove_handle/">curl_multi_remove_handle</a>(3)</i> or <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i>.</p>
<p>The <i>CURLMsg</i> struct is simple and only contains basic information. If more involved information is wanted, the particular &quot;easy handle&quot; is present in that struct and can be used in subsequent regular <i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> calls (or similar):</p>

<pre>struct CURLMsg {
  CURLMSG msg;       /* what this message means */
  CURL *easy_handle; /* the handle it concerns */
  union {
    void *whatever;    /* message-specific data */
    CURLcode result;   /* return code for transfer */
  } data;
};</pre>
<p>When <b>msg</b> is <i>CURLMSG_DONE</i>, the message identifies a transfer that is done, and then <b>result</b> contains the return code for the easy handle that completed.</p>
<p>At this point, there are no other <b>msg</b> types defined.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLM *multi = curl_multi_init();
  CURL *curl = curl_easy_init();
  if(curl) {
    struct CURLMsg *m;
    /* call curl_multi_perform or curl_multi_socket_action first, then loop
       through and check if there are any transfers that have completed */
    do {
      int msgq = 0;
      m = curl_multi_info_read(multi, &amp;msgq);
      if(m &amp;&amp; (m-&gt;msg == CURLMSG_DONE)) {
        CURL *e = m-&gt;easy_handle;
        /* m-&gt;data.result holds the error code for the transfer */
        curl_multi_remove_handle(multi, e);
        curl_easy_cleanup(e);
      }
    } while(m);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.6</p> <h2>RETURN VALUE</h2>
<p>A pointer to a filled-in struct, or NULL if it failed or ran out of structs. It also writes the number of messages left in the queue (after this read) in the integer the second argument points to.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_init/">curl_multi_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a></b>(3)</p>
