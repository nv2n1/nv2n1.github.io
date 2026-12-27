---
title: "ne_set_request_flag(3)"
name: "ne_set_request_flag"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_set_request_flag/"
description: "ne_set_request_flag, ne_get_request_flag – set and retrieve per-request flags"
---

<p>ne_set_request_flag, ne_get_request_flag – set and retrieve per-request flags</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_request.h&gt;
void ne_set_request_flag(ne_request *req, ne_request_flag flag, int value);
int ne_get_request_flag(ne_request *req, ne_request_flag flag);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_set_request_flag</b> function enables or disables a per-request flag. Passing a non-zero <i>value</i> argument enables the flag, and zero disables it.</p>
<p>The following flags are defined:</p>
<p><b>NE_REQFLAG_EXPECT100</b> (default off)</p>
<p>enable this flag to use the &quot;Expect: 100-continue&quot; feature of HTTP/1.1, which allows the server to process request headers without reading the entire request body. This saves time and bandwidth if the server gives an authentication challenge (requiring the request to be resent), but has interoperability problems with some older servers.</p>
<p><b>NE_REQFLAG_IDEMPOTENT</b> (default on)</p>
<p>disable this flag if the request uses a non-idempotent method such as POST</p>
<p><b>NE_REQFLAG_1XXTIMEOUT</b> (default on)</p>
<p>disable this flag to disable overall timeout when reading interim (1xx) responses</p> <h2>RETURN VALUE</h2>
<p>The <b>ne_get_request_flag</b> function returns zero if a flag is disabled, less than zero if the flag is not supported, or greater than zero if the flag is enabled.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_request_create/">ne_request_create</a></b>(3).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
