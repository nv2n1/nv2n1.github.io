---
title: "bson_ascii_strtoll(3)"
name: "bson_ascii_strtoll"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_ascii_strtoll/"
description: "bson_ascii_strtoll – A portable version of strtoll()."
---

<pre><code>int64_t
bson_ascii_strtoll (const char *str, char **endptr, int base);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>str</b>: The string to convert.</li> <li><b>endptr</b>: Address of the first invalid character of <b>str</b>, or null.</li> <li><b>base</b>: The base to use for the conversion.</li>
</ul><h2>DESCRIPTION</h2>
<p>A portable version of <b>strtoll()</b>.</p>
<p>Converts a string to a 64-bit signed integer according to the given <b>base</b>, which must be 16, 10, or 8. Leading whitespace will be ignored.</p>
<p>If base is 0 is passed in, the base is inferred from the string's leading characters. Base-16 numbers start with &quot;0x&quot; or &quot;0X&quot;, base-8 numbers start with &quot;0&quot;, base-10 numbers start with a digit from 1 to 9.</p>
<p>If <b>endptr</b> is not NULL, it will be assigned the address of the first invalid character of <b>str</b>, or its null terminating byte if the entire string was valid.</p>
<p>If an invalid value is encountered, errno will be set to EINVAL and zero will be returned. If the number is out of range, errno is set to ERANGE and LLONG_MAX or LLONG_MIN is returned.</p> <h2>RETURNS</h2>
<p>The result of the conversion.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
