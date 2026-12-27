---
title: "ne_has_support(3)"
name: "ne_has_support"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_has_support/"
description: "ne_has_support – determine feature support status"
---

<p>ne_has_support – determine feature support status</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_utils.h&gt;
int ne_has_support(int feature);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_has_support</b> function can be used to determine whether a particular optional feature, given by the feature code <i>feature</i>, is supported. The following feature codes are available:</p>
<p><b>NE_FEATURE_SSL</b></p>
<p>Indicates support for SSL/TLS</p>
<p><b>NE_FEATURE_ZLIB</b></p>
<p>Indicates support for compressed responses</p>
<p><b>NE_FEATURE_IPV6</b></p>
<p>Indicates support for IPv6</p>
<p><b>NE_FEATURE_LFS</b></p>
<p>Indicates support for large files</p>
<p><b>NE_FEATURE_SOCKS</b></p>
<p>Indicates support for SOCKSv5</p>
<p><b>NE_FEATURE_TS_SSL</b></p>
<p>Indicates support for thread-safe SSL initialization — see <b><a href="/docs/linux/man/3-ne_sock_init/">ne_sock_init</a></b>(3)</p>
<p><b>NE_FEATURE_GSSAPI</b></p>
<p>Indicates support for Negotiate authentication via GSSAPI</p>
<p><b>NE_FEATURE_LIBPXY</b></p>
<p>Indicates support for libproxy (in <b><a href="/docs/linux/man/3-ne_session_system_proxy/">ne_session_system_proxy</a></b>(3))</p>
<p><b>NE_FEATURE_NTLM</b></p>
<p>Indicates support for NTLM authentication via Libntlm</p> <h2>RETURN VALUE</h2>
<p><b>ne_has_support</b> returns non-zero if the given feature is supported, or zero otherwise.</p> <h2>HISTORY</h2>
<p>The <b>NE_FEATURE_GSSAPI</b> and <b>NE_FEATURE_LIBPXY</b> constants are only available in neon 0.34.0 and newer.</p>
<p>The <b>NE_FEATURE_NTLM</b> is only available in neon 0.37.0 and newer.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ne_version_match/">ne_version_match</a>(3), <a href="/docs/linux/man/3-ne_sock_init/">ne_sock_init</a>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
