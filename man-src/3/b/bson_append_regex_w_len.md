---
title: "bson_append_regex_w_len(3)"
name: "bson_append_regex_w_len"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_regex_w_len/"
description: "bson_append_regex_w_len – Appends a new field to bson of type BSON_TYPE_REGEX."
---

<pre><code>bool
bson_append_regex_w_len (bson_t *bson,
                          const char *key,
                          int key_length,
                          const char *regex,
                          int regex_length,
                          const char *options);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>regex</b>: An ASCII string containing the regex.</li> <li><b>regex_length</b>: The length of <b>regex</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>options</b>: An optional string containing the regex options as a string.</li>
</ul><h2>DESCRIPTION</h2>
<p>Appends a new field to <b>bson</b> of type BSON_TYPE_REGEX. <b>regex</b> should be the regex string. <b>options</b> should contain the options for the regex.</p>
<p>Valid characters for <b>options</b> include:</p> <ul> <li><b>'i'</b> for case-insensitive.</li> <li><b>'m'</b> for multiple matching.</li> <li><b>'x'</b> for verbose mode.</li> <li><b>'l'</b> to make w and W locale dependent.</li> <li><b>'s'</b> for dotall mode ('.' matches everything)</li> <li><b>'u'</b> to make w and W match unicode.</li>
</ul><h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending the regex grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
