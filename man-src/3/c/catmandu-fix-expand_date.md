---
title: "Catmandu::Fix::expand_date(3)"
name: "catmandu-fix-expand_date"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-expand_date/"
description: "Catmandu::Fix::expand_date – expand a date field into year, month and date"
---

<p>Catmandu::Fix::expand_date – expand a date field into year, month and date</p> <h2>NOTE</h2>
<p>This package is DEPRECATED and will be removed in the future. Please use Catmandu::Fix::split_date.</p>
<p>Reasons:</p>
<ul> <li>it writes directly in the root of the hash, which is a different behaviour compared to all the other fixes (sum, count, hash, array ..)</li> <li>it adds the new keys in a different location, instead of &quot;in place&quot;.</li> <li>its behaviour cannot be changed without breaking its current use</li>
</ul> <h2>SYNOPSIS</h2>
<pre><code>    # {date =&gt; "2001-09-11"}
    expand_date()
    # =&gt; {year =&gt; 2001, month =&gt; "9", day =&gt; "11", date =&gt; "2001-09-11"}
    # {datestamp =&gt; "2001:09"}
    expand_date(datestamp)
    # =&gt; {year =&gt; 2001, month =&gt; "9", datestamp =&gt; "2001:09"}</code></pre><h2>DESCRIPTION</h2>
<p>The date field is expanded if it contains a year, optionally followed by numeric month and day, each separated by &quot;-&quot; or &quot;:&quot;.</p>
