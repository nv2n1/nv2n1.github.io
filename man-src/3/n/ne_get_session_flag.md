---
title: "ne_get_session_flag(3)"
name: "ne_get_session_flag"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_get_session_flag/"
description: "ne_set_session_flag, ne_get_session_flag – set and retrieve session flags"
---

<p>ne_set_session_flag, ne_get_session_flag – set and retrieve session flags</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_request.h&gt;
void ne_set_session_flag(ne_session *sess, ne_session_flag flag, int value);
int ne_get_session_flag(ne_session *sess, ne_session_flag flag);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_set_session_flag</b> function enables or disables a session flag. Passing a non-zero <i>value</i> argument enables the flag, and zero disables it.</p>
<p>The following flags are defined:</p>
<p><b>NE_SESSFLAG_PERSIST</b> (default on)</p>
<p>disable this flag to prevent use of persistent connections</p>
<p><b>NE_SESSFLAG_ICYPROTO</b> (default off)</p>
<p>enable this flag to enable support for non-HTTP ShoutCast-style &quot;ICY&quot; responses</p>
<p><b>NE_SESSFLAG_SSLv2</b></p>
<p>this flag is ignored</p>
<p><b>NE_SESSFLAG_RFC4918</b> (default off)</p>
<p>enable this flag to enable support for RFC4918-only WebDAV features; losing backwards-compatibility with RFC2518 servers</p>
<p><b>NE_SESSFLAG_CONNAUTH</b> (default off)</p>
<p>enable this flag if an RFC-violating connection-based HTTP authentication scheme is in use</p>
<p><b>NE_SESSFLAG_TLS_SNI</b> (default on)</p>
<p>disable this flag if a server is used which does not correctly support the TLS SNI extension</p>
<p><b>NE_SESSFLAG_EXPECT100</b> (default off)</p>
<p>enable this flag to enable the request flag <b>NE_REQFLAG_EXPECT100</b> for new requests</p>
<p><b>NE_SESSFLAG_SHAREPOINT</b> (default off)</p>
<p>enable this flag to use various workarounds to improve interoperability with SharePoint</p>
<p><b>NE_SESSFLAG_STRICT</b> (default on)</p>
<p>disable this flag to parse HTTP/1.1 messages without strict requirements introduced in RFC 7230 and later</p> <h2>RETURN VALUE</h2>
<p>The <b>ne_get_session_flag</b> function returns zero if a flag is disabled, less than zero if the flag is not supported, or greater than zero if the flag is enabled.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_session_create/">ne_session_create</a></b>(3), <b><a href="/docs/linux/man/3-ne_set_request_flag/">ne_set_request_flag</a></b>(3).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
