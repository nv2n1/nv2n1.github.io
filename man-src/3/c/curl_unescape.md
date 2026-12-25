---

title: "curl_unescape(3)"
name: "curl_unescape"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_unescape/"
description: "curl_unescape – URL decode a string"
---

<p>curl_unescape – URL decode a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
char *curl_unescape(const char *input, int length);</code></pre><h2>DESCRIPTION</h2>
<p>Deprecated. Use <i><a href="/docs/linux/man/3-curl_easy_unescape/">curl_easy_unescape</a>(3)</i> instead.</p>
<p>This function converts the URL encoded string <b>input</b> to a &quot;plain string&quot; and return that as a new allocated string. All input characters that are URL encoded (%XX where XX is a two-digit hexadecimal number) are converted to their plain text versions. Although not constrained by its type, the returned data may not be altered.</p>
<p>If the <b>length</b> argument is set to 0, <i><a href="/docs/linux/man/3-curl_unescape/">curl_unescape</a>(3)</i> calls strlen() on <b>input</b> to find out the size.</p>
<p>You must <i><a href="/docs/linux/man/3-curl_free/">curl_free</a>(3)</i> the returned string when you are done with it.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    char *decoded = curl_unescape(&quot;%63%75%72%6c&quot;, 12);
    if(decoded) {
      /* do not assume printf() works on the decoded data */
      printf(&quot;Decoded: &quot;);
      /* ... */
      curl_free(decoded);
    }
  }
}</pre> <h2>DEPRECATED</h2>
<p>Since 7.15.4, <i><a href="/docs/linux/man/3-curl_easy_unescape/">curl_easy_unescape</a>(3)</i> should be used. This function might be removed in a future release.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>A pointer to a null-terminated string or NULL if it failed.</p> <h2>SEE ALSO</h2>
<p><b>RFC</b>2396, <b><a href="/docs/linux/man/3-curl_easy_escape/">curl_easy_escape</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_unescape/">curl_easy_unescape</a></b>(3), <b><a href="/docs/linux/man/3-curl_free/">curl_free</a></b>(3)</p>
