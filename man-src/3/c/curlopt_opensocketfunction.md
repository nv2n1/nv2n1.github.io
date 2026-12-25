---
title: "curlopt_opensocketfunction(3)"
name: "curlopt_opensocketfunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_opensocketfunction/"
description: "curlopt_opensocketfunction – callback for opening socket"
---

<p>CURLOPT_OPENSOCKETFUNCTION – callback for opening socket</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
typedef enum {
  CURLSOCKTYPE_IPCXN,  /* socket created for a specific IP connection */
} curlsocktype;
struct curl_sockaddr {
  int family;
  int socktype;
  int protocol;
  unsigned int addrlen;
  struct sockaddr addr;
};
curl_socket_t opensocket_callback(void *clientp,
                                  curlsocktype purpose,
                                  struct curl_sockaddr *address);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_OPENSOCKETFUNCTION, opensocket_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>This callback function gets called by libcurl instead of the <i><a href="/docs/linux/man/2-socket/">socket</a>(2)</i> call. The callback's <i>purpose</i> argument identifies the exact purpose for this particular socket. <i>CURLSOCKTYPE_IPCXN</i> is for IP based connections and is the only purpose currently used in libcurl. Future versions of libcurl may support more purposes.</p>
<p>The <i>clientp</i> pointer contains whatever user-defined value set using the <i><a href="/docs/linux/man/3-curlopt_opensocketdata/">CURLOPT_OPENSOCKETDATA</a>(3)</i> function.</p>
<p>The callback gets the resolved peer address as the <i>address</i> argument and is allowed to modify the address or refuse to connect completely. The callback function should return the newly created socket or <i>CURL_SOCKET_BAD</i> in case no connection could be established or another error was detected. Any additional <i><a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2)</i> calls can of course be done on the socket at the user's discretion.</p>
<p>If <i>CURL_SOCKET_BAD</i> is returned by the callback then libcurl treats it as a failed connection and tries to open a socket to connect to a different IP address associated with the transfer. If there are no more addresses to try then libcurl fails the transfer with error code <i>CURLE_COULDNT_CONNECT</i>.</p>
<p>You can get the IP address that curl is opening the socket for by casting <i>address-&gt;addr</i> to <i>sockaddr_in</i> if <i>address-&gt;family</i> is <i>AF_INET</i>, or to <i>sockaddr_in6</i> if <i>address-&gt;family</i> is <i>AF_INET6</i>. For an example of how that data can be compared against refer to <i>docs/examples/block_ip.c</i>.</p>
<p>If you want to pass in a socket with an already established connection, pass the socket back with this callback and then use <i><a href="/docs/linux/man/3-curlopt_sockoptfunction/">CURLOPT_SOCKOPTFUNCTION</a>(3)</i> to signal that it already is connected.</p> <h2>DEFAULT</h2>
<p>The equivalent of this:</p>
<pre>  return socket(addr-&gt;family, addr-&gt;socktype, addr-&gt;protocol);</pre> <h2>PROTOCOLS</h2>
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
    extern int sockfd; /* the already connected one */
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
<p>Added in curl 7.17.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_closesocketfunction/">CURLOPT_CLOSESOCKETFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_opensocketfunction/">CURLOPT_OPENSOCKETFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sockoptfunction/">CURLOPT_SOCKOPTFUNCTION</a></b>(3)</p>
