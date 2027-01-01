---
title: "nng_url_parse(3)"
name: "nng_url_parse"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_url_parse/"
description: "nng_url_parse – create URL structure from a string"
---

<p>nng_url_parse – create URL structure from a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_url_parse(nng_url **urlp, const char *str);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_url_parse() function parses the string <i>str</i> containing an <i>RFC 3986</i> &lt;https://tools.ietf.org/html/rfc3986&gt; compliant URL, and creates an nng_url structure containing the results. A pointer to the resulting structure is stored in <i>urlp</i>.</p>
<p>The structure may disposed of when no longer needed by calling nng_url_free().</p> <h3>URL Canonicalization</h3>
<p>The nng_url_parse() function also canonicalizes the results, as follows:</p>

<p>1.The URL is parsed into the various components.</p>

<p>2.The u_scheme, u_hostname, u_host, and u_port members are converted to lower case.</p>

<p>3.Percent-encoded values for <i>unreserved characters</i> &lt;https://tools.ietf.org/html/rfc3986#section-2.3&gt; converted to their unencoded forms.</p>

<p>4.Additionally URL percent-encoded values for characters in the path and with numeric values larger than 127 (i.e. not ASCII) are decoded.</p>

<p>5.The resulting u_path is checked for invalid UTF-8 sequences, consisting of surrogate pairs, illegal byte sequences, or overlong encodings. If this check fails, then the entire URL is considered invalid, and the function returns NNG_EINVAL.</p>

<p>6.Path segments consisting of . and .. are resolved as per <i>RFC 3986 6.2.2.3</i> &lt;https://tools.ietf.org/html/rfc3986#section-6.2.2.3&gt;.</p>

<p>7.Further, empty path segments are removed, meaning that duplicate slash (/) separators are removed from the path.</p>

<p>8.If a port was not specified, but the scheme defines a default port, then u_port will be filled in with the value of the default port.</p>

<p><br/>
<b>Tip</b></p><p>Only the u_userinfo, u_query, and u_fragment members will ever be <br/> NULL. The other members will be filled in with either default values or the empty string if they cannot be determined from <i>str</i>.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient free memory exists to allocate a message.</p>
<p>NNG_EINVAL</p>
<p>An invalid URL was supplied.</p> <h2>SEE ALSO</h2>
<p>nng_url_clone(3), nng_url_free(3), nng_strerror(3), nng_url(5), nng(7)</p>
