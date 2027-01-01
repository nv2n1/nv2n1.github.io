---
title: "Locale::Maketext::Extract(3)"
name: "locale-maketext-extract"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-extract/"
description: "Locale::Maketext::Extract – Extract translatable strings from source"
---

<p>Locale::Maketext::Extract – Extract translatable strings from source</p> <h2>VERSION</h2>
<p>version 1.00</p> <h2>SYNOPSIS</h2>
<pre><code>    my $Ext = Locale::Maketext::Extract-&gt;new;
    $Ext-&gt;read_po('messages.po');
    $Ext-&gt;extract_file($_) for &lt;*.pl&gt;;
    # Set $entries_are_in_gettext_format if the .pl files above use
    # loc('%1') instead of loc('[_1]')
    $Ext-&gt;compile($entries_are_in_gettext_format);
    $Ext-&gt;write_po('messages.po');
    -----------------------------------
    ### Specifying parser plugins ###
    my $Ext = Locale::Maketext::Extract-&gt;new(
        # Specify which parser plugins to use
        plugins =&gt; {
            # Use Perl parser, process files with extension .pl .pm .cgi
            perl =&gt; [],
            # Use YAML parser, process all files
            yaml =&gt; ['*'],
            # Use TT2 parser, process files with extension .tt2 .tt .html
            # or which match the regex
            tt2  =&gt; [
                'tt2',
                'tt',
                'html',
                qr/\.tt2?\./
            ],
            # Use My::Module as a parser for all files
            'My::Module' =&gt; ['*'],
        },
        # Warn if a parser can't process a file or problems loading a plugin
        warnings =&gt; 1,
        # List processed files
        verbose =&gt; 1,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module can extract translatable strings from files, and write them back to PO files. It can also parse existing PO files and merge their contents with newly extracted strings.</p>
<p>A command-line utility, xgettext.pl, is installed with this module as well.</p>
<p>The format parsers are loaded as plugins, so it is possible to define your own parsers.</p>
<p>Following formats of input files are supported:</p>
<dl> 
<dt>Perl source files (plugin: perl)</dt> 
<dd>Valid localization function names are: &quot;translate&quot;, &quot;maketext&quot;, &quot;gettext&quot;, &quot;l&quot;, &quot;loc&quot;, &quot;x&quot;, &quot;_&quot; and &quot;__&quot;. <p>For a slightly more accurate, but much slower Perl parser, you can use the PPI plugin. This does not have a short name (like &quot;perl&quot;), but must be specified in full.</p> </dd> 
<dt>HTML::Mason (Mason 1) and Mason (Mason 2) (plugin: mason)</dt> 
<dd>HTML::Mason (aka Mason 1) <br/> Strings inside &lt;&amp;|/l&gt;...&lt;/&amp;&gt; and &lt;&amp;|/loc&gt;...&lt;/&amp;&gt; are extracted. <p>Mason (aka Mason 2) Strings inside &lt;% $.floc { %&gt;...&lt;/%&gt; or &lt;% $.fl { %&gt;...&lt;/%&gt; or &lt;% $self-&gt;floc { %&gt;...&lt;/%&gt; or &lt;% $self-&gt;fl { %&gt;...&lt;/%&gt; are extracted.</p> </dd> 
<dt>Template Toolkit (plugin: tt2)</dt> 
<dd>Valid forms are:  <pre>  [% | l(arg1,argn) %]string[% END %]
  [% 'string' | l(arg1,argn) %]
  [% l('string',arg1,argn) %]
  FILTER and | are interchangeable
  l and loc are interchangeable
  args are optional
    </pre> </dd> 
<dt>Text::Template (plugin: text)</dt> 
<dd>Sentences between &quot;STARTxxx&quot; and &quot;ENDxxx&quot; are extracted individually.</dd> 
<dt>YAML (plugin: yaml)</dt> 
<dd>Valid forms are _&quot;string&quot; or _'string', eg:  <pre>    title: _&quot;My title&quot;
    desc:  _'My &quot;quoted&quot; string'
    </pre> <p>Quotes do not have to be escaped, so you could also do:</p>  <pre>    desc:  _&quot;My &quot;quoted&quot; string&quot;
    </pre> </dd> 
<dt>HTML::FormFu (plugin: formfu)</dt> 
<dd>HTML::FormFu uses a config-file to generate forms, with built in support for localizing errors, labels etc. <p>We extract the text after &quot;_loc: &quot;: <br/> content_loc: this is the string <br/> message_loc: ['Max string length: [_1]', 10]</p> </dd> 
<dt>Generic Template (plugin: generic)</dt> 
<dd>Strings inside {{...}} are extracted.</dd>
</dl> <h2>METHODS</h2> <h3>Constructor</h3>
<pre>    new()
    new(
        plugins   =&gt; {...},
        warnings  =&gt; 1 | 0,
        verbose   =&gt; 0 | 1 | 2 | 3,
    )
</pre>
<p>See &quot;Plugins&quot;, &quot;Warnings&quot; and &quot;Verbose&quot; for details</p> <h3>Plugins</h3>
<pre>    $ext-&gt;plugins({...});
</pre>
<p>Locale::Maketext::Extract uses plugins (see below for the list) to parse different formats.</p>
<p>Each plugin can also specify which file types it can parse.</p>

<pre>    # use only the YAML plugin
    # only parse files with the default extension list defined in the plugin
    # ie .yaml .yml .conf
    $ext-&gt;plugins({
        yaml =&gt; [],
    })
    # use only the Perl plugin
    # parse all file types
    $ext-&gt;plugins({
        perl =&gt; '*'
    })
    $ext-&gt;plugins({
        tt2  =&gt; [
            'tt',              # matches base filename against /\.tt$/
            qr/\.tt2?\./,      # matches base filename against regex
            \&amp;my_filter,       # codref called
        ]
    })
    sub my_filter {
        my ($base_filename,$path_to_file) = @_;
        return 1 | 0;
    }
    # Specify your own parser
    # only parse files with the default extension list defined in the plugin
    $ext-&gt;plugins({
        'My::Extract::Parser'  =&gt; []
    })
</pre>
<p>By default, if no plugins are specified, it first tries to determine which plugins are intended specifically for the file type and uses them. If no such plugins are found, it then uses all of the builtin plugins, overriding the file types specified in each.</p>
<p><i>Available plugins</i></p>
<dl> 
<dt>&quot;perl&quot; : Locale::Maketext::Extract::Plugin::Perl</dt> 
<dd>For a slightly more accurate but much slower Perl parser, you can use the PPI plugin. This does not have a short name, but must be specified in full, ie: Locale::Maketext::Extract::Plugin::PPI</dd> 
<dt>&quot;tt2&quot; : Locale::Maketext::Extract::Plugin::TT2</dt> 
 
<dt>&quot;yaml&quot; : Locale::Maketext::Extract::Plugin::YAML</dt> 
 
<dt>&quot;formfu&quot; : Locale::Maketext::Extract::Plugin::FormFu</dt> 
 
<dt>&quot;mason&quot; : Locale::Maketext::Extract::Plugin::Mason</dt> 
 
<dt>&quot;text&quot; : Locale::Maketext::Extract::Plugin::TextTemplate</dt> 
 
<dt>&quot;generic&quot; : Locale::Maketext::Extract::Plugin::Generic</dt> 

</dl>
<p>Also, see Locale::Maketext::Extract::Plugin::Base for details of how to write your own plugin.</p> <h3>Warnings</h3>
<p>Because the YAML and TT2 plugins use proper parsers, rather than just regexes, if a source file is not valid and it is unable to parse the file, then the parser will throw an error and abort parsing.</p>
<p>The next enabled plugin will be tried.</p>
<p>By default, you will not see these errors. If you would like to see them, then enable warnings via <b>new()</b>. All parse errors will be printed to STDERR.</p>
<p>Also, if developing your own plugin, turn on warnings to see any errors that result from loading your plugin.</p> <h3>Verbose</h3>
<p>If you would like to see which files have been processed, which plugins were used, and which strings were extracted, then enable &quot;verbose&quot;. If no acceptable plugin was found, or no strings were extracted, then the file is not listed:</p>

<pre>      $ext = Locale::Extract-&gt;new( verbose =&gt; 1 | 2 | 3);
   OR
      xgettext.pl ... -v           # files reported
      xgettext.pl ... -v -v        # files and plugins reported
      xgettext.pl ... -v -v -v     # files, plugins and strings reported
</pre> <h3>Accessors</h3>
<pre>    header, set_header
    lexicon, set_lexicon, msgstr, set_msgstr
    entries, set_entries, entry, add_entry, del_entry
    compiled_entries, set_compiled_entries, compiled_entry,
    add_compiled_entry, del_compiled_entry
    clear
</pre> <h3>PO File manipulation</h3>
<p><i>method read_po ($file)</i></p>
<p><i>method write_po ($file, </i><i>$add_format_marker</i><i>?)</i></p> <h3>Extraction</h3>
<pre>    extract
    extract_file
</pre> <h3>Compilation</h3>
<p><i>compile($entries_are_in_gettext_style?)</i></p>
<p>Merges the &quot;entries&quot; into &quot;compiled_entries&quot;.</p>
<p>If $entries_are_in_gettext_style is true, the previously extracted entries are assumed to be in the <b>Gettext</b> style (e.g. %1).</p>
<p>Otherwise they are assumed to be in <b>Maketext</b> style (e.g. &quot;[_1]&quot;) and are converted into <b>Gettext</b> style before merging into &quot;compiled_entries&quot;.</p>
<p>The &quot;entries&quot; are <i>not</i> cleared after each compilation; use &quot;-&quot;<b>set_entries()</b>&gt; to clear them if you need to extract from sources with varying styles.</p>
<p><i>normalize_space</i></p> <h3>Lexicon accessors</h3>
<pre>    msgids, has_msgid,
    msgstr, set_msgstr
    msg_positions, msg_variables, msg_format, msg_out
</pre> <h3>Internal utilities</h3>
<pre>    _default_header
    _maketext_to_gettext
    _escape
    _format
    _plugins_specifically_for_file
</pre> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks to Jesse Vincent for contributing to an early version of this module.</p>
<p>Also to Alain Barbet, who effectively re-wrote the source parser with a flex-like algorithm.</p> <h2>SEE ALSO</h2>
<p>xgettext.pl, Locale::Maketext, Locale::Maketext::Lexicon</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2013 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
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
