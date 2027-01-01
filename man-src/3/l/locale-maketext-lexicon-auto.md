---
title: "Locale::Maketext::Lexicon::Auto(3)"
name: "locale-maketext-lexicon-auto"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-lexicon-auto/"
description: "Locale::Maketext::Lexicon::Auto – Auto fallback lexicon for Maketext"
---

<p>Locale::Maketext::Lexicon::Auto – Auto fallback lexicon for Maketext</p> <h2>VERSION</h2>
<p>version 1.00</p> <h2>SYNOPSIS</h2>
<pre><code>    package Hello::I18N;
    use base 'Locale::Maketext';
    use Locale::Maketext::Lexicon {
        en =&gt; ['Auto'],
        # ... other languages
    };</code></pre><h2>DESCRIPTION</h2>
<p>This module builds a simple Lexicon hash that contains nothing but &quot;( '_AUTO' =&gt; 1)&quot;, which tells &quot;Locale::Maketext&quot; that no localizing is needed -- just use the lookup key as the returned string.</p>
<p>It is especially useful if you're starting to prototype a program, and do not want to deal with the localization files yet.</p> <h2>CAVEATS</h2>
<p>If the key to &quot;-&gt;maketext&quot; begins with a &quot;_&quot;, &quot;Locale::Maketext&quot; will still throw an exception. See &quot;CONTROLLING LOOKUP FAILURE&quot; in Locale::Maketext for how to prevent it.</p> <h2>SEE ALSO</h2>
<p>Locale::Maketext, Locale::Maketext::Lexicon</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002 - 2013 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>This software is released under the MIT license cited below.</p> <h3>The &quot;MIT&quot; License</h3>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>AUTHORS</h2>
<ul> <li>Clinton Gormley &lt;drtech@cpan.org&gt;</li> <li>Audrey Tang &lt;cpan@audreyt.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Audrey Tang.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
