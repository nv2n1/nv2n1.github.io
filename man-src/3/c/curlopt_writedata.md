---
title: "curlopt_writedata(3)"
name: "curlopt_writedata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_writedata/"
description: "curlopt_writedata – pointer passed to the write callback"
---

<p>CURLOPT_WRITEDATA – pointer passed to the write callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_WRITEDATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>A data <i>pointer</i> to pass to the write callback. If you use the <i><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a>(3)</i> option, this is the pointer you get in that callback's fourth and last argument. If you do not use a write callback, you must make <i>pointer</i> a 'FILE <i>' (cast to 'void </i>') as libcurl passes this to <i><a href="/docs/linux/man/3-fwrite/">fwrite</a>(3)</i> when writing data.</p>
<p>The internal <i><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a>(3)</i> writes the data to the FILE * given with this option, or to stdout if this option has not been set.</p>
<p>If you are using libcurl as a Windows DLL, you must also use <i><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a>(3)</i> if you set this option or you might experience crashes.</p> <h2>DEFAULT</h2>
<p>stdout</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<p>A common technique is to use the write callback to store the incoming data into a dynamically growing allocated buffer, and then this <i><a href="/docs/linux/man/3-curlopt_writedata/">CURLOPT_WRITEDATA</a>(3)</i> is used to point to a struct or the buffer to store data in. Like in the <i>getinmemory</i> example: https://curl.se/libcurl/c/getinmemory.html</p> <h2>HISTORY</h2>
<p>This option was formerly known as CURLOPT_FILE, the name <i><a href="/docs/linux/man/3-curlopt_writedata/">CURLOPT_WRITEDATA</a>(3)</i> was added in 7.9.7.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.7</p> <h2>RETURN VALUE</h2>
<p>This returns CURLE_OK.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_headerdata/">CURLOPT_HEADERDATA</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_readdata/">CURLOPT_READDATA</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a></b>(3)</p>
