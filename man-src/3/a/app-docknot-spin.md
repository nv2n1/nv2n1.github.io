---
title: "App::DocKnot::Spin(3)"
name: "app-docknot-spin"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-docknot-spin/"
description: "App::DocKnot::Spin – Static site builder supporting thread macro language"
---

<p>App::DocKnot::Spin – Static site builder supporting thread macro language</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::DocKnot::Spin;
    my $spin = App::DocKnot::Spin-&gt;new({ delete =&gt; 1 });
    $spin-&gt;spin('/path/to/input', '/path/to/output');</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.24 or later and the modules Git::Repository, Image::Size, List::SomeUtils, Path::Iterator::Rule, Path::Tiny, Pod::Thread, Sort::Versions, Template (part of Template Toolkit), and YAML::XS, all of which are available from CPAN. Also expects to find <b>faq2html</b>, <b>cvs2xhtml</b>, and <b>cl2xhtml</b> on the user's PATH to convert certain types of files.</p> <h2>DESCRIPTION</h2>
<p>App::DocKnot::Spin is a static site builder that takes an input tree of files and generates an output HTML site. It is built around the macro language thread, which is designed for writing simple HTML pages using somewhat nicer syntax, catering to my personal taste, and supporting variables and macros to make writing pages less tedious.</p>
<p>Each file in the input tree is examined recursively and either copied verbatim to the same relative path in the output tree (the default action), used as instructions to an external program, or converted to HTML. When converted to HTML, the output file will be named the same as the input file except the extension will be replaced with &quot;.html&quot;. Missing directories are created.</p>
<p>If the timestamp of the output file is the same as or newer than the timestamp of the input file, it will be assumed to be up-to-date and will not be regenerated. This optimization makes updating an existing static site much quicker.</p>
<p>Most files in the input tree will normally be thread files ending in &quot;.th&quot;. These are processed into HTML using App::DocKnot::Spin::Thread. See that module's documentation for the details of the thread macro language.</p>
<p>Files that end in &quot;.spin&quot; are pointers to external files that should be converted to HTML and then written to the output tree. These pointers are interpreted by App::DocKnot::Spin::Pointer. See that module's documentation for their format and effects.</p>
<p>Files that end in various other extensions are taken to be instructions to run an external converter on a file. The first line of such a pointer file should be the path to the source file, the second line any arguments to the converter, and the third line the style sheet to use if not the default. Which converter to run is based on the extension of the file as follows:</p>

<pre>    .changelog  cl2xhtml
    .faq        faq2html
    .log        cvs log &lt;file&gt; | cvs2xhtml
    .rpod       Pod::Thread
</pre>
<p>All other files not beginning with a period are copied as-is, except that files or directories named <i>CVS</i>, <i>Makefile</i>, or <i>RCS</i> are ignored. As an exception, <i>.htaccess</i> files are also copied. This list of exclusions can be added to with the &quot;exclude&quot; constructor argument.</p>
<p>If there is a file named <i>.sitemap</i> at the top of the input tree, it will be parsed with App::DocKnot::Spin::Sitemap and used for inter-page links and the &quot;\sitemap&quot; thread command. See that module's documentation for the format of this file.</p>
<p>If there is a file named <i>.versions</i> at the top of the input tree, it will be parsed with App::DocKnot::Spin::Versions and used to determine when to regenerate certain pages and for the &quot;\release&quot; and &quot;\version&quot; thread commands. See that module's documentation for the format of this file.</p>
<p>If there is a file named <i>.rss</i> in any directory of the input tree, it will be processed with App::DocKnot::Spin::RSS to generate RSS and possibly other files. This is done before processing the files in that directory so that the generated files will then be processed as normal.</p>
<p>If there is a directory named <i>.git</i> at the top of the input tree, App::DocKnot::Spin will assume that the input tree is a Git repository and will try to use &quot;git log&quot; to determine the last modification date of files.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ARGS)</dt> 
<dd>Create a new App::DocKnot::Spin object. ARGS should be a hash reference with one or more of the following keys:</dd>
</dl> <dl> 
<dt>delete</dt> 
<dd>If set to a true value, after populating the output tree with the results of converting or copying all the files in the source tree, delete all files and directories in the output tree that do not have a corresponding file in the source tree.</dd> 
<dt>exclude</dt> 
<dd>A list of strings, interpreted as regular expressions, which match files to exclude from processing. These patterns will be added to a built-in list of exclude patterns.</dd> 
<dt>style-url</dt> 
<dd>The base URL for style sheets. A style sheet specified in a &quot;\heading&quot; command will be considered to be relative to this URL and this URL will be prepended to it. If this option is not given, the name of the style sheet will be used verbatim as its URL, except with &quot;.css&quot; appended.</dd>
</dl>  <h2>INSTANCE METHODS</h2>
<dl> 
<dt>spin(INPUT, OUTPUT)</dt> 
<dd>Build the source tree rooted at INPUT into an HTML static site, storing it in the directory OUTPUT. If OUTPUT does not exist, it will be created.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1999-2011, 2013, 2021-2023 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p><b>cl2xhtml</b>(1), <b>cvs2xhtml</b>(1), <b>docknot</b>(1), <b>faq2html</b>(1), App::DocKnot::Spin::Pointer, App::DocKnot::Spin::RSS, App::DocKnot::Spin::Sitemap, App::DocKnot::Spin::Thread, App::DocKnot::Spin::Versions, Pod::Thread</p>
<p>This module is part of the App-DocKnot distribution. The current version of DocKnot is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/docknot/&gt;.</p>
