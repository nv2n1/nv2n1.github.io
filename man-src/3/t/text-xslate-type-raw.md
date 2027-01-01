---
title: "Text::Xslate::Type::Raw(3)"
name: "text-xslate-type-raw"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-xslate-type-raw/"
description: "Text::Xslate::Type::Raw – The raw string representation"
---

<p>Text::Xslate::Type::Raw – The raw string representation</p> <h2>DESCRIPTION</h2>
<p>This class represents raw strings so that Xslate does not escape them.</p>
<p>Note that you cannot extend this class.</p> <h2>METHODS</h2> <h3>new</h3>
<p>create a new instance</p> <h3>as_string</h3>
<p>this method is overload to string.</p>

<pre>    print Text::Xslate::Type::Raw-&gt;new('raw_string')-&gt;as_string
    print Text::Xslate::Type::Raw-&gt;new('raw_string') # the same, because of overload
</pre>
