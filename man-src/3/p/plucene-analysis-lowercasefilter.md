---
title: "Plucene::Analysis::LowerCaseFilter(3)"
name: "plucene-analysis-lowercasefilter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-analysis-lowercasefilter/"
description: "Plucene::Analysis::LowerCaseFilter – normalises token text to lower case"
---

<p>Plucene::Analysis::LowerCaseFilter – normalises token text to lower case</p> <h2>SYNOPSIS</h2>
<pre><code>        # usa Plucene::Analysis::TokenFilter
        my $next = $l_case_filter-&gt;next;</code></pre><h2>DESCRIPTION</h2>
<p>This normalises token text to lower case.</p> <h2>METHODS</h2> <h3>next</h3>
<pre>        my $next = $l_case_filter-&gt;next;
</pre>
<p>This will return the next token in the stream, or undef at the end of string.</p>
