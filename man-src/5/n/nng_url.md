---
title: "nng_url(5)"
name: "nng_url"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_url/"
description: "nng_url – Universal Resource Locator object"
---

<p>nng_url – Universal Resource Locator object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_url {
    char *u_rawurl;
    char *u_scheme;
    char *u_userinfo;
    char *u_host;
    char *u_hostname;
    char *u_port;
    char *u_path;
    char *u_query;
    char *u_fragment;
    char *u_requri;
} nng_url;</code></pre><h2>DESCRIPTION</h2>
<p>An nng_url is a structure used for representing URLs. These structures are created by parsing string formatted URLs with nng_url_parse().</p>
<p>Applications may access individual fields, but must not free or alter them, as the underlying memory is managed by the library.</p>
<p>The fields are as follows:</p>
<p>u_rawurl</p>
<p>The unparsed URL string. This will never be NULL.</p>
<p>u_scheme</p>
<p>The URL scheme, such as &quot;http&quot; or &quot;inproc&quot;. Always lower case. This will never be NULL.</p>
<p>u_userinfo</p>
<p>This username and password if supplied in the URL string. Will be NULL when not present.</p>
<p>u_host</p>
<p>The full host part of the URL, including the port if present (separated by a colon.)</p>
<p>u_hostname</p>
<p>The name of the host, and may be the empty string in some cases.</p>
<p>u_port</p>
<p>The port. May be empty if irrelevant or not specified.</p>
<p>u_path</p>
<p>The path, typically used with HTTP or WebSockets. Will be empty string if not specified.</p>
<p>u_query</p>
<p>The query info (typically following ? in the URL.) Will be NULL if not present.</p>
<p>u_fragment</p>
<p>This is used for specifying an anchor, the part after # in a URL. Will be NULL if not present.</p>
<p>u_requri</p>
<p>The full Request-URI (path[?query][#fragment]). Will be the empty string if not specified.</p>

<p><br/>
<b>Note</b></p><p>Other fields may also be present, but only those documented here are safe for application use.</p>
 
<p><br/>
<b>Tip</b></p><p>More information about Universal Resource Locators can be found in <br/> <i>RFC 3986</i> &lt;https://tools.ietf.org/html/rfc3986&gt;.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_url_clone/">nng_url_clone</a>(3), <a href="/docs/linux/man/3-nng_url_free/">nng_url_free</a>(3), <a href="/docs/linux/man/3-nng_url_parse/">nng_url_parse</a>(3), nng(7)</p>
