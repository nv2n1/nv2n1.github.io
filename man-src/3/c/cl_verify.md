---
title: "cl_verify(3)"
name: "cl_verify"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_verify/"
description: "cl_verify – Check whether key and lock strings match with libcanlock"
---

<p>cl_verify – Check whether key and lock strings match with libcanlock</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libcanlock-3/canlock.h&gt;
int cl_verify(cl_hash_version hash,
              const char *c_key_string, const char *c_lock_string);</code></pre><p>Supported values for hash (by version 3.0.0 of libcanlock): CL_SHA1 CL_SHA224 CL_SHA256 CL_SHA384 CL_SHA512</p><h2>DESCRIPTION</h2>
<p>The <b>cl_verify</b>() function checks whether a &lt;c-key-string&gt; and a &lt;c-lock-string&gt; element according to RFC 8315 matches or not.</p>
<p>The hash algorithm for &lt;scheme&gt; is selected with <i>hash</i>.</p>
<p>The &lt;c-key-string&gt; element is specified with <i>c_key_string</i> and the &lt;c-lock-string&gt; element with <i>c_lock_string</i>.</p>
<p>The function <b>cl_split</b>() can be used to extract &lt;c-key-string&gt; from &lt;c-key&gt; (or &lt;c-lock-string&gt; from &lt;c-lock&gt; respectively) elements.</p>
<p>Consider the function <b>cl_verify_multi</b>() to check multiple keys against multiple locks.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion zero is returned. <br/> All other values indicate an error.</p> <h2>AUTHORS</h2>
<p>Dennis Preiser <br/> (Based in part on the implementation from G. J. Andruk for Version 2)</p>
<p>The base64 implementation is written by Kungliga Tekniska Hogskolan (Royal Institute of Technology, Stockholm, Sweden)</p>
<p>The hash algorithms are implemented with code from RFC 6234</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;mailto:michael.baeuerle@gmx.net&gt;.</p> <h2>STANDARDS</h2>
<p><b>libcanlock</b> tries to comply with the following standards:</p>
<p>RFC 5537, RFC 6234, RFC 8315</p> <h2>SEE ALSO</h2>
<p><b>cl_clear_secret</b>(3), <b>cl_get_key</b>(3), <b>cl_get_lock</b>(3), <b>cl_split</b>(3), <b>cl_verify_multi</b>(3), <b>cl_hp_get_field(3),</b> <b>cl_hp_unfold_field(3),</b> <b>cl_hp_parse_field(3),</b> <b>canlock</b>(1), <b>canlock-hfp</b>(1), <b>canlock-mhp</b>(1)</p>
