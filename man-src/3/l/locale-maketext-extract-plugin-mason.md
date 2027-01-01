---
title: "Locale::Maketext::Extract::Plugin::Mason(3)"
name: "locale-maketext-extract-plugin-mason"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-extract-plugin-mason/"
description: "Locale::Maketext::Extract::Plugin::Mason – HTML::Mason (aka Mason 1) and Mason (aka Mason 2) format parser"
---

<p>Locale::Maketext::Extract::Plugin::Mason – HTML::Mason (aka Mason 1) and Mason (aka Mason 2) format parser</p> <h2>VERSION</h2>
<p>version 1.00</p> <h2>SYNOPSIS</h2>
<pre><code>    $plugin = Locale::Maketext::Extract::Plugin::Mason-&gt;new(
        $lexicon            # A Locale::Maketext::Extract object
        @file_types         # Optionally specify a list of recognised file types
    )
    $plugin-&gt;extract($filename,$filecontents);</code></pre><h2>DESCRIPTION</h2>
<p>Extracts strings to localise from Mason files.</p> <h2>SHORT PLUGIN NAME</h2>
<pre>    mason
</pre> <h2>VALID FORMATS</h2>
<p>HTML::Mason (aka Mason 1) <br/> Strings inside &lt;&amp;|/l&gt;...&lt;/&amp;&gt; and &lt;&amp;|/loc&gt;...&lt;/&amp;&gt; are extracted.</p>
<p>Mason (aka Mason 2) Strings inside &lt;% $.floc { %&gt;...&lt;/%&gt; or &lt;% $.fl { %&gt;...&lt;/%&gt; or &lt;% $self-&gt;floc { %&gt;...&lt;/%&gt; or &lt;% $self-&gt;fl { %&gt;...&lt;/%&gt; are extracted.</p> <h2>KNOWN FILE TYPES</h2>
<dl> 
<dt>All file types</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>xgettext.pl</dt> 
<dd>for extracting translatable strings from common template systems and perl source files.</dd> 
<dt>Locale::Maketext::Lexicon</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::Base</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::FormFu</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::Perl</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::TT2</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::YAML</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::TextTemplate</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::Generic</dt> 

</dl> <h2>AUTHORS</h2>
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
