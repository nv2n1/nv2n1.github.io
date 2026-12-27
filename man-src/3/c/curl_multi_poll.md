---
title: "curl_multi_poll(3)"
name: "curl_multi_poll"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_poll/"
description: "curl_multi_poll – poll on all easy handles in a multi handle"
---

<p>curl_multi_poll – poll on all easy handles in a multi handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_poll(CURLM *multi_handle,
                          struct curl_waitfd extra_fds[],
                          unsigned int extra_nfds,
                          int timeout_ms,
                          int *numfds);</code></pre><h2>DESCRIPTION</h2>
<p><i>curl_multi_poll(3)</i> polls all file descriptors used by the curl easy handles contained in the given multi handle set. It blocks until activity is detected on at least one of the handles or <i>timeout_ms</i> has passed. Alternatively, if the multi handle has a pending internal timeout that has a shorter expiry time than <i>timeout_ms</i>, that shorter time is used instead to make sure timeout accuracy is reasonably kept.</p>
<p>The calling application may pass additional curl_waitfd structures which are similar to <i><a href="/docs/linux/man/2-poll/">poll</a>(2)</i>'s <i>pollfd</i> structure to be waited on in the same call.</p>
<p>On completion, if <i>numfds</i> is non-NULL, it gets populated with the total number of file descriptors on which interesting events occurred. This number can include both libcurl internal descriptors as well as descriptors provided in <i>extra_fds</i>.</p>
<p>The <i>curl_multi_wakeup(3)</i> function can be used from another thread to wake up this function and return faster. This is one of the details that makes this function different than <i><a href="/docs/linux/man/3-curl_multi_wait/">curl_multi_wait</a>(3)</i> which cannot be woken up this way.</p>
<p>If no extra file descriptors are provided and libcurl has no file descriptor to offer to wait for, this function instead waits during <i>timeout_ms</i> milliseconds (or shorter if an internal timer indicates so). This is the other detail that makes this function different than <i><a href="/docs/linux/man/3-curl_multi_wait/">curl_multi_wait</a>(3)</i>.</p>
<p>This function is encouraged to be used instead of <a href="/docs/linux/man/3-select/">select</a>(3) when using the multi interface to allow applications to easier circumvent the common problem with 1024 maximum file descriptors.</p> <h2>curl_waitfd</h2>
<pre>struct curl_waitfd {
  curl_socket_t fd;
  short events;
  short revents;
};</pre>
<dl> 
<dt>CURL_WAIT_POLLIN</dt> 
<dd>Bit flag to curl_waitfd.events indicating the socket should poll on read events such as new data received.</dd> 
<dt>CURL_WAIT_POLLPRI</dt> 
<dd>Bit flag to curl_waitfd.events indicating the socket should poll on high priority read events such as out of band data.</dd> 
<dt>CURL_WAIT_POLLOUT</dt> 
<dd>Bit flag to curl_waitfd.events indicating the socket should poll on write events such as the socket being clear to write without blocking.</dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>extern void handle_fd(int);
int main(void)
{
  CURL *easy_handle;
  CURLM *multi_handle;
  int still_running = 0;
  int myfd = 2; /* this is our own file descriptor */
  multi_handle = curl_multi_init();
  easy_handle = curl_easy_init();
  /* add the individual easy handle */
  curl_multi_add_handle(multi_handle, easy_handle);
  do {
    CURLMcode mresult;
    int numfds;
    mresult = curl_multi_perform(multi_handle, &amp;still_running);
    if(mresult == CURLM_OK) {
      struct curl_waitfd myown;
      myown.fd = myfd;
      myown.events = CURL_WAIT_POLLIN; /* wait for input */
      myown.revents = 0; /* clear it */
      /* wait for activity on curl's descriptors or on our own,
         or timeout */
      mresult = curl_multi_poll(multi_handle, &amp;myown, 1, 1000, &amp;numfds);
      if(myown.revents) {
        /* did our descriptor receive an event? */
        handle_fd(myfd);
      }
    }
    if(mresult != CURLM_OK) {
      fprintf(stderr, &quot;curl_multi failed, code %d.\n&quot;, mresult);
      break;
    }
  } while(still_running);
  curl_multi_remove_handle(multi_handle, easy_handle);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.66.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_multi_fdset/">curl_multi_fdset</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_wait/">curl_multi_wait</a></b>(3), <b>curl_multi_wakeup</b>(3)</p>
