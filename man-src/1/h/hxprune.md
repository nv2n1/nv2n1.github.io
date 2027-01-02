---
title: "hxprune(1)"
name: "hxprune"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxprune/"
description: "hxprune – remove marked elements from an HTML file"
---

<p>hxprune – remove marked elements from an HTML file</p> <h2>SYNOPSIS</h2>
<pre><code>hxprune [ -c class ] [ -x ] [ file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>hxprune</b> removes specially marked elements (with their content and children) from an HTML file. By default it removes elements with a class attribute of &quot;exclude&quot;. The class attribute is parsed as a whitespace-separated list of words and if one of those words is &quot;exclude&quot;, the element is not copied to the output.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-c</b><i> class</i></dt> 
<dd>Specify a different <i>class</i> than &quot;exclude&quot;.</dd> 
<dt><b>-x</b></dt> 
<dd>Force output to be in XML-style, i.e., without short attributes and with a slash (/) to mark empty elements.</dd>
</dl>
