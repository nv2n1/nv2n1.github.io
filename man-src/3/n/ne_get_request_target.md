---
title: "ne_get_request_target(3)"
name: "ne_get_request_target"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_get_request_target/"
description: "ne_get_request_target – retrieve request target"
---

<p>ne_get_request_target – retrieve request target</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_request.h&gt;
const ne_uri *ne_get_request_target(ne_request *req);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_get_request_target</b> returns the request target URI as a pointer to an ne_uri object. The &quot;target resource&quot; of a request is defined per <b>Section 7.1 of RFC 9110</b>[1] and is derived from the parameters used to create the request with <b><a href="/docs/linux/man/3-ne_request_create/">ne_request_create</a></b>(3) and the parameters used to create the session with <b><a href="/docs/linux/man/3-ne_session_create/">ne_session_create</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <b>ne_get_request_target</b> function returns a ne_uri, or NULL if it was not possible to create the target URI. The latter can only occur if the path used to create the request object was not a valid URI path. Note that the <i>path</i> field of the returned object can be the empty string if the authority-form of the URI is used.</p> <h2>HISTORY</h2>
<p><b>ne_get_request_target</b> is available in neon 0.34.0 and later.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_request_create/">ne_request_create</a></b>(3), <b><a href="/docs/linux/man/3-ne_session_create/">ne_session_create</a></b>(3).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p> <h2>REFERENCES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Section 7.1 of RFC 9110</dd>
</dl>
<p>https://www.rfc-editor.org/rfc/rfc9110.html#section-7.1</p>
