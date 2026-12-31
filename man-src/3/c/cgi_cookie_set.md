---

title: "cgi_cookie_set(3)"
name: "cgi_cookie_set"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi_cookie_set/"
description: "cgi_cookie_set – Set a browser Cookie"
---

<p>cgi_cookie_set – Set a browser Cookie</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cgi/cgi.h&gt;
NEOERR *cgi_cookie_set (CGI *cgi, const char *name, const char *value, 
                        const char *path, const char *domain, 
                        const char *time_str, int persistent, int secure);</code></pre><h2>ARGUMENTS</h2>
<p>cgi - a CGI struct <br/> name - the name of the cookie <br/> value - the value to set the cookie to. <br/> path - optional path for which the cookie is valid. Default <br/> is / <br/> domain - optional domain for which the cookie is valid. You <br/> can use cgi_cookie_authority to determine this <br/> domain. Default is none, which is interpreted by <br/> the browser as the sending domain only. <br/> time_str - expiration time string in the following format</p>
 <h2>DESCRIPTION</h2>
<p>cgi_cookie_set will issue a Set-Cookie header that should cause a browser to return a cookie when required. Note this function does no escaping of anything, you have to take care of that first.</p>
<p>HH:MM: SS GMT. Only used if persistent. Default is one year from time of call. persistent - cookie will be stored by the browser between sessions secure - cookie will only be sent over secure connections</p>
 <h2>RETURN VALUE</h2>
<p>None</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cgi_debug_init/">cgi_debug_init</a></b>(3), <b><a href="/docs/linux/man/3-cgi_parse/">cgi_parse</a></b>(3), <b><a href="/docs/linux/man/3-cgi_destroy/">cgi_destroy</a></b>(3), <b>cgi_js_escape</b>(3), <b>cgi_html_escape_strfunc</b>(3), <b>cgi_register_strfuncs</b>(3), <b><a href="/docs/linux/man/3-cgi_output/">cgi_output</a></b>(3), <b>parse_rfc2388</b>(3), <b><a href="/docs/linux/man/3-cgi_url_validate/">cgi_url_validate</a></b>(3), <b>open_upload</b>(3), <b><a href="/docs/linux/man/3-cgi_cs_init/">cgi_cs_init</a></b>(3), <b><a href="/docs/linux/man/3-cgi_url_escape_more/">cgi_url_escape_more</a></b>(3), <b>cgi_html_strip_strfunc</b>(3), <b><a href="/docs/linux/man/3-cgi_neo_error/">cgi_neo_error</a></b>(3), <b><a href="/docs/linux/man/3-cgi_redirect/">cgi_redirect</a></b>(3), <b><a href="/docs/linux/man/3-cgi_filehandle/">cgi_filehandle</a></b>(3), <b><a href="/docs/linux/man/3-cgi_register_parse_cb/">cgi_register_parse_cb</a></b>(3), <b><a href="/docs/linux/man/3-cgi_url_escape/">cgi_url_escape</a></b>(3), <b><a href="/docs/linux/man/3-cgi_init/">cgi_init</a></b>(3), <b><a href="/docs/linux/man/3-cgi_redirect_uri/">cgi_redirect_uri</a></b>(3), <b><a href="/docs/linux/man/3-cgi_cookie_clear/">cgi_cookie_clear</a></b>(3), <b><a href="/docs/linux/man/3-cgi_url_unescape/">cgi_url_unescape</a></b>(3), <b><a href="/docs/linux/man/3-cgi_vredirect/">cgi_vredirect</a></b>(3), <b><a href="/docs/linux/man/3-cgi_display/">cgi_display</a></b>(3), <b>cgi_html_ws_strip</b>(3), <b><a href="/docs/linux/man/3-cgi_error/">cgi_error</a></b>(3), <b><a href="/docs/linux/man/3-cgi_cookie_set/">cgi_cookie_set</a></b>(3), <b>cgi_text_html_strfunc</b>(3), <b>cgi_cookie_authority</b></p>
