---

title: "curl_getenv(3)"
name: "curl_getenv"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_getenv/"
description: "curl_getenv – return value for environment name"
---

<p>curl_getenv – return value for environment name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
char *curl_getenv(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>curl_getenv() is a portable wrapper for the getenv() function, meant to emulate its behavior and provide an identical interface for all operating systems libcurl builds on (including Windows).</p>
<p>You must <i><a href="/docs/linux/man/3-curl_free/">curl_free</a>(3)</i> the returned string when you are done with it and, although not constrained by its type, it may not be altered.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  char *width = curl_getenv(&quot;COLUMNS&quot;);
  if(width) {
    /* it was set */
    curl_free(width);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>A pointer to a null-terminated string or NULL if it failed to find the specified name.</p> <h2>NOTE</h2>
<p>Under Unix operating systems, there is no point in returning an allocated memory, although other systems does not work properly if this is not done. The Unix implementation thus suffers slightly from the drawbacks of other systems.</p> <h2>SEE ALSO</h2>
<p><b>getenv</b>(3C)</p>
