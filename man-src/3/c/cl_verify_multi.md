---
title: "cl_verify_multi(3)"
name: "cl_verify_multi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_verify_multi/"
description: "cl_verify_multi – Check multiple keys against multiple locks with libcanlock"
---

<p>cl_verify_multi – Check multiple keys against multiple locks with libcanlock</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libcanlock-3/canlock.h&gt;
int cl_verify_multi(cl_hash_version *rejected_hash_list,
                    const char *c_key_list,
                    const char *c_lock_list);</code></pre><p>Supported values for reject_hash (by version 3.3.0 of libcanlock): CL_SHA1 CL_SHA224 CL_SHA256 CL_SHA384 CL_SHA512</p><h2>DESCRIPTION</h2>
<p>Attention: This function is not available with versions before 3.3.0.</p>
<p>The <b>cl_verify_multi</b>() function checks a list of &lt;c-key&gt; elements against a list of &lt;c-lock&gt; elements according to the algorithm defined by RFC 8315 in Section 3.5.</p>
<p>Hash algorithms for &lt;scheme&gt; that should be rejected can be specified with <i>rejected_hash_list</i>. Specify either NULL, to accept all hash algorithms supported by libcanlock, or a pointer to an array terminated with CL_INVALID. <br/> A reject list is used instead of an accept list so that programs using libcanlock automatically inherit support for stronger hash algorithms that may be added in the future.</p>
<p>The &lt;c-key&gt; elements must be specified with <i>c_key_list</i> and the and &lt;c-lock&gt; elements with <i>c_lock_list</i>. Both must be strings where the elements are separated by single SP (space) characters. <br/> The output of the header field parser <b>canlock-hfp</b> is suitable for <i>c_key_list</i> and <i>c_lock_list</i>. The function <b>cl_hp_parse_field</b>() from the libcanlock-hp library can be used to execute the parser.</p> <h2>RETURN VALUE</h2>
<p>If one of the keys matches one of the locks, zero is returned. <br/> All other values indicate an error.</p> <h2>AUTHORS</h2>
<p>Michael Baeuerle</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;mailto:michael.baeuerle@gmx.net&gt;.</p> <h2>STANDARDS</h2>
<p><b>libcanlock</b> tries to comply with the following standards:</p>
<p>RFC 5537, RFC 6234, RFC 8315</p> <h2>SEE ALSO</h2>
<p><b>cl_clear_secret</b>(3), <b>cl_get_key</b>(3), <b>cl_get_lock</b>(3), <b>cl_split</b>(3), <b>cl_verify</b>(3), <b>cl_hp_get_field(3),</b> <b>cl_hp_unfold_field(3),</b> <b>cl_hp_parse_field(3),</b> <b>canlock</b>(1), <b>canlock-hfp</b>(1), <b>canlock-mhp</b>(1)</p>
