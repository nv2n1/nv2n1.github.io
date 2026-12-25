---

title: "curl_easy_unescape(3)"
name: "curl_easy_unescape"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_unescape/"
description: "curl_easy_unescape – URL decode a string"
---

<p>curl_easy_unescape – URL decode a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
char *curl_easy_unescape(CURL *curl, const char *input,
                         int inlength, int *outlength);</code></pre><h2>DESCRIPTION</h2>
<p>This function converts the URL encoded string <b>input</b> to a &quot;plain string&quot; and returns that in an allocated memory area. All input characters that are URL encoded (%XX where XX is a two-digit hexadecimal number) are converted to their binary versions. Although not constrained by its type, the returned data may not be altered.</p>
<p>If the <b>length</b> argument is set to 0 (zero), <i><a href="/docs/linux/man/3-curl_easy_unescape/">curl_easy_unescape</a>(3)</i> uses strlen() on <b>input</b> to find out the size.</p>
<p>If <b>outlength</b> is non-NULL, the function writes the length of the returned string in the integer it points to. This allows proper handling even for strings containing %00. Since this is a pointer to an <i>int</i> type, it can only return a value up to <i>INT_MAX</i> so no longer string can be returned in this parameter.</p>
<p>Since 7.82.0, the <b>curl</b> parameter is ignored. Prior to that there was per-handle character conversion support for some old operating systems such as TPF, but it was otherwise ignored.</p>
<p>You must <i><a href="/docs/linux/man/3-curl_free/">curl_free</a>(3)</i> the returned string when you are done with it.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    int decodelen;
    char *decoded = curl_easy_unescape(curl, &quot;%63%75%72%6c&quot;, 12, &amp;decodelen);
    if(decoded) {
      /* do not assume printf() works on the decoded data */
      printf(&quot;Decoded: &quot;);
      /* ... */
      curl_free(decoded);
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.4</p> <h2>RETURN VALUE</h2>
<p>A pointer to a null-terminated string or NULL if it failed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_escape/">curl_easy_escape</a></b>(3), <b>curl_url_get</b>(3)</p>
