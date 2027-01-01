---
title: "String::Similarity(3)"
name: "string-similarity"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-similarity/"
description: "String::Similarity – calculate the similarity of two strings"
---

<p>String::Similarity – calculate the similarity of two strings</p> <h2>SYNOPSIS</h2>
<pre><code> use String::Similarity;
 $similarity = similarity $string1, $string2;
 $similarity = similarity $string1, $string2, $limit;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>$factor = similarity $string1, $string2, [$limit]</dt> 
<dd>The &quot;similarity&quot;-function calculates the similarity index of its two arguments. A value of 0 means that the strings are entirely different. A value of 1 means that the strings are identical. Everything else lies between 0 and 1 and describes the amount of similarity between the strings. <p>It roughly works by looking at the smallest number of edits to change one string into the other.</p> <p>You can add an optional argument $limit (default 0) that gives the minimum similarity the two strings must satisfy. &quot;similarity&quot; stops analyzing the string as soon as the result drops below the given limit, in which case the result will be invalid but lower than the given $limit. You can use this to speed up the common case of searching for the most similar string from a set by specifying the maximum similarity found so far.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<pre> The basic algorithm is described in:
 &quot;An O(ND) Difference Algorithm and its Variations&quot;, Eugene Myers,
 Algorithmica Vol. 1 No. 2, 1986, pp. 251-266;
 see especially section 4.2, which describes the variation used below.
 The basic algorithm was independently discovered as described in:
 &quot;Algorithms for Approximate String Matching&quot;, E. Ukkonen,
 Information and Control Vol. 64, 1985, pp. 100-118.
</pre> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://home.schmorp.de/
 (the underlying fstrcmp function was taken from gnu diffutils and
 modified by Peter Miller &lt;pmiller@agso.gov.au&gt; and Marc Lehmann
 &lt;schmorp@schmorp.de&gt;).
</pre>
