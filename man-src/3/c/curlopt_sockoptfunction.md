---
title: "curlopt_sockoptfunction(3)"
name: "curlopt_sockoptfunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_sockoptfunction/"
description: "curlopt_sockoptfunction – callback for setting socket options"
---

<p>CURLOPT_SOCKOPTFUNCTION – callback for setting socket options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
typedef enum {
  CURLSOCKTYPE_IPCXN,  /* socket created for a specific IP connection */
  CURLSOCKTYPE_ACCEPT, /* socket created by accept() call */
  CURLSOCKTYPE_LAST    /* never use */
} curlsocktype;
#define CURL_SOCKOPT_OK 0
#define CURL_SOCKOPT_ERROR 1 /* causes libcurl to abort and return
                                CURLE_ABORTED_BY_CALLBACK */
#define CURL_SOCKOPT_ALREADY_CONNECTED 2
int sockopt_callback(void *clientp,
                     curl_socket_t curlfd,
                     curlsocktype purpose);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SOCKOPTFUNCTION, sockopt_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>When set, this callback function gets called by libcurl when the socket has been created, but before the connect call to allow applications to change specific socket options. The callback's <i>purpose</i> argument identifies the exact purpose for this particular socket:</p>
<p><i>CURLSOCKTYPE_IPCXN</i> for actively created connections or <i>CURLSOCKTYPE_ACCEPT</i> for FTP when the connection was setup with PORT/EPSV (in earlier versions these sockets were not passed to this callback).</p>
<p>Future versions of libcurl may support more purposes. libcurl passes the newly created socket descriptor to the callback in the <i>curlfd</i> parameter so additional setsockopt() calls can be done at the user's discretion.</p>
<p>The <i>clientp</i> pointer contains whatever user-defined value set using the <i><a href="/docs/linux/man/3-curlopt_sockoptdata/">CURLOPT_SOCKOPTDATA</a>(3)</i> function.</p>
<p>Return <i>CURL_SOCKOPT_OK</i> from the callback on success. Return <i>CURL_SOCKOPT_ERROR</i> from the callback function to signal an unrecoverable error to the library and it closes the socket and returns <i>CURLE_COULDNT_CONNECT</i> for <i>CURLSOCKTYPE_IPCXN</i> and <i>CURLE_ABORTED_BY_CALLBACK</i> for <i>CURLSOCKTYPE_ACCEPT</i>.</p>
<p>The callback function may return <i>CURL_SOCKOPT_ALREADY_CONNECTED</i> for <i>CURLSOCKTYPE_IPCXN</i>, to tell libcurl that the socket is already connected and then libcurl does no attempt to connect. This allows an application to pass in an already connected socket with <i><a href="/docs/linux/man/3-curlopt_opensocketfunction/">CURLOPT_OPENSOCKETFUNCTION</a>(3)</i> and then have this function make libcurl not attempt to connect (again).</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>/* make libcurl use the already established socket 'sockfd' */
static curl_socket_t opensocket(void *clientp,
                                curlsocktype purpose,
                                struct curl_sockaddr *address)
{
  curl_socket_t sockfd;
  sockfd = *(curl_socket_t *)clientp;
  /* the actual externally set socket is passed in via the OPENSOCKETDATA
     option */
  return sockfd;
}
static int sockopt_callback(void *clientp, curl_socket_t curlfd,
                            curlsocktype purpose)
{
  return CURL_SOCKOPT_ALREADY_CONNECTED;
}
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    int sockfd; /* our custom file descriptor */
    /* libcurl thinks that you connect to the host
     * and port that you specify in the URL option. */
    curl_easy_setopt(curl, CURLOPT_URL, &quot;http://99.99.99.99:9999&quot;);
    /* call this function to get a socket */
    curl_easy_setopt(curl, CURLOPT_OPENSOCKETFUNCTION, opensocket);
    curl_easy_setopt(curl, CURLOPT_OPENSOCKETDATA, &amp;sockfd);
    /* call this function to set options for the socket */
    curl_easy_setopt(curl, CURLOPT_SOCKOPTFUNCTION, sockopt_callback);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.16.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_opensocketfunction/">CURLOPT_OPENSOCKETFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_seekfunction/">CURLOPT_SEEKFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sockoptdata/">CURLOPT_SOCKOPTDATA</a></b>(3)</p>
