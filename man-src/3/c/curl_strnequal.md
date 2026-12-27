---
title: "curl_strnequal(3)"
name: "curl_strnequal"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_strnequal/"
description: "curl_strequal – compare two strings ignoring case"
---

<p>curl_strequal – compare two strings ignoring case</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
int curl_strequal(const char *str1, const char *str2);</code></pre><h2>DESCRIPTION</h2>
<p>The <i><a href="/docs/linux/man/3-curl_strequal/">curl_strequal</a>(3)</i> function compares the two strings <i>str1</i> and <i>str2</i>, ignoring the case of the characters. It returns a non-zero (TRUE) integer if the strings are identical.</p>
<p>This function uses plain ASCII based comparisons completely disregarding the locale - contrary to how <b>strcasecmp</b> and other system case insensitive string comparisons usually work.</p>
<p>This function is provided by libcurl to enable applications to compare strings in a truly portable manner. There are no standard portable case insensitive string comparison functions. This function works on all platforms.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(int argc, char **argv)
{
  const char *name = &quot;compare&quot;;
  if(curl_strequal(name, argv[1]))
    printf(&quot;Name and input matches\n&quot;);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>Non-zero if the strings are identical. Zero if they are not.</p> <h2>SEE ALSO</h2>
<p><b>curl_strnequal</b>(3), <b><a href="/docs/linux/man/3-strcasecmp/">strcasecmp</a></b>(3), <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3)</p>
