---
title: "multifilter(1)"
name: "multifilter"
section: "1"
letter: "m"
url: "/docs/linux/man/1-multifilter/"
description: "multifilter – Pandoc filter to apply filters listed in field \"multifilter\""
---

<p>multifilter – Pandoc filter to apply filters listed in field &quot;multifilter&quot;</p> <h2>DESCRIPTION</h2>
<p>This Pandoc filter applies other filters listed in document metadata field &quot;multifilter&quot;. The filters can be specified like with pandoc option &quot;-F&quot; or &quot;--filter&quot;. For instance &quot;input.md&quot;:</p>

<pre>  ---
  filters:
    - filter1        # in $PATH or ~/.pandoc/filters
    - ./filter2.pl   # relative path
    - /path/filter3  # absolute path
  ...
</pre>
<p>converted via</p>

<pre>  pandoc --filter multifilter input.md
</pre>
<p>will be filtered like</p>

<pre>  pandoc -F filter1 -F ./filter2.pl -F /path/filter3 input.md
</pre>
<p>In addition, filters are searched in &quot;~/.pandoc/filters&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--help|-h</dt> 
<dd>Print this help</dd>
</dl>
