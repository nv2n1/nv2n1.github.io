---
title: "Locale::Maketext::Lexicon::Gettext(3)"
name: "locale-maketext-lexicon-gettext"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-lexicon-gettext/"
description: "Locale::Maketext::Lexicon::Gettext – PO and MO file parser for Maketext"
---

<p>Locale::Maketext::Lexicon::Gettext – PO and MO file parser for Maketext</p> <h2>VERSION</h2>
<p>version 1.00</p> <h2>SYNOPSIS</h2>
<p>Called via Locale::Maketext::Lexicon:</p><pre><code>    package Hello::I18N;
    use base 'Locale::Maketext';
    use Locale::Maketext::Lexicon {
        de =&gt; [Gettext =&gt; 'hello/de.mo'],
    };</code></pre><p>Directly calling "parse()":</p><pre><code>    use Locale::Maketext::Lexicon::Gettext;
    my %Lexicon = %{ Locale::Maketext::Lexicon::Gettext-&gt;parse(&lt;DATA&gt;) };
    __DATA__
    #: Hello.pm:10
    msgid "Hello, World!"
    msgstr "Hallo, Welt!"
    #: Hello.pm:11
    msgid "You have %quant(%1,piece) of mail."
    msgstr "Sie haben %quant(%1,Poststueck,Poststuecken)."</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a perl-based &quot;Gettext&quot; parser for <b>Locale::Maketext</b>. It transforms all %1, %2, &lt;%*&gt;... sequences to &quot;[_1]&quot;, &quot;[_2]&quot;, &quot;[_*]&quot;, and so on. It accepts either plain PO file, or a MO file which will be handled with a pure-perl parser adapted from Imacat's &quot;Locale::Maketext::Gettext&quot;.</p>
<p>Since version 0.03, this module also looks for &quot;%<i>function</i>(<i>args...</i>)&quot; in the lexicon strings, and transform it to &quot;[<i>function</i>,<i>args...</i>]&quot;. Any %1, %2... sequences inside the <i>args</i> will have their percent signs (&quot;%&quot;) replaced by underscores (&quot;_&quot;).</p>
<p>The name of <i>function</i> above should begin with a letter or underscore, followed by any number of alphanumeric characters and/or underscores. As an exception, the function name may also consist of a single asterisk (&quot;*&quot;) or pound sign (&quot;#&quot;), which are &quot;Locale::Maketext&quot;'s shorthands for &quot;quant&quot; and &quot;numf&quot;, respectively.</p>
<p>As an additional feature, this module also parses MIME-header style metadata specified in the null msgstr (&quot;&quot;), and add them to the %Lexicon with a &quot;__&quot; prefix. For example, the example above will set &quot;__Content-Type&quot; to &quot;text/plain; charset=iso8859-1&quot;, without the newline or the colon.</p>
<p>Any normal entry that duplicates a metadata entry takes precedence. Hence, a &quot;msgid &quot;__Content-Type&quot;&quot; line occurs anywhere should override the above value.</p> <h2>OPTIONS</h2> <h3>use_fuzzy</h3>
<p>When parsing PO files, fuzzy entries (entries marked with &quot;#, fuzzy&quot;) are silently ignored. If you wish to use fuzzy entries, specify a true value to the &quot;_use_fuzzy&quot; option:</p>

<pre>    use Locale::Maketext::Lexicon {
        de =&gt; [Gettext =&gt; 'hello/de.mo'],
        _use_fuzzy =&gt; 1,
    };
</pre> <h3>allow_empty</h3>
<p>When parsing PO files, empty entries (entries with &quot;msgstr &quot;&quot;&quot;) are silently ignored. If you wish to allow empty entries, specify a true value to the &quot;_allow_empty&quot; option:</p>

<pre>    use Locale::Maketext::Lexicon {
        de =&gt; [Gettext =&gt; 'hello/de.mo'],
        _allow_empty =&gt; 1,
    };
</pre> <h2>SEE ALSO</h2>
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
