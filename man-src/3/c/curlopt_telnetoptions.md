---
title: "curlopt_telnetoptions(3)"
name: "curlopt_telnetoptions"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_telnetoptions/"
description: "curlopt_telnetoptions – set of telnet options"
---

<p>CURLOPT_TELNETOPTIONS – set of telnet options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_TELNETOPTIONS,
                          struct curl_slist *cmds);</code></pre><h2>DESCRIPTION</h2>
<p>Provide a pointer to a curl_slist with variables to pass to the telnet negotiations. The variables should be in the format &lt;option=value&gt;. libcurl supports the options <b>TTYPE</b>, <b>XDISPLOC</b> and <b>NEW_ENV</b>. See the TELNET standard for details.</p>
<p>Using this option multiple times makes the last set list override the previous ones. Set it to NULL to disable its use again.</p>
<p>libcurl does not copy the list, it needs to be kept around until after the transfer has completed.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects telnet only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    struct curl_slist *options;
    options = curl_slist_append(NULL, &quot;TTTYPE=vt100&quot;);
    options = curl_slist_append(options, &quot;USER=foobar&quot;);
    curl_easy_setopt(curl, CURLOPT_URL, &quot;telnet://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_TELNETOPTIONS, options);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
    curl_slist_free_all(options);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.7</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_quote/">CURLOPT_QUOTE</a></b>(3)</p>
