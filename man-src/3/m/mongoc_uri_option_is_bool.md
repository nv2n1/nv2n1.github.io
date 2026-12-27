---
title: "mongoc_uri_option_is_bool(3)"
name: "mongoc_uri_option_is_bool"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_option_is_bool/"
description: "mongoc_uri_option_is_bool – Returns true if the option is a known MongoDB URI option of boolean type."
---

<pre><code>bool
mongoc_uri_option_is_bool (const char *option);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>option</b>: The name of an option, case insensitive.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns true if the option is a known MongoDB URI option of boolean type. For example, &quot;tls=false&quot; is a valid MongoDB URI option, so <b>mongoc_uri_option_is_bool (&quot;tls&quot;)</b> is true.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
