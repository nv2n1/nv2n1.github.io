---
title: "ufo-mkfilter(1)"
name: "ufo-mkfilter"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ufo-mkfilter/"
description: "ufo-mkfilter – Create filter skeletons"
---

<p>ufo-mkfilter – Create filter skeletons</p> <h2>SYNOPSIS</h2>
<pre><code>ufo-mkfilter [-d] [--use-gpu] [--type &lt;type&gt;] NAME</code></pre><h2>DESCRIPTION</h2>
<p>Creates source and header files for a skeleton task. The camel-cased <i>NAME</i> is transformed to hyphen-separated lowercase names with .c and .h extensions.</p> <h2>OPTIONS</h2>
<p><b>--disable-comments</b>, <b>-d</b></p>
<p>Do not output any comments in the source file.</p>
<p><b>--use-gpu</b></p>
<p>Specify that this task uses GPUs.</p>
<p><b>--type</b> <i>TYPE</i></p>
<p><i>TYPE</i> must be one of &quot;sink&quot;, &quot;filter&quot;, &quot;reductor&quot; or &quot;generator&quot;. Appropriate support code is generated.</p>
