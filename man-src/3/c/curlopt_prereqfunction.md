---
title: "CURLOPT_PREREQFUNCTION(3)"
name: "curlopt_prereqfunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_prereqfunction/"
description: "CURLOPT_PREREQFUNCTION – user callback called when a connection has been established, but before a request has been made."
---

<p>CURLOPT_PREREQFUNCTION – user callback called when a connection has been established, but before a request has been made.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
/* These are the return codes for the pre-request callback. */
#define CURL_PREREQFUNC_OK 0
#define CURL_PREREQFUNC_ABORT 1 /* fail the entire transfer */
int prereq_callback(void *clientp,
                    char *conn_primary_ip,
                    char *conn_local_ip,
                    int conn_primary_port,
                    int conn_local_port);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PREREQFUNCTION, prereq_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>This function gets called by libcurl after a connection has been established or a connection has been reused (including any SSL handshaking), but before any request is actually made on the connection. For example, for HTTP, this callback is called once a connection has been established to the server, but before a GET/HEAD/POST/etc request has been sent.</p>
<p>This function may be called multiple times if redirections are enabled and are being followed (see <i><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a>(3)</i>).</p>
<p>The callback function must return <i>CURL_PREREQFUNC_OK</i> on success, or <i>CURL_PREREQFUNC_ABORT</i> to cause the transfer to fail with result <i>CURLE_ABORTED_BY_CALLBACK</i>.</p>
<p>This function is passed the following arguments:</p>
<dl> 
<dt>conn_primary_ip</dt> 
<dd>A pointer to a null-terminated C string containing the primary IP of the remote server established with this connection. For FTP, this is the IP for the control connection. IPv6 addresses are represented without surrounding brackets.</dd> 
<dt>conn_local_ip</dt> 
<dd>A pointer to a null-terminated C string containing the originating IP for this connection. IPv6 addresses are represented without surrounding brackets.</dd> 
<dt>conn_primary_port</dt> 
<dd>The primary port number on the remote server established with this connection. For FTP, this is the port for the control connection. This can be a TCP or a UDP port number depending on the protocol.</dd> 
<dt>conn_local_port</dt> 
<dd>The originating port number for this connection. This can be a TCP or a UDP port number depending on the protocol.</dd> 
<dt>clientp</dt> 
<dd>The pointer you set with <i>CURLOPT_PREREQDATA(3)</i>.</dd>
</dl> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>struct priv {
  void *custom;
};
static int prereq_callback(void *clientp,
                           char *conn_primary_ip,
                           char *conn_local_ip,
                           int conn_primary_port,
                           int conn_local_port)
{
  printf(&quot;Connection made to %s:%d\n&quot;, conn_primary_ip, conn_primary_port);
  return CURL_PREREQFUNC_OK;
}
int main(void)
{
  struct priv prereq_data;
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_PREREQFUNCTION, prereq_callback);
    curl_easy_setopt(curl, CURLOPT_PREREQDATA, &amp;prereq_data);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.80.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_PRIMARY_IP</b>(3), <b>CURLINFO_PRIMARY_PORT</b>(3), <b>CURLOPT_PREREQDATA</b>(3)</p>
