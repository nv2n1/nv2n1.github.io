---
title: "mongoc_uri_option_is_utf8(3)"
name: "mongoc_uri_option_is_utf8"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_option_is_utf8/"
description: "mongoc_uri_option_is_utf8 – Returns true if the option is a known MongoDB URI option of string type."
---

<pre><code>bool
mongoc_uri_option_is_utf8 (const char *option);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>option</b>: The name of an option, case insensitive.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns true if the option is a known MongoDB URI option of string type. For example, &quot;replicaSet=my_rs&quot; is a valid MongoDB URI option, so <b>mongoc_uri_option_is_utf8 (&quot;replicaSet&quot;)</b> is true.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
