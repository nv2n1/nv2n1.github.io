---
title: "CURLOPT_ABSTRACT_UNIX_SOCKET(3)"
name: "curlopt_abstract_unix_socket"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_abstract_unix_socket/"
description: "CURLOPT_ABSTRACT_UNIX_SOCKET – abstract Unix domain socket"
---

<p>CURLOPT_ABSTRACT_UNIX_SOCKET – abstract Unix domain socket</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ABSTRACT_UNIX_SOCKET,
                          char *path);</code></pre><h2>DESCRIPTION</h2>
<p>Enables the use of an abstract Unix domain socket instead of establishing a TCP connection to a host. The parameter should be a char * to a null-terminated string holding the path of the socket. The path is set to <i>path</i> prefixed by a NULL byte. This is the convention for abstract sockets, however it should be stressed that the path passed to this function should not contain a leading NULL byte.</p>
<p>On non-supporting platforms, the abstract address is interpreted as an empty string and fails gracefully, generating a runtime error.</p>
<p>This option shares the same semantics as <i><a href="/docs/linux/man/3-curlopt_unix_socket_path/">CURLOPT_UNIX_SOCKET_PATH</a>(3)</i> in which documentation more details can be found. Internally, these two options share the same storage and therefore only one of them can be set per handle.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_ABSTRACT_UNIX_SOCKET, &quot;/tmp/foo.sock&quot;);
    curl_easy_setopt(curl, CURLOPT_URL, &quot;http://localhost/&quot;);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.53.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_unix_socket_path/">CURLOPT_UNIX_SOCKET_PATH</a></b>(3), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)</p>
