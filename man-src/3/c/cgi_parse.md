---

title: "cgi_parse(3)"
name: "cgi_parse"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi_parse/"
description: "cgi_parse – Parse incoming CGI data"
---

<p>cgi_parse – Parse incoming CGI data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cgi/cgi.h&gt;
NEOERR *cgi_parse (CGI *cgi);</code></pre><h2>ARGUMENTS</h2>
<p>cgi - a pointer to a CGI pointer</p>
 <h2>DESCRIPTION</h2>
<p>We split cgi_init into two sections, one that parses 		just the basics, and the second is cgi_parse. cgi_parse 		is responsible for parsing the entity body of the HTTP 		request. This payload is typically only sent (expected) 		on POST/PUT requests, but generally this is called on 		all incoming requests. This function walks the list of 		registered parse callbacks (see cgi_register_parse_cb), 		and if none of those matches or handles the request, it</p>
<p>handlers: 		 POST w/ application/x-www-form-urlencoded 		 POST w/ application/form-data 		 PUT w/ any content type 		In general, if there is no Content-Length, then 		cgi_parse ignores the payload and doesn't raise an error.</p>
 <h2>RETURN VALUE</h2>
<p>Either data populated into files and cgi-&gt;hdf, or whatever <br/> other side effects of your own registered callbacks.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cgi_debug_init/">cgi_debug_init</a></b>(3), <b><a href="/docs/linux/man/3-cgi_parse/">cgi_parse</a></b>(3), <b><a href="/docs/linux/man/3-cgi_destroy/">cgi_destroy</a></b>(3), <b>cgi_js_escape</b>(3), <b>cgi_html_escape_strfunc</b>(3), <b>cgi_register_strfuncs</b>(3), <b><a href="/docs/linux/man/3-cgi_output/">cgi_output</a></b>(3), <b>parse_rfc2388</b>(3), <b><a href="/docs/linux/man/3-cgi_url_validate/">cgi_url_validate</a></b>(3), <b>open_upload</b>(3), <b><a href="/docs/linux/man/3-cgi_cs_init/">cgi_cs_init</a></b>(3), <b><a href="/docs/linux/man/3-cgi_url_escape_more/">cgi_url_escape_more</a></b>(3), <b>cgi_html_strip_strfunc</b>(3), <b><a href="/docs/linux/man/3-cgi_neo_error/">cgi_neo_error</a></b>(3), <b><a href="/docs/linux/man/3-cgi_redirect/">cgi_redirect</a></b>(3), <b><a href="/docs/linux/man/3-cgi_filehandle/">cgi_filehandle</a></b>(3), <b><a href="/docs/linux/man/3-cgi_register_parse_cb/">cgi_register_parse_cb</a></b>(3), <b><a href="/docs/linux/man/3-cgi_url_escape/">cgi_url_escape</a></b>(3), <b><a href="/docs/linux/man/3-cgi_init/">cgi_init</a></b>(3), <b><a href="/docs/linux/man/3-cgi_redirect_uri/">cgi_redirect_uri</a></b>(3), <b><a href="/docs/linux/man/3-cgi_cookie_clear/">cgi_cookie_clear</a></b>(3), <b><a href="/docs/linux/man/3-cgi_url_unescape/">cgi_url_unescape</a></b>(3), <b><a href="/docs/linux/man/3-cgi_vredirect/">cgi_vredirect</a></b>(3), <b><a href="/docs/linux/man/3-cgi_display/">cgi_display</a></b>(3), <b>cgi_html_ws_strip</b>(3), <b><a href="/docs/linux/man/3-cgi_error/">cgi_error</a></b>(3), <b><a href="/docs/linux/man/3-cgi_cookie_set/">cgi_cookie_set</a></b>(3), <b>cgi_text_html_strfunc</b>(3), <b>cgi_cookie_authority</b></p>
