---
title: "qsre(1)"
name: "qsre"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qsre/"
description: "qsre matches a regular expression against test strings."
---

<p>qsre matches a regular expression against test strings.</p> <h2>SYNOPSIS</h2>
<pre><code>qsre &lt;string&gt;|&lt;path&gt; &lt;pcre&gt;|&lt;path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Regular expression test tool. The provided regular expression (pcre, caseless matching, &quot;.&quot; matches anything incl. newline) is appplied against the provided test strings to verify if the pattern matches.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&lt;string&gt;|&lt;path&gt;</dt> 
<dd>The first argument either defines a single test string of a path to a file containing either multiple test strings or a test pattern with newline characters (text).</dd> 
<dt>&lt;pcre&gt;|&lt;path&gt;</dt> 
<dd>The second argument either defines a regular expression or a path to a file containing the expression.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-qsgeo/">qsgeo</a>(1), <a href="/docs/linux/man/1-qslog/">qslog</a>(1), qsrespeed(1)</p> <h2>AUTHOR</h2>
<p>Pascal Buchbinder, http://mod-qos.sourceforge.net/</p>
