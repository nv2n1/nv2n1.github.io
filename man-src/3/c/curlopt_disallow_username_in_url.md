---
title: "CURLOPT_DISALLOW_USERNAME_IN_URL(3)"
name: "curlopt_disallow_username_in_url"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_disallow_username_in_url/"
description: "CURLOPT_DISALLOW_USERNAME_IN_URL – disallow specifying username in the URL"
---

<p>CURLOPT_DISALLOW_USERNAME_IN_URL – disallow specifying username in the URL</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_DISALLOW_USERNAME_IN_URL,
                          long disallow);</code></pre><h2>DESCRIPTION</h2>
<p>A long parameter set to 1 tells the library to not allow URLs that include a username.</p>
<p>This is the equivalent to the <i>CURLU_DISALLOW_USER</i> flag for the <i>curl_url_set(3)</i> function.</p> <h2>DEFAULT</h2>
<p>0 (disabled)</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_DISALLOW_USERNAME_IN_URL, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.61.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p>
<p><i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i> returns CURLE_LOGIN_DENIED if this option is enabled and a URL containing a username is specified.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_PROTOCOLS_STR</b>(3), <b><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a></b>(3), <b>curl_url_set</b>(3), <b>libcurl-security</b>(3)</p>
