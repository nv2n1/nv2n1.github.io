---
title: "App::DocKnot::Spin::Pointer(3)"
name: "app-docknot-spin-pointer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-docknot-spin-pointer/"
description: "App::DocKnot::Spin::Pointer – Generate HTML from a pointer to an external file"
---

<p>App::DocKnot::Spin::Pointer – Generate HTML from a pointer to an external file</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::DocKnot::Spin::Pointer;
    use App::DocKnot::Spin::Sitemap;
    use Path::Tiny qw(path);
    my $sitemap_path = path('/input/.sitemap');
    my $sitemap = App::DocKnot::Spin::Sitemap-&gt;new($sitemap_path);
    my $pointer = App::DocKnot::Spin::Pointer-&gt;new({
        output  =&gt; path('/output'),
        sitemap =&gt; $sitemap,
    });
    my $input = path('/input/file.spin');
    my $output = path('/output/file.html');
    $pointer-&gt;spin_pointer($input, $output);</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.24 or later and the modules File::ShareDir, Kwalify, List::SomeUtils, Path::Tiny, Pod::Thread, and YAML::XS, all of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>The tree of input files for App::DocKnot::Spin may contain pointers to external files in various formats. These files are in YAML format and end in &quot;.spin&quot;. This module processes those files and converts them to HTML and, if so configured, adds the links to integrate the page with the rest of the site.</p>
<p>For the details of the pointer file format, see &quot;POINTER FILES&quot; below.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ARGS)</dt> 
<dd>Create a new App::DocKnot::Spin::Pointer object. A single converter object can be used repeatedly to convert pointers in a tree of files. ARGS should be a hash reference with one or more of the following keys, all of which are optional:</dd>
</dl> <dl> 
<dt>output</dt> 
<dd>The path to the root of the output tree when converting a tree of files. This will be used to calculate relative path names for generating inter-page links using the provided &quot;sitemap&quot; argument. If &quot;sitemap&quot; is given, this option should also always be given.</dd> 
<dt>sitemap</dt> 
<dd>An App::DocKnot::Spin::Sitemap object. This will be used to create inter-page links. For inter-page links, the &quot;output&quot; argument must also be provided.</dd> 
<dt>style-url</dt> 
<dd>The base URL for style sheets. A style sheet specified in a pointer file will be considered to be relative to this URL and this URL will be prepended to it. If this option is not given, the name of the style sheet will be used verbatim as its URL, except with &quot;.css&quot; appended.</dd> 
<dt>thread</dt> 
<dd>An App::DocKnot::Spin::Thread object, used for converting POD into HTML. It should be configured with the same App::DocKnot::Spin::Sitemap object as the &quot;sitemap&quot; argument.</dd>
</dl>  <h2>INSTANCE METHODS</h2>
<dl> 
<dt>is_out_of_date(POINTER, OUTPUT)</dt> 
<dd>Returns true if OUTPUT is missing or if it was modified less recently than the modification time of either POINTER or the underlying file that it points to. Both paths must be Path::Tiny objects.</dd> 
<dt>spin_pointer(POINTER, OUTPUT)</dt> 
<dd>Convert a single pointer file to HTML. POINTER is the path to the pointer file, and OUTPUT is the path to where to write the output. Both paths must be Path::Tiny objects.</dd>
</dl> <h2>POINTER FILES</h2>
<p>A pointer file is a YAML file ending in &quot;.spin&quot; that points to the source file for a generated HTML page and provides additional configuration for its conversion. The valid keys for a pointer file are:</p>
<dl> 
<dt>format</dt> 
<dd>The format of the source file. Supported values are &quot;markdown&quot;, &quot;pod&quot;, and &quot;text&quot;. Required.</dd> 
<dt>path</dt> 
<dd>The path to the source file. It may be relative, in which case it's relative to the pointer file. Required.</dd> 
<dt>options</dt> 
<dd>Additional options that control the conversion to HTML. These will be different for each supported format. <p>&quot;markdown&quot; has no supported options.</p> <p>The supported options for a format of &quot;pod&quot; are:</p> </dd>
</dl> <dl> 
<dt>contents</dt> 
<dd>Boolean saying whether to generate a table of contents. The default is false.</dd> 
<dt>navbar</dt> 
<dd>Boolean saying whether to generate a navigation bar at the top of the page. The default is true.</dd>
</dl> <p>The supported options for a format of &quot;text&quot; are:</p>
<dl> 
<dt>modified</dt> 
<dd>Boolean saying whether to add a last modified header. This will always be done if the file contains a CVS-style &quot;$Id$&quot; string, but otherwise will only be done if this option is set to true. The default is false.</dd>
</dl> 
<dl> 
<dt>style</dt> 
<dd>The style sheet to use for the converted output. Optional. If not set, converted &quot;markdown&quot; output will be unstyled, converted &quot;pod&quot; output will use a style sheet named &quot;pod&quot;, and converted &quot;text&quot; output will use a style sheet named &quot;faq&quot;.</dd> 
<dt>title</dt> 
<dd>The title of the converted page. Optional. If not set, the title will be taken from the converted file in a format-specific way. For Markdown, the title will be the contents of the first top-level heading. For POD, the title will be taken from a NAME section formatted according to the conventions for manual pages.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2021, 2024 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p><b>docknot</b>(1), App::DocKnot::Spin, App::DocKnot::Spin::Sitemap</p>
<p>This module is part of the App-DocKnot distribution. The current version of DocKnot is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/docknot/&gt;.</p>
