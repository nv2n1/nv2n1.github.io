---

title: "cgi_cs_init(3)"
name: "cgi_cs_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi_cs_init/"
description: "cgi_cs_init – initialize CS parser with the CGI defaults"
---

<p>cgi_cs_init – initialize CS parser with the CGI defaults</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cgi/cgi.h&gt;
NEOERR *cgi_cs_init(CGI *cgi, CSPARSE **cs);</code></pre><h2>ARGUMENTS</h2>
<p>cgi - a pointer a CGI struct allocated with cgi_init <br/> cs - a pointer to a CS struct pointer</p>
 <h2>DESCRIPTION</h2>
<p>cgi_cs_init initializes a CS parser with the CGI HDF context, and registers the standard CGI filters</p>
 <h2>RETURN VALUE</h2>
<p>cs - the allocated/initialized CS struct</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cgi_debug_init/">cgi_debug_init</a></b>(3), <b><a href="/docs/linux/man/3-cgi_parse/">cgi_parse</a></b>(3), <b><a href="/docs/linux/man/3-cgi_destroy/">cgi_destroy</a></b>(3), <b>cgi_js_escape</b>(3), <b>cgi_html_escape_strfunc</b>(3), <b>cgi_register_strfuncs</b>(3), <b><a href="/docs/linux/man/3-cgi_output/">cgi_output</a></b>(3), <b>parse_rfc2388</b>(3), <b><a href="/docs/linux/man/3-cgi_url_validate/">cgi_url_validate</a></b>(3), <b>open_upload</b>(3), <b><a href="/docs/linux/man/3-cgi_cs_init/">cgi_cs_init</a></b>(3), <b><a href="/docs/linux/man/3-cgi_url_escape_more/">cgi_url_escape_more</a></b>(3), <b>cgi_html_strip_strfunc</b>(3), <b><a href="/docs/linux/man/3-cgi_neo_error/">cgi_neo_error</a></b>(3), <b><a href="/docs/linux/man/3-cgi_redirect/">cgi_redirect</a></b>(3), <b><a href="/docs/linux/man/3-cgi_filehandle/">cgi_filehandle</a></b>(3), <b><a href="/docs/linux/man/3-cgi_register_parse_cb/">cgi_register_parse_cb</a></b>(3), <b><a href="/docs/linux/man/3-cgi_url_escape/">cgi_url_escape</a></b>(3), <b><a href="/docs/linux/man/3-cgi_init/">cgi_init</a></b>(3), <b><a href="/docs/linux/man/3-cgi_redirect_uri/">cgi_redirect_uri</a></b>(3), <b><a href="/docs/linux/man/3-cgi_cookie_clear/">cgi_cookie_clear</a></b>(3), <b><a href="/docs/linux/man/3-cgi_url_unescape/">cgi_url_unescape</a></b>(3), <b><a href="/docs/linux/man/3-cgi_vredirect/">cgi_vredirect</a></b>(3), <b><a href="/docs/linux/man/3-cgi_display/">cgi_display</a></b>(3), <b>cgi_html_ws_strip</b>(3), <b><a href="/docs/linux/man/3-cgi_error/">cgi_error</a></b>(3), <b><a href="/docs/linux/man/3-cgi_cookie_set/">cgi_cookie_set</a></b>(3), <b>cgi_text_html_strfunc</b>(3), <b>cgi_cookie_authority</b></p>
