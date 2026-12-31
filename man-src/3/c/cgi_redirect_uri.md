---

title: "cgi_redirect_uri(3)"
name: "cgi_redirect_uri"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi_redirect_uri/"
description: "cgi_redirect_uri – send an HTTP 302 redirect response"
---

<p>cgi_redirect_uri – send an HTTP 302 redirect response</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cgi/cgi.h&gt;
void cgi_redirect_uri (CGI *cgi, const char *fmt, ...)
                       ATTRIBUTE_PRINTF(2,3);</code></pre><h2>ARGUMENTS</h2>
<p>cgi - cgi struct <br/> fmt - printf style format with args</p>
 <h2>DESCRIPTION</h2>
<p>cgi_redirect_uri will redirect the user to another page on your site. This version takes the full URL, including protocol/domain/port/path. As with all printf style commands, you should not call this with arbitrary input that may contain % characters, if you are forwarding something directly, use a format like cgi_redirect (cgi, &quot;%s&quot;, buf)</p>
 <h2>RETURN VALUE</h2>
<p>None</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cgi_debug_init/">cgi_debug_init</a></b>(3), <b><a href="/docs/linux/man/3-cgi_parse/">cgi_parse</a></b>(3), <b><a href="/docs/linux/man/3-cgi_destroy/">cgi_destroy</a></b>(3), <b>cgi_js_escape</b>(3), <b>cgi_html_escape_strfunc</b>(3), <b>cgi_register_strfuncs</b>(3), <b><a href="/docs/linux/man/3-cgi_output/">cgi_output</a></b>(3), <b>parse_rfc2388</b>(3), <b><a href="/docs/linux/man/3-cgi_url_validate/">cgi_url_validate</a></b>(3), <b>open_upload</b>(3), <b><a href="/docs/linux/man/3-cgi_cs_init/">cgi_cs_init</a></b>(3), <b><a href="/docs/linux/man/3-cgi_url_escape_more/">cgi_url_escape_more</a></b>(3), <b>cgi_html_strip_strfunc</b>(3), <b><a href="/docs/linux/man/3-cgi_neo_error/">cgi_neo_error</a></b>(3), <b><a href="/docs/linux/man/3-cgi_redirect/">cgi_redirect</a></b>(3), <b><a href="/docs/linux/man/3-cgi_filehandle/">cgi_filehandle</a></b>(3), <b><a href="/docs/linux/man/3-cgi_register_parse_cb/">cgi_register_parse_cb</a></b>(3), <b><a href="/docs/linux/man/3-cgi_url_escape/">cgi_url_escape</a></b>(3), <b><a href="/docs/linux/man/3-cgi_init/">cgi_init</a></b>(3), <b><a href="/docs/linux/man/3-cgi_redirect_uri/">cgi_redirect_uri</a></b>(3), <b><a href="/docs/linux/man/3-cgi_cookie_clear/">cgi_cookie_clear</a></b>(3), <b><a href="/docs/linux/man/3-cgi_url_unescape/">cgi_url_unescape</a></b>(3), <b><a href="/docs/linux/man/3-cgi_vredirect/">cgi_vredirect</a></b>(3), <b><a href="/docs/linux/man/3-cgi_display/">cgi_display</a></b>(3), <b>cgi_html_ws_strip</b>(3), <b><a href="/docs/linux/man/3-cgi_error/">cgi_error</a></b>(3), <b><a href="/docs/linux/man/3-cgi_cookie_set/">cgi_cookie_set</a></b>(3), <b>cgi_text_html_strfunc</b>(3), <b>cgi_cookie_authority</b></p>
