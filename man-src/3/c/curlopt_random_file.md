---
title: "curlopt_random_file(3)"
name: "curlopt_random_file"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_random_file/"
description: "curlopt_random_file – file to read random data from"
---

<p>CURLOPT_RANDOM_FILE – file to read random data from</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_RANDOM_FILE, char *path);</code></pre><h2>DESCRIPTION</h2>
<p>Deprecated option. It serves no purpose anymore.</p> <h2>DEFAULT</h2>
<p>NULL, not used</p> <h2>DEPRECATED</h2>
<p>Deprecated since 7.84.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.7</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_egdsocket/">CURLOPT_EGDSOCKET</a></b>(3)</p>
