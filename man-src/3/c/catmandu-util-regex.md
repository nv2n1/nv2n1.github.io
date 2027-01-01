---
title: "Catmandu::Util::Regex(3)"
name: "catmandu-util-regex"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-util-regex/"
description: "Catmandu::Util::Regex – Regex related utility functions"
---

<p>Catmandu::Util::Regex – Regex related utility functions</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>as_regex($str)</dt> 
<dd>Escapes and quotes the given string as a regex.</dd> 
<dt>substituter($search, $replace)</dt> 
<dd>Builds a function that performs a regex substitution.  <pre>    my $ltrimmer = substituter('^[\h\v]+', '');
    $ltrimmer-&gt;(&quot;        eek! &quot;);
    # =&gt; &quot;eek! &quot;
    </pre> </dd>
</dl>
