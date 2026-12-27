---
title: "CURLOPT_SSH_COMPRESSION(3)"
name: "curlopt_ssh_compression"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssh_compression/"
description: "CURLOPT_SSH_COMPRESSION – enable SSH compression"
---

<p>CURLOPT_SSH_COMPRESSION – enable SSH compression</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSH_COMPRESSION, long enable);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter set to 1L to enable or 0L to disable.</p>
<p>Enables built-in SSH compression. This is a request, not an order; the server may or may not do it.</p> <h2>DEFAULT</h2>
<p>0, disabled</p> <h2>PROTOCOLS</h2>
<p>This functionality affects scp and sftp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;sftp://example.com&quot;);
    /* enable built-in compression */
    curl_easy_setopt(curl, CURLOPT_SSH_COMPRESSION, 1L);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.56.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_accept_encoding/">CURLOPT_ACCEPT_ENCODING</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_transfer_encoding/">CURLOPT_TRANSFER_ENCODING</a></b>(3)</p>
