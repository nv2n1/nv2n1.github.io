---
title: "curlopt_unix_socket_path(3)"
name: "curlopt_unix_socket_path"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_unix_socket_path/"
description: "curlopt_unix_socket_path – Unix domain socket"
---

<p>CURLOPT_UNIX_SOCKET_PATH – Unix domain socket</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_UNIX_SOCKET_PATH, char *path);</code></pre><h2>DESCRIPTION</h2>
<p>Enables the use of Unix domain sockets as connection endpoint and sets the path to <i>path</i>. If <i>path</i> is NULL, then Unix domain sockets are disabled.</p>
<p>When enabled, curl connects to the Unix domain socket instead of establishing a TCP connection to the host. Since no network connection is created, curl does not resolve the DNS hostname in the URL.</p>
<p>The maximum path length on Cygwin, Linux and Solaris is 107. On other platforms it might be even less.</p>
<p>Proxy and TCP options such as <i><a href="/docs/linux/man/3-curlopt_tcp_nodelay/">CURLOPT_TCP_NODELAY</a>(3)</i> are not supported. Proxy options such as <i><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a>(3)</i> have no effect either as these are TCP-oriented, and asking a proxy server to connect to a certain Unix domain socket is not possible.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL - no Unix domain sockets are used.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_UNIX_SOCKET_PATH, &quot;/tmp/httpd.sock&quot;);
    curl_easy_setopt(curl, CURLOPT_URL, &quot;http://localhost/&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre>
<p>If you are on Linux and somehow have a need for paths larger than 107 bytes, you can use the <i>proc</i> file system to bypass the limitation:</p>

<pre>  int dirfd = open(long_directory_path_to_socket, O_DIRECTORY | O_RDONLY);
  char path[108];
  snprintf(path, sizeof(path), &quot;/proc/self/fd/%d/httpd.sock&quot;, dirfd);
  curl_easy_setopt(curl_handle, CURLOPT_UNIX_SOCKET_PATH, path);
  /* Be sure to keep dirfd valid until you discard the handle */</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.40.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_ABSTRACT_UNIX_SOCKET</b>(3), <b><a href="/docs/linux/man/3-curlopt_opensocketfunction/">CURLOPT_OPENSOCKETFUNCTION</a></b>(3), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)</p>
