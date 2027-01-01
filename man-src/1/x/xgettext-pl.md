---
title: "xgettext.pl(1)"
name: "xgettext-pl"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xgettext-pl/"
description: "xgettext.pl – Extract translatable strings from source"
---

<p>xgettext.pl – Extract translatable strings from source</p> <h2>VERSION</h2>
<p>version 1.00</p> <h2>SYNOPSIS</h2>
<pre><code>xgettext.pl [OPTION] [INPUTFILE]...</code></pre><h2>DESCRIPTION</h2>
<p>This program extracts translatable strings from given input files, or from <b>STDIN</b> if none are given.</p>
<p>Please see Locale::Maketext::Extract for a list of supported input file formats.</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options too. Similarly for optional arguments.</p> <h3>Input file location:</h3>
<dl> 
<dt><i>INPUTFILE</i>...</dt> 
<dd>Files to extract messages from. If not specified, <b>STDIN</b> is assumed.</dd> 
<dt><b>-f</b>, <b>--files-from</b>=<i>FILE</i></dt> 
<dd>Get list of input files from <i>FILE</i>.</dd> 
<dt><b>-D</b>, <b>--directory</b>=<i>DIRECTORY</i></dt> 
<dd>Add <i>DIRECTORY</i> to list for input files search.</dd>
</dl> <h3>Input file format:</h3>
<dl> 
<dt><b>-u</b>, <b>--use-gettext-style</b></dt> 
<dd>Specifies that the source programs uses the <b>Gettext</b> style (e.g. %1) instead of the <b>Maketext</b> style (e.g. &quot;[_1]&quot;) in its localization calls.</dd>
</dl> <h3>Output file location:</h3>
<dl> 
<dt><b>-d</b>, <b>--default-domain</b>=<i>NAME</i></dt> 
<dd>Use <i>NAME</i>.po for output, instead of &quot;messages.po&quot;.</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>PO file name to be written or incrementally updated; &quot;-&quot; means writing to <b>STDOUT</b>.</dd> 
<dt><b>-p</b>, <b>--output-dir</b>=<i>DIR</i></dt> 
<dd>Output files will be placed in directory <i>DIR</i>.</dd>
</dl> <h3>Output details:</h3>
<dl> 
<dt><b>-g</b>, <b>--gnu-gettext</b></dt> 
<dd>Enables GNU gettext interoperability by printing &quot;#, perl-maketext-format&quot; before each entry that has &quot;%&quot; variables.</dd> 
<dt><b>-W</b>, <b>--wrap</b></dt> 
<dd>If wrap is enabled, then, for entries with multiple file locations, each location is listed on a separate line. The default is to put them all on a single line. <p>Other comments are not affected.</p> </dd>
</dl> <h3>Plugins:</h3>
<p>By default, all builtin parser plugins are enabled for all file types, with warnings turned off.</p>
<p>If any plugin is specified on the command line, then warnings are turned on by default - you can turn them off with &quot;-now&quot;</p>
<dl> 
<dt><b>-P</b>|<b>--plugin</b> pluginname</dt> 
<dd> <pre>    Use the specified plugin for the default file types recognised by that
    plugin.
    </pre> </dd> 
<dt><b>-P</b>|<b>--plugin</b> 'pluginname=*'</dt> 
<dd> <pre>    Use the specified plugin for all file types.
    </pre> </dd> 
<dt><b>-P</b>|<b>--plugin</b> pluginname=ext,ext2</dt> 
<dd> <pre>    Use the specified plugin for any files ending in C&lt;.ext&gt; or C&lt;.ext2&gt;
    </pre> </dd> 
<dt><b>-P</b>|<b>--plugin</b> My::Module::Name='*'</dt> 
<dd> <pre>    Use your custom plugin module for all file types
    </pre> </dd>
</dl>
<p>Multiple plugins can be specified on the command line.</p>
<p><i>Available plugins:</i></p>
<dl> 
<dt>&quot;perl&quot; : Locale::Maketext::Extract::Plugin::Perl</dt> 
<dd>For a slightly more accurate but much slower Perl parser, you can use the PPI plugin. This does not have a short name, but must be specified in full, eg:  <pre>    xgettext.pl -P Locale::Maketext::Extract::Plugin::PPI
    </pre> </dd> 
<dt>&quot;tt2&quot; : Locale::Maketext::Extract::Plugin::TT2</dt> 
 
<dt>&quot;yaml&quot; : Locale::Maketext::Extract::Plugin::YAML</dt> 
 
<dt>&quot;formfu&quot; : Locale::Maketext::Extract::Plugin::FormFu</dt> 
 
<dt>&quot;mason&quot; : Locale::Maketext::Extract::Plugin::Mason</dt> 
 
<dt>&quot;text&quot; : Locale::Maketext::Extract::Plugin::TextTemplate</dt> 
 
<dt>&quot;generic&quot; : Locale::Maketext::Extract::Plugin::Generic</dt> 

</dl> <h3>Warnings:</h3>
<p>If a parser plugin encounters a syntax error while parsing, it will abort parsing and hand over to the next parser plugin. If warnings are turned on then the error will be echoed to STDERR.</p>
<p>Off by default, unless any plugin has been specified on the command line.</p>
<dl> 
<dt><b>-w</b>|<b>--warnings</b></dt> 
 
<dt><b>-now</b>|<b>--nowarnings</b></dt> 

</dl> <h3>Verbose:</h3>
<p>If you would like to see which files have been processed, which plugins were used, and which strings were extracted, then enable &quot;verbose&quot;. If no acceptable plugin was found, or no strings were extracted, then the file is not listed:</p>
<dl> 
<dt><b>-v</b>|<b>--verbose</b></dt> 
<dd>Lists processed files.</dd> 
<dt><b>-v -v</b>|<b>--verbose --verbose</b> :</dt> 
<dd>Lists processed files and which plugins managed to extract strings.</dd> 
<dt><b>-v -v</b>|<b>--verbose --verbose</b> :</dt> 
<dd>Lists processed files, which plugins managed to extract strings, and the extracted strings, the line where they were found, and any variables.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Locale::Maketext::Extract</dt> 
 
<dt>Locale::Maketext::Lexicon::Gettext</dt> 
 
<dt>Locale::Maketext</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::Perl</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::PPI</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::TT2</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::YAML</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::FormFu</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::Mason</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::TextTemplate</dt> 
 
<dt>Locale::Maketext::Extract::Plugin::Generic</dt> 

</dl> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2008 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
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
