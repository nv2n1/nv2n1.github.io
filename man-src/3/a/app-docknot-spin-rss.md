---
title: "App::DocKnot::Spin::RSS(3)"
name: "app-docknot-spin-rss"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-docknot-spin-rss/"
description: "App::DocKnot::Spin::RSS – Generate RSS and thread from a feed description file"
---

<p>App::DocKnot::Spin::RSS – Generate RSS and thread from a feed description file</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::DocKnot::Spin::RSS;
    my $rss = App::DocKnot::Spin::RSS-&gt;new({ base =&gt; 'path/to/tree' });
    $rss-&gt;generate('path/to/tree/.rss');</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.24 or later and the modules Date::Language, Date::Parse (both part of the TimeDate distribution), List::SomeUtils, Path::Tiny, and Perl6::Slurp, both of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>App::DocKnot::Spin::RSS reads as input a feed description file consisting of simple key/value pairs and writes out either thread (for input to App::DocKnot::Spin::Thread) or RSS. The feed description consists of a leading block of metadata and then one block per entry in the feed. Each block can either include the content of the entry or can reference an external thread file, in several formats, for the content. The feed description file defines one or more output files in the Output field of the metadata.</p>
<p>Output files are only regenerated if they are older than the input feed description file.</p>
<p>App::DocKnot::Spin::RSS is designed for use with App::DocKnot::Spin. It relies on App::DocKnot::Spin::Thread to convert thread to HTML, both for inclusion in RSS feeds and for post-processing of generated thread files. App::DocKnot::Spin::RSS is invoked automatically by App::DocKnot::Spin when it encounters an <i>.rss</i> file in a directory it is processing.</p>
<p>See &quot;INPUT LANGUAGE&quot; for the details of the language in which <i>.rss</i> files are written.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ARGS)</dt> 
<dd>Create a new App::DocKnot::Spin::RSS object. ARGS should be a hash reference with one or more of the following keys, all of which are optional:</dd>
</dl> <dl> 
<dt>base</dt> 
<dd>By default, App::DocKnot::Spin::RSS output files are relative to the current working directory. If the &quot;base&quot; argument is given, output files will be relative to the value of &quot;base&quot; instead. Output files specified as absolute paths will not be affected. &quot;base&quot; may be a string or a Path::Tiny object.</dd>
</dl>  <h2>INSTANCE METHODS</h2>
<dl> 
<dt>generate(FILE[, BASE])</dt> 
<dd>Parse the input file FILE and generate the output files that it specifies. BASE, if given, specifies the root directory for output files specified with relative paths, and overrides any &quot;base&quot; argument given to <b>new()</b>. Both FILE and BASE may be strings or Path::Tiny objects.</dd>
</dl> <h2>INPUT LANGUAGE</h2>
<p>The input for App::DocKnot::Spin::RSS is normally a <i>.rss</i> file in a tree being processed by App::DocKnot::Spin. The file consists of one or more blocks of RFC-2822-style fields with values, each separated by a blank line. Each field and value looks like an e-mail header field, including possible continuation lines:</p>

<pre>    Field: value
     continuation of value
</pre>
<p>Any line beginning with whitespace is considered a continuation of the previous line. If a value should contain a blank line, indicate that blank line with a continuation line containing only a period. For example:</p>

<pre>    Field: first paragraph
     .
     second paragraph
</pre> <h3>Metadata</h3>
<p>The first block of the file sets the metadata for this set of output. The following fields are supported:</p>
<dl> 
<dt>Base</dt> 
<dd>The base URL for entries in this file. All links in subsequent blocks of the file, if not absolute URLs, are treated as relative to this URL and are made absolute by prepending this URL. Always specify this key unless all Link fields in the remainder of the file use absolute URLs. <p>This field value is also used as the &quot;&lt;link&gt;&quot; element in the RSS feed, indicating the web site corresponding to this feed.</p> </dd> 
<dt>Description</dt> 
<dd>The description of the feed, used only in the RSS output. This should always be set if there are any RSS output files.</dd> 
<dt>Index-Base</dt> 
<dd>The base URL for output files of type &quot;index&quot;. This is used to canonicalize relative URLs and should be the URL to the directory containing the HTML file that will result from processing the thread output. This should be set if there are any output files of type &quot;index&quot;; if it isn't set, relative links may be rewritten incorrectly.</dd> 
<dt>Index-Prefix</dt> 
<dd>When generating output files of type &quot;index&quot;, use the value as the initial content of the generated thread. This field should almost always be set if any output files of type &quot;index&quot; are defined. It will contain such things as the &quot;\heading&quot; command, any prologue material, initial headings, and so forth.</dd> 
<dt>Index-Suffix</dt> 
<dd>When generating output files of type &quot;index&quot;, append the value to the end of the generated thread. The &quot;\signature&quot; command is always appended and should not be included here. Set this field only if there is other thread that needs to be appended (such as closing brackets for &quot;\div&quot; commands).</dd> 
<dt>Language</dt> 
<dd>The language of the feed, used only in the RSS output. This should always be set if there are any RSS output files. Use &quot;en-us&quot; for US English.</dd> 
<dt>Output</dt> 
<dd>Specifies the output files for this input file in the form of a whitespace-separated list of output specifiers. This field must always be set. <p>An output specifier is of the form <i>tags</i>:<i>type</i>:<i>file</i>, where <i>file</i> is the output file (always a relative path), <i>type</i> is the type of output, and <i>tags</i> indicates which entries to include in this file. <i>tags</i> is a comma-separated list of tags or the special value &quot;*&quot;, indicating all tags.</p> <p>There are three types of output:</p> </dd>
</dl> <dl> 
<dt>index</dt> 
<dd>Output thread containing all recent entries. This output file honors the Recent field similar to RSS output and is used to generate something akin to a journal or blog front page: an HTML version of all recent entries. It only supports external entries (entries with &quot;Journal&quot; or &quot;Review&quot; fields). The &quot;Index-Base&quot; and &quot;Index-Prefix&quot; (and possibly &quot;Index-Suffix&quot;) fields should be set. <p>For output for entries with simple descriptions included in the input file, see the &quot;thread&quot; output type.</p> </dd> 
<dt>rss</dt> 
<dd>Output an RSS file. App::DocKnot::Spin::RSS only understands the RSS 2.0 output format. The &quot;Description&quot;, &quot;Language&quot;, &quot;RSS-Base&quot;, and &quot;Title&quot; fields should be set to provide additional metadata for the output file.</dd> 
<dt>thread</dt> 
<dd>Output thread containing all entries in this input file. This should only be used for input files where all entries have their description text inline in the input file. Every entry will be included. The output will be divided into sections by month, and each entry will be in a description list, with the title prefixed by the date. The &quot;Thread-Prefix&quot; field should be set. <p>For output that can handle entries from external files, see the &quot;index&quot; output type.</p> </dd>
</dl> 
<dl> 
<dt>Recent</dt> 
<dd>Sets the number of recent entries to include in output files of type &quot;rss&quot; or &quot;index&quot; (but not &quot;thread&quot;, which will include the full contents of the file). If this field is not present, the default is 15.</dd> 
<dt>RSS-Base</dt> 
<dd>The base URL for RSS files generated by this file. Each generated RSS file should have a link back to itself, and that link will be formed by taking the output name and prepending this field.</dd> 
<dt>Thread-Prefix</dt> 
<dd>When generating thread output from this file, use the value as the initial content of the generated thread. This field should almost always be set if any output files of type &quot;thread&quot; are defined. It will contain such things as the &quot;\heading&quot; command, any prologue material, initial headings, and so forth.</dd> 
<dt>Title</dt> 
<dd>The title of the feed, used only in the RSS output. This should always be set if there are any RSS output files.</dd>
</dl> <h3>Entries</h3>
<p>After the first block, each subsequent block in the input file defines an entry. Entries take the following fields:</p>
<dl> 
<dt>Date</dt> 
<dd>The date of this entry in ISO date format (YYYY-MM-DD HH:MM). This field is required.</dd> 
<dt>Description</dt> 
<dd>The inline contents of this entry. One and only one of this field, &quot;Journal&quot;, or &quot;Review&quot; should be present. &quot;Description&quot; fields can only be used with output types of &quot;rss&quot; or &quot;thread&quot;.</dd> 
<dt>Journal</dt> 
<dd>Specifies that the content of this entry should be read from an external thread file given by the value of this field. The contents of that file are expected to be in the thread format used by my journal entries: specifically, everything is ignored up to the first &quot;\h1&quot; and after the &quot;\date&quot; macro, and the &quot;\date&quot; line is stripped off (the date information from the &quot;Date&quot; field is used instead). <p>One and only one of this field, &quot;Description&quot;, or &quot;Review&quot; should be present.</p> </dd> 
<dt>Link</dt> 
<dd>The link to the page referenced by this entry. The link is relative to the &quot;Base&quot; field set in the input file metadata. This field is required.</dd> 
<dt>Review</dt> 
<dd>Specifies that the content of this entry should be read from an external thread file given by the value of this field. The contents of that file are expected to be in the thread format used by my book reviews. <p>Many transformations are applied to entries of this sort based on the format used by my book reviews and the URL layout they use, none of which is documented at present. For the time being, see the source code for what transformations are done. This support will require modification for use by anyone else.</p> <p>One and only one of this field, &quot;Description&quot;, or &quot;Review&quot; should be present.</p> </dd> 
<dt>Tags</dt> 
<dd>Whitespace-separated tags for this entry, used to determine whether this entry will be included in a given output file given its output specification. In addition to any tags listed here, any entry with a &quot;Review&quot; field will automatically have the &quot;review&quot; tag. <p>Entries may have no tags, in which case they're only included in output files with a tag specification of &quot;*&quot;.</p> </dd> 
<dt>Title</dt> 
<dd>The title of the entry. This field is required.</dd>
</dl> <h2>NOTES</h2>
<p>RSS 2.0 was chosen as the output format because it supports GUIDs for entries separate from the entry URLs and hence supports multiple entries for the same URL, something that I needed for an RSS feed of recent changes to my entire site.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008, 2010-2012, 2021-2022 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p><b>docknot</b>(1), App::DocKnot::Spin, App::DocKnot::Spin::Thread</p>
<p>This module is part of the App-DocKnot distribution. The current version of DocKnot is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/docknot/&gt;.</p>
