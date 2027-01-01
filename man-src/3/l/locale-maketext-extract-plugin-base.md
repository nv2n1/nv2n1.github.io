---
title: "Locale::Maketext::Extract::Plugin::Base(3)"
name: "locale-maketext-extract-plugin-base"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-extract-plugin-base/"
description: "Locale::Maketext::Extract::Plugin::Base – Base module for format parser plugins"
---

<p>Locale::Maketext::Extract::Plugin::Base – Base module for format parser plugins</p> <h2>VERSION</h2>
<p>version 1.00</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Parser::Plugin;
    use base qw(Locale::Maketext::Extract::Plugin::Base);
    sub file_types {
        return [qw( ext ext2 )]
    }
    sub extract {
        my $self = shift;
        local $_ = shift;
        my $line = 1;
        while (my $found = $self-&gt;routine_to_extract_strings) {
            $self-&gt;add_entry($str,[$filename,$line,$vars])
        }
        return;
    }</code></pre><h2>DESCRIPTION</h2>
<p>All format parser plugins in Locale::Maketext::Extract inherit from Locale::Maketext::Extract::Plugin::Base.</p>
<p>If you want to write your own custom parser plugin, you will need to inherit from this module, and provide &quot;file_types()&quot; and &quot;extract()&quot; methods, as shown above.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>    $plugin = My::Parser-&gt;new(
        @file_types         # Optionally specify a list of recognised file types
    )
    </pre> </dd> 
<dt><b>add_entry()</b></dt> 
<dd> <pre>    $plugin-&gt;add_entry($str,$line,$vars)
    </pre> </dd> 
<dt>&quot;entries()&quot;</dt> 
<dd> <pre>    $entries = $plugin-&gt;entries;
    </pre> </dd> 
<dt>&quot;clear()&quot;</dt> 
<dd> <pre>    $plugin-&gt;clear
    </pre> <p>Clears all stored entries.</p> </dd> 
<dt><b>file_types()</b></dt> 
<dd> <pre>    @default_file_types = $plugin-&gt;file_types
    </pre> <p>Returns a list of recognised file types that your module knows how to parse.</p> <p>Each file type can be one of:</p> </dd>
</dl> <ul> <li>A plain string  <pre>   'pl'  =&gt; base filename is matched against qr/\.pl$/
   '*'   =&gt; all files are accepted
    </pre> </li> <li>A regex  <pre>   qr/\.tt2?\./ =&gt; base filename is matched against this regex
    </pre> </li> <li>A codref  <pre>    sub {}  =&gt; this codref is called as $coderef-&gt;($base_filename,$path_to_file)
               It should return true or false
    </pre> </li>
</ul> 
<dl> 
<dt><b>extract()</b></dt> 
<dd> <pre>    $plugin-&gt;extract($filecontents);
    </pre> <p><b>extract()</b> is the method that will be called to process the contents of the current file.</p> <p>When it finds a string that should be extracted, it should call</p>  <pre>   $self-&gt;add_entry($string,$line,$vars])
    </pre> <p>where $vars refers to any arguments that are being passed to the localise function. For instance:</p>  <pre>   l(&quot;You found [quant,_1,file,files]&quot;,files_found)
     string: &quot;You found [quant,_1,file,files]&quot;
     vars  : (files_found)
    </pre> <p>IMPORTANT: a single plugin instance is used for all files, so if you plan on storing state information in the $plugin object, this should be cleared out at the beginning of &quot;extract()&quot;</p> </dd> 
<dt><b>known_file_type()</b></dt> 
<dd> <pre>    if ($plugin-&gt;known_file_type($filename_with_path)) {
        ....
    }
    </pre> <p>Determines whether the current file should be handled by this parser, based either on the list of file_types specified when this object was created, or the default file_types specified in the module.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>xgettext.pl</dt> 
<dd>for extracting translatable strings from common template systems and perl source files.</dd> 
<dt>Locale::Maketext::Lexicon</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::Perl</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::PPI</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::TT2</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::YAML</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::FormFu</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::Mason</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::TextTemplate</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::Generic</dt> 

</dl> <h2>AUTHORS</h2>
<p>Clinton Gormley [DRTECH] &lt;clinton@traveljury.com&gt;</p> <h2>COPYRIGHT</h2>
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
