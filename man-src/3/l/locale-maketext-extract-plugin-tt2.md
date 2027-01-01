---
title: "Locale::Maketext::Extract::Plugin::TT2(3)"
name: "locale-maketext-extract-plugin-tt2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-extract-plugin-tt2/"
description: "Locale::Maketext::Extract::Plugin::TT2 – Template Toolkit format parser"
---

<p>Locale::Maketext::Extract::Plugin::TT2 – Template Toolkit format parser</p> <h2>VERSION</h2>
<p>version 1.00</p> <h2>SYNOPSIS</h2>
<pre><code>    $plugin = Locale::Maketext::Extract::Plugin::TT2-&gt;new(
        $lexicon            # A Locale::Maketext::Extract object
        @file_types         # Optionally specify a list of recognised file types
    )
    $plugin-&gt;extract($filename,$filecontents);</code></pre><h2>DESCRIPTION</h2>
<p>Extracts strings to localise from Template Toolkit templates.</p> <h2>SHORT PLUGIN NAME</h2>
<pre>    tt2
</pre> <h2>VALID FORMATS</h2>
<p>Valid formats are:</p>
<dl> 
<dt>[% |l(args) %]string[% END %]</dt> 
 
<dt>[% 'string' | l(args) %]</dt> 
 
<dt>[% l('string',args) %]</dt> 
 
<dt>[% c.l('string') %]</dt> 
<dd>Also all the above combinations with &quot;c.&quot; prepended should work correctly. This is the default syntax when using TT templates with Mojolicious.</dd>
</dl>
<p>l and loc are interchangeable.</p>
<p>| and FILTER are interchangeable.</p> <h2>KNOWN FILE TYPES</h2>
<dl> 
<dt>.tt</dt> 
 
<dt>.tt2</dt> 
 
<dt>.html</dt> 
 
<dt>.tt.*</dt> 
 
<dt>.tt2.*</dt> 

</dl> <h2>REQUIRES</h2>
<p>Template</p> <h2>NOTES</h2>
<ul> <li><b>BEWARE</b> Using the &quot;loc&quot; form can give false positives if you use the Perl parser plugin on TT files. If you want to use the &quot;loc&quot; form, then you should specify the file types that you want to the Perl plugin to parse, or enable the default file types, eg:  <pre>   xgetext.pl -P perl ....        # default file types
   xgettext.pl -P perl=pl,pm  ... # specified file types
    </pre> </li> <li>The string-to-be-localised must be a string, not a variable. We try not to extract calls to your localise function which contain variables eg:  <pre>    l('string',arg)  # extracted
    l(var,arg)       # not extracted
    </pre> <p>This doesn't work for block filters, so don't do that. Eg:</p>  <pre>    [%  FILTER l %]
       string [% var %]      # BAD!
    [% END %]
    </pre> </li> <li>Getting the right line number is difficult in TT. Often it'll be a range of lines, or it may be thrown out by the use of PRE_CHOMP or POST_CHOMP. It will always be within a few lines of the correct location.</li> <li>If you have PRE/POST_CHOMP enabled by default in your templates, then you should extract the strings using the same values. In order to set them, you can use the following wrapper script:  <pre>   #!/usr/bin/perl
   use Locale::Maketext::Extract::Run qw(xgettext);
   use Locale::Maketext::Extract::Plugin::TT2();
   %Locale::Maketext::Extract::Plugin::TT2::PARSER_OPTIONS = (
        PRE_CHOMP  =&gt; 1, # or 2
        POST_CHOMP =&gt; 1, # or 2
        # Also START/END_TAG, ANYCASE, INTERPOLATE, V1DOLLAR, EVAL_PERL
   );
   xgettext(@ARGV);
    </pre> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Andy Wardley for writing the Template::Directive subclass which made this possible.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>xgettext.pl</dt> 
<dd>for extracting translatable strings from common template systems and perl source files.</dd> 
<dt>Locale::Maketext::Lexicon</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::Base</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::FormFu</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::Perl</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::YAML</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::Mason</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::TextTemplate</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::Generic</dt> 
 
<dt>Template::Toolkit</dt> 

</dl> <h2>AUTHORS</h2>
<p>Clinton Gormley &lt;clint@traveljury.com&gt;</p>
<p>Andy Wardley http://wardley.org</p> <h2>COPYRIGHT</h2>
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
