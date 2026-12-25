---
title: "curlopt_cookielist(3)"
name: "curlopt_cookielist"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_cookielist/"
description: "curlopt_cookielist – add to or manipulate cookies held in memory"
---

<p>CURLOPT_COOKIELIST – add to or manipulate cookies held in memory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_COOKIELIST,
                          char *cookie);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer to a <i>cookie</i> string.</p>
<p>Such a cookie can be either a single line in Netscape / Mozilla format or regular HTTP-style header (<i>Set-Cookie:</i>) format. This option also enables the cookie engine. This adds that single cookie to the internal cookie store.</p>
<p>We strongly advice against loading cookies from an HTTP header file, as that is an inferior data exchange format.</p>
<p>Exercise caution if you are using this option and multiple transfers may occur. If you use the <i>Set-Cookie</i> format and the string does not specify a domain, then the cookie is sent for any domain (even after redirects are followed) and cannot be modified by a server-set cookie. If a server sets a cookie of the same name (or maybe you have imported one) then both are sent on future transfers to that server, likely not what you intended. To address these issues set a domain in <i>Set-Cookie</i> (doing that includes subdomains) or much better: use the Netscape file format.</p>
<p>Additionally, there are commands available that perform actions if you pass in these exact strings:</p>
<dl> 
<dt>ALL</dt> 
<dd>erases all cookies held in memory</dd> 
<dt>SESS</dt> 
<dd>erases all session cookies held in memory</dd> 
<dt>FLUSH</dt> 
<dd>writes all known cookies to the file specified by <i><a href="/docs/linux/man/3-curlopt_cookiejar/">CURLOPT_COOKIEJAR</a>(3)</i></dd> 
<dt>RELOAD</dt> 
<dd>loads all cookies from the files specified by <i><a href="/docs/linux/man/3-curlopt_cookiefile/">CURLOPT_COOKIEFILE</a>(3)</i></dd>
</dl> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>/* an inline import of a cookie in Netscape format. */
#define SEP &quot;\t&quot;  /* Tab separates the fields */
int main(void)
{
  const char *my_cookie =
    &quot;example.com&quot;    /* Hostname */
    SEP &quot;FALSE&quot;      /* Include subdomains */
    SEP &quot;/&quot;          /* Path */
    SEP &quot;FALSE&quot;      /* Secure */
    SEP &quot;0&quot;          /* Expiry in epoch time format. 0 == Session */
    SEP &quot;foo&quot;        /* Name */
    SEP &quot;bar&quot;;       /* Value */
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    /* my_cookie is imported immediately via CURLOPT_COOKIELIST. */
    curl_easy_setopt(curl, CURLOPT_COOKIELIST, my_cookie);
    /* The list of cookies in cookies.txt are not be imported until right
       before a transfer is performed. Cookies in the list that have the same
       hostname, path and name as in my_cookie are skipped. That is because
       libcurl has already imported my_cookie and it is considered a &quot;live&quot;
       cookie. A live cookie is not replaced by one read from a file.
    */
    curl_easy_setopt(curl, CURLOPT_COOKIEFILE, &quot;cookies.txt&quot;);  /* import */
    /* Cookies are exported after curl_easy_cleanup is called. The server
       may have added, deleted or modified cookies by then. The cookies that
       were skipped on import are not exported.
    */
    curl_easy_setopt(curl, CURLOPT_COOKIEJAR, &quot;cookies.txt&quot;);  /* export */
    result = curl_easy_perform(curl); /* cookies imported from cookies.txt */
    curl_easy_cleanup(curl);  /* cookies exported to cookies.txt */
  }
}</pre> <h2>Cookie file format</h2>
<p>The cookie file format and general cookie concepts in curl are described online here: https://curl.se/docs/http-cookies.html</p> <h2>HISTORY</h2>
<p><b>ALL</b> was added in 7.14.1</p>
<p><b>SESS</b> was added in 7.15.4</p>
<p><b>FLUSH</b> was added in 7.17.1</p>
<p><b>RELOAD</b> was added in 7.39.0</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.14.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_COOKIELIST</b>(3), <b><a href="/docs/linux/man/3-curlopt_cookie/">CURLOPT_COOKIE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_cookiefile/">CURLOPT_COOKIEFILE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_cookiejar/">CURLOPT_COOKIEJAR</a></b>(3)</p>
