---
title: "curlopt_cookie(3)"
name: "curlopt_cookie"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_cookie/"
description: "curlopt_cookie – HTTP Cookie header"
---

<p>CURLOPT_COOKIE – HTTP Cookie header</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_COOKIE, char *cookie);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string as parameter. It is used to set one or more cookies in the HTTP request. The format of the string should be NAME=CONTENTS, where NAME is the cookie name and CONTENTS is what the cookie should contain.</p>
<p>To set multiple cookies, set them all using a single option concatenated like this: &quot;name1=content1; name2=content2;&quot; etc. libcurl does not syntax check the data but assumes the application gives it what it needs to send.</p>
<p>This option sets the cookie header explicitly in the outgoing request(s). If multiple requests are done due to authentication, followed redirections or similar, they all get this cookie passed on.</p>
<p>The cookies set by this option are separate from the internal cookie storage held by the cookie engine and they are not be modified by it. If you enable the cookie engine and either you have imported a cookie of the same name (e.g. 'foo') or the server has set one, it has no effect on the cookies you set here. A request to the server sends both the 'foo' held by the cookie engine and the 'foo' held by this option. To set a cookie that is instead held by the cookie engine and can be modified by the server use <i><a href="/docs/linux/man/3-curlopt_cookielist/">CURLOPT_COOKIELIST</a>(3)</i>.</p>
<p>Since this custom cookie is appended to the Cookie: header in addition to any cookies set by the cookie engine, there is a risk that the header ends up too long and thereby getting the entire request rejected by the server.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p>
<p>This option does not enable the cookie engine. Use <i><a href="/docs/linux/man/3-curlopt_cookiefile/">CURLOPT_COOKIEFILE</a>(3)</i> or <i><a href="/docs/linux/man/3-curlopt_cookiejar/">CURLOPT_COOKIEJAR</a>(3)</i> to enable parsing and sending cookies automatically.</p> <h2>DEFAULT</h2>
<p>NULL, no cookies</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_COOKIE, &quot;tool=curl; fun=yes;&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_COOKIELIST</b>(3), <b><a href="/docs/linux/man/3-curlopt_cookiefile/">CURLOPT_COOKIEFILE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_cookiejar/">CURLOPT_COOKIEJAR</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_cookielist/">CURLOPT_COOKIELIST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a></b>(3)</p>
