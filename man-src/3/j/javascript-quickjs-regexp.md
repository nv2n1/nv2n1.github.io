---
title: "JavaScript::QuickJS::RegExp(3)"
name: "javascript-quickjs-regexp"
section: "3"
letter: "j"
url: "/docs/linux/man/3-javascript-quickjs-regexp/"
description: "JavaScript::QuickJS::RegExp – JavaScript `RegExp` in Perl"
---

<p>JavaScript::QuickJS::RegExp – JavaScript `RegExp` in Perl</p> <h2>SYNOPSIS</h2>
<pre><code>    my $regexp = JavaScript::QuickJS-&gt;new()-&gt;eval("/foo/");
    if ($regexp-&gt;test('fo')) {
        # This won’t run because test() will return falsy.
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a JavaScript RegExp &lt;https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp&gt; instance in Perl.</p>
<p>This class is not instantiated directly.</p> <h2>METHODS</h2>
<p>The following methods correspond to their JS equivalents:</p>
<ul> <li>exec()</li> <li>test()</li>
</ul>
<p>In addition, the following methods return their corresponding JS property:</p>
<ul> <li>flags()</li> <li>dotAll()</li> <li>global()</li> <li>hasIndices()</li> <li>ignoreCase()</li> <li>multiline()</li> <li>source()</li> <li>sticky()</li> <li>unicode()</li> <li>lastIndex()</li>
</ul>
