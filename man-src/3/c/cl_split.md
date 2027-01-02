---
title: "cl_split(3)"
name: "cl_split"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_split/"
description: "cl_split – Split Cancel-Key or Cancel-Lock with libcanlock"
---

<p>cl_split – Split Cancel-Key or Cancel-Lock with libcanlock</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libcanlock-3/canlock.h&gt;
cl_hash_version cl_split(char *input, char **klstring);</code></pre><p>Possible return values (by version 3.0.0 of libcanlock): CL_INVALID CL_SHA1 CL_SHA224 CL_SHA256 CL_SHA384 CL_SHA512</p><h2>DESCRIPTION</h2>
<p>The <b>cl_split</b>() function splits a &lt;c-key&gt; or &lt;c-lock&gt; element according to RFC 8315.</p>
<p>The hash algorithm for &lt;scheme&gt; is extracted and the corresponding ID is returned. If the hash algorithm is not found or not supported, CL_INVALID is returned.</p>
<p>A pointer to the &lt;c-key-string&gt; or &lt;c-lock-string&gt; element respectively is written to <i>klstring</i> on success (points inside the string <i>input</i> and therefore no additional memory is allocated). <br/> NULL is written to <i>klstring</i> on error.</p> <h2>RETURN VALUE</h2>
<p>Hash algorithm ID (CL_INVALID on error).</p> <h2>AUTHORS</h2>
<p>Michael Baeuerle <br/> (Based in part on <b>lock_strip_alpha()</b> written by G. J. Andruk for Version 2)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;mailto:michael.baeuerle@gmx.net&gt;.</p> <h2>STANDARDS</h2>
<p><b>libcanlock</b> tries to comply with the following standards:</p>
<p>RFC 5537, RFC 6234, RFC 8315</p> <h2>SEE ALSO</h2>
<p><b>cl_clear_secret</b>(3), <b>cl_get_key</b>(3), <b>cl_get_lock</b>(3), <b>cl_verify</b>(3), <b>cl_verify_multi</b>(3), <b>canlock</b>(1)</p>
