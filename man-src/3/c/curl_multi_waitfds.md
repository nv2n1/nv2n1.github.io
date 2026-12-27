---
title: "curl_multi_waitfds(3)"
name: "curl_multi_waitfds"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_waitfds/"
description: "curl_multi_waitfds – extract file descriptor information from a multi handle"
---

<p>curl_multi_waitfds – extract file descriptor information from a multi handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
#include &lt;stdlib.h&gt;
CURLMcode curl_multi_waitfds(CURLM *multi,
                             struct curl_waitfd *ufds,
                             unsigned int size,
                             unsigned int *fd_count);</code></pre><h2>DESCRIPTION</h2>
<p>This function extracts <i>curl_waitfd</i> structures which are similar to <i><a href="/docs/linux/man/2-poll/">poll</a>(2)</i>'s <i>pollfd</i> structure from a given multi_handle.</p>
<p>These structures can be used for polling on multi_handle file descriptors in a fashion similar to <i>curl_multi_poll(3)</i>. The <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i> function should be called as soon as one of them is ready to be read from or written to.</p>
<p>libcurl fills provided <i>ufds</i> array up to the <i>size</i>. If a number of descriptors used by the multi_handle is greater than the <i>size</i> parameter then libcurl returns CURLM_OUT_OF_MEMORY error.</p>
<p>If the <i>fd_count</i> argument is not a null pointer, it points to a variable that on return specifies the number of descriptors used by the multi_handle to be checked for being ready to read or write.</p>
<p>The client code can pass <i>size</i> equal to zero to get the number of the descriptors and allocate appropriate storage for them to be used in a subsequent function call. In this case, <i>fd_count</i> receives a number greater than or equal to the number of descriptors.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>#include &lt;stdlib.h&gt;
int main(void)
{
  CURLMcode mresult;
  struct curl_waitfd *ufds;
  CURLM *multi = curl_multi_init();
  do {
    /* call curl_multi_perform() */
    /* get the count of file descriptors from the transfers */
    unsigned int fd_count = 0;
    mresult = curl_multi_waitfds(multi, NULL, 0, &amp;fd_count);
    if(mresult != CURLM_OK) {
      fprintf(stderr, &quot;curl_multi_waitfds() failed, code %d.\n&quot;, mresult);
      break;
    }
    if(!fd_count)
      continue; /* no descriptors yet */
    /* allocate storage for our descriptors */
    ufds = malloc(fd_count * sizeof(struct curl_waitfd));
    /* get wait descriptors from the transfers and put them into array. */
    mresult = curl_multi_waitfds(multi, ufds, fd_count, &amp;fd_count);
    if(mresult != CURLM_OK) {
      fprintf(stderr, &quot;curl_multi_waitfds() failed, code %d.\n&quot;, mresult);
      free(ufds);
      break;
    }
    /* Do polling on descriptors in ufds */
    free(ufds);
  } while(!mresult);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.8.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_multi_fdset/">curl_multi_fdset</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a></b>(3), <b>curl_multi_poll</b>(3), <b><a href="/docs/linux/man/3-curl_multi_wait/">curl_multi_wait</a></b>(3)</p>
