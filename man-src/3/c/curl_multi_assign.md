---

title: "curl_multi_assign(3)"
name: "curl_multi_assign"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_assign/"
description: "curl_multi_assign – set data to associate with an internal socket"
---

<p>curl_multi_assign – set data to associate with an internal socket</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_assign(CURLM *multi_handle, curl_socket_t sockfd,
                            void *sockptr);</code></pre><h2>DESCRIPTION</h2>
<p>This function creates an association in the multi handle between the given socket and a private pointer of the application. This is designed for <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i> uses.</p>
<p>When set, the <i>sockptr</i> pointer is passed to all future socket callbacks for the specific <i>sockfd</i> socket.</p>
<p>If the given <i>sockfd</i> is not already in use by libcurl, this function returns an error.</p>
<p>libcurl only keeps one single pointer associated with a socket, so calling this function several times for the same socket makes the last set pointer get used.</p>
<p>It is acceptable to call this function from your multi callback functions.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLM *multi = curl_multi_init();
  int private = 123;
  curl_socket_t fd = 0; /* file descriptor to associate our data with */
  /* make our struct pointer associated with socket fd */
  CURLMcode mresult = curl_multi_assign(multi, fd, &amp;private);
  if(mresult)
    printf(&quot;error: %s\n&quot;, curl_multi_strerror(mresult));
}</pre> <h2>TYPICAL USAGE</h2>
<p>In a typical application you allocate a struct or at least use some kind of semi-dynamic data for each socket that we must wait for action on when using the <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i> approach.</p>
<p>When our socket-callback gets called by libcurl and we get to know about yet another socket to wait for, we can use <i><a href="/docs/linux/man/3-curl_multi_assign/">curl_multi_assign</a>(3)</i> to point out the particular data so that when we get updates about this same socket again, we do not have to find the struct associated with this socket by ourselves.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.5</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a></b>(3)</p>
