---
title: "Locale::Maketext::Simple(3)"
name: "locale-maketext-simple"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-simple/"
description: "Locale::Maketext::Simple – Simple interface to Locale::Maketext::Lexicon"
---

<p>Locale::Maketext::Simple – Simple interface to Locale::Maketext::Lexicon</p> <h2>VERSION</h2>
<p>This document describes version 0.18 of Locale::Maketext::Simple, released Septermber 8, 2006.</p> <h2>SYNOPSIS</h2>
<p>Minimal setup (looks for auto/Foo/*.po and auto/Foo/*.mo):</p><pre><code>    package Foo;
    use Locale::Maketext::Simple;       # exports 'loc'
    loc_lang('fr');                     # set language to French
    sub hello {
        print loc("Hello, [_1]!", "World");
    }</code></pre><p>More sophisticated example:</p><pre><code>    package Foo::Bar;
    use Locale::Maketext::Simple (
        Class       =&gt; 'Foo',       # search in auto/Foo/
        Style       =&gt; 'gettext',   # %1 instead of [_1]
        Export      =&gt; 'maketext',  # maketext() instead of loc()
        Subclass    =&gt; 'L10N',      # Foo::L10N instead of Foo::I18N
        Decode      =&gt; 1,           # decode entries to unicode-strings
        Encoding    =&gt; 'locale',    # but encode lexicons in current locale
                                    # (needs Locale::Maketext::Lexicon 0.36)
    );
    sub japh {
        print maketext("Just another %1 hacker", "Perl");
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module is a simple wrapper around <b>Locale::Maketext::Lexicon</b>, designed to alleviate the need of creating <i>Language Classes</i> for module authors.</p>
<p>The language used is chosen from the loc_lang call. If a lookup is not possible, the i-default language will be used. If the lookup is not in the i-default language, then the key will be returned.</p>
<p>If <b>Locale::Maketext::Lexicon</b> is not present, it implements a minimal localization function by simply interpolating &quot;[_1]&quot; with the first argument, &quot;[_2]&quot; with the second, etc. Interpolated function like &quot;[quant,_1]&quot; are treated as &quot;[_1]&quot;, with the sole exception of &quot;[tense,_1,X]&quot;, which will append &quot;ing&quot; to &quot;_1&quot; when X is &quot;present&quot;, or appending &quot;ed&quot; to &lt;_1&gt; otherwise.</p> <h2>OPTIONS</h2>
<p>All options are passed either via the &quot;use&quot; statement, or via an explicit &quot;import&quot;.</p> <h3>Class</h3>
<p>By default, <b>Locale::Maketext::Simple</b> draws its source from the calling package's <i>auto/</i> directory; you can override this behaviour by explicitly specifying another package as &quot;Class&quot;.</p> <h3>Path</h3>
<p>If your PO and MO files are under a path elsewhere than &quot;auto/&quot;, you may specify it using the &quot;Path&quot; option.</p> <h3>Style</h3>
<p>By default, this module uses the &quot;maketext&quot; style of &quot;[_1]&quot; and &quot;[quant,_1]&quot; for interpolation. Alternatively, you can specify the &quot;gettext&quot; style, which uses %1 and %quant(%1) for interpolation.</p>
<p>This option is case-insensitive.</p> <h3>Export</h3>
<p>By default, this module exports a single function, &quot;loc&quot;, into its caller's namespace. You can set it to another name, or set it to an empty string to disable exporting.</p> <h3>Subclass</h3>
<p>By default, this module creates an &quot;::I18N&quot; subclass under the caller's package (or the package specified by &quot;Class&quot;), and stores lexicon data in its subclasses. You can assign a name other than &quot;I18N&quot; via this option.</p> <h3>Decode</h3>
<p>If set to a true value, source entries will be converted into utf8-strings (available in Perl 5.6.1 or later). This feature needs the <b>Encode</b> or <b>Encode::compat</b> module.</p> <h3>Encoding</h3>
<p>Specifies an encoding to store lexicon entries, instead of utf8-strings. If set to &quot;locale&quot;, the encoding from the current locale setting is used. Implies a true value for &quot;Decode&quot;.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks to Jos I. Boumans for suggesting this module to be written.</p>
<p>Thanks to Chia-Liang Kao for suggesting &quot;Path&quot; and &quot;loc_lang&quot;.</p> <h2>SEE ALSO</h2>
<p>Locale::Maketext, Locale::Maketext::Lexicon</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003, 2004, 2005, 2006 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>This software is released under the MIT license cited below. Additionally, when this software is distributed with <b>Perl Kit, Version 5</b>, you may also redistribute it and/or modify it under the same terms as Perl itself.</p> <h3>The &quot;MIT&quot; License</h3>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
