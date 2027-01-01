---
title: "Locale::Maketext::Lexicon::Msgcat(3)"
name: "locale-maketext-lexicon-msgcat"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-lexicon-msgcat/"
description: "Locale::Maketext::Lexicon::Msgcat – Msgcat catalog parser Maketext"
---

<p>Locale::Maketext::Lexicon::Msgcat – Msgcat catalog parser Maketext</p> <h2>VERSION</h2>
<p>version 1.00</p> <h2>SYNOPSIS</h2>
<pre><code>    package Hello::I18N;
    use base 'Locale::Maketext';
    use Locale::Maketext::Lexicon {
        en =&gt; ['Msgcat', 'en_US/hello.pl.m'],
    };
    package main;
    my $lh = Hello::I18N-&gt;get_handle('en');
    print $lh-&gt;maketext(1,2);   # set 1, msg 2
    print $lh-&gt;maketext("1,2"); # same thing</code></pre><h2>DESCRIPTION</h2>
<p>This module parses one or more Msgcat catalogs in plain text format, and returns a Lexicon hash, which may be looked up either with a two-argument form (&quot;$set_id, $msg_id&quot;) or as a single string (&quot;$set_id,$msg_id&quot;).</p> <h2>NOTES</h2>
<p>All special characters (&quot;[&quot;, &quot;]&quot; and &quot;~&quot;) in catalogs will be escaped so they lose their magic meanings. That means &quot;-&gt;maketext&quot; calls to this lexicon will <i>not</i> take any additional arguments.</p> <h2>SEE ALSO</h2>
<p>Locale::Maketext, Locale::Maketext::Lexicon</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2013 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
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
