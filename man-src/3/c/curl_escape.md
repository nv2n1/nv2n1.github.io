---

title: "curl_escape(3)"
name: "curl_escape"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_escape/"
description: "curl_escape – URL encode a string"
---

<p>curl_escape – URL encode a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
char *curl_escape(const char *string, int length);</code></pre><h2>DESCRIPTION</h2>
<p>Obsolete function. Use <i><a href="/docs/linux/man/3-curl_easy_escape/">curl_easy_escape</a>(3)</i> instead.</p>
<p>This function converts the given input <b>string</b> to a URL encoded string and return that as a new allocated string. All input characters that are not a-z, A-Z or 0-9 are converted to their &quot;URL escaped&quot; version (<b>%NN</b> where <b>NN</b> is a two-digit hexadecimal number). Although not constrained by its type, the returned string may not be altered.</p>
<p>If the <b>length</b> argument is set to 0, <i><a href="/docs/linux/man/3-curl_escape/">curl_escape</a>(3)</i> uses strlen() on <b>string</b> to find out the size.</p>
<p>You must <i><a href="/docs/linux/man/3-curl_free/">curl_free</a>(3)</i> the returned string when you are done with it.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  char *output = curl_escape(&quot;data to convert&quot;, 15);
  if(output) {
    printf(&quot;Encoded: %s\n&quot;, output);
    curl_free(output);
  }
}</pre> <h2>HISTORY</h2>
<p>Since 7.15.4, <i><a href="/docs/linux/man/3-curl_easy_escape/">curl_easy_escape</a>(3)</i> should be used. This function might be removed in a future release.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>A pointer to a null-terminated string or NULL if it failed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_free/">curl_free</a></b>(3), <b><a href="/docs/linux/man/3-curl_unescape/">curl_unescape</a></b>(3)</p>
