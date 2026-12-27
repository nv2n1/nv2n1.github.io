---
title: "mongoc_uri_option_is_int64(3)"
name: "mongoc_uri_option_is_int64"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_option_is_int64/"
description: "mongoc_uri_option_is_int64 – Returns true if the option is a known MongoDB URI option of 64-bit integer type."
---

<pre><code>bool
mongoc_uri_option_is_int64 (const char *option);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>option</b>: The name of an option, case insensitive.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns true if the option is a known MongoDB URI option of 64-bit integer type. For example, &quot;wTimeoutMS=100&quot; is a valid 64-bit integer MongoDB URI option, so <b>mongoc_uri_option_is_int64 (&quot;wTimeoutMS&quot;)</b> is true.</p>
<p><b>See also:</b></p> <pre>mongoc_uri_option_is_int32()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
