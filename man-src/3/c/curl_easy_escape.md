---

title: "curl_easy_escape(3)"
name: "curl_easy_escape"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_escape/"
description: "curl_easy_escape – URL encode a string"
---

<p>curl_easy_escape – URL encode a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
char *curl_easy_escape(CURL *curl, const char *string, int length);</code></pre><h2>DESCRIPTION</h2>
<p>This function converts the given input <i>string</i> to a URL encoded string and returns that as a new allocated string. All input characters that are not a-z, A-Z, 0-9, '-', '.', '_' or '~' are converted to their &quot;URL escaped&quot; version (<b>%NN</b> where <b>NN</b> is a two-digit hexadecimal number). Although not constrained by its type, the returned string may not be altered.</p>
<p>If <i>length</i> is set to 0 (zero), <i><a href="/docs/linux/man/3-curl_easy_escape/">curl_easy_escape</a>(3)</i> uses strlen() on the input <i>string</i> to find out the size.</p>
<p>You must <i><a href="/docs/linux/man/3-curl_free/">curl_free</a>(3)</i> the returned string when you are done with it.</p> <h2>ENCODING</h2>
<p>libcurl is typically not aware of, nor does it care about, character encodings. <i><a href="/docs/linux/man/3-curl_easy_escape/">curl_easy_escape</a>(3)</i> encodes the data byte-by-byte into the URL encoded version without knowledge or care for what particular character encoding the application or the receiving server may assume that the data uses.</p>
<p>The caller of <i><a href="/docs/linux/man/3-curl_easy_escape/">curl_easy_escape</a>(3)</i> must make sure that the data passed in to the function is encoded correctly.</p> <h2>URLs</h2>
<p>URLs are by definition <i>URL encoded</i>. To create a proper URL from a set of components that may not be URL encoded already, you cannot URL encode the entire URL string with <i><a href="/docs/linux/man/3-curl_easy_escape/">curl_easy_escape</a>(3)</i>, because it then also converts colons, slashes and other symbols that you probably want untouched.</p>
<p>To create a proper URL from strings that are not already URL encoded, we recommend using libcurl's URL API: set the pieces with <i>curl_url_set(3)</i> and get the final correct URL with <i>curl_url_get(3)</i>.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    char *output = curl_easy_escape(curl, &quot;data to convert&quot;, 15);
    if(output) {
      printf(&quot;Encoded: %s\n&quot;, output);
      curl_free(output);
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>Since 7.82.0, the <b>curl</b> parameter is ignored. Prior to that there was per-handle character conversion support for some old operating systems such as TPF, but it was otherwise ignored.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.4</p> <h2>RETURN VALUE</h2>
<p>A pointer to a null-terminated string or NULL if it failed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_unescape/">curl_easy_unescape</a></b>(3), <b>curl_url_get</b>(3), <b>curl_url_set</b>(3)</p>
