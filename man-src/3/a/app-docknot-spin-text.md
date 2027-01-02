---
title: "App::DocKnot::Spin::Text(3)"
name: "app-docknot-spin-text"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-docknot-spin-text/"
description: "App::DocKnot::Spin::Text – Convert some particular text formats into HTML"
---

<p>App::DocKnot::Spin::Text – Convert some particular text formats into HTML</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::DocKnot::Spin::Text;
    my $text = App::DocKnot::Spin::Text-&gt;new({style =&gt; '/styles/faq.css'});
    $text-&gt;spin_text_file('/path/to/input', '/path/to/output.html');</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.24 or later and the modules List::SomeUtils, Path::Tiny, and Sort::Versions, available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>This is another of those odd breed of partially functional beasts, a text to HTML converter.</p>
<p>This is not truly possible in general; people do too many varied things with their text to intuit document structure from it. This is therefore a converter that will translate documents written the way I write. It may or may not work for you. The chances that it will work for you are directly proportional to how much your writing looks like mine.</p>
<p>App::DocKnot::Spin::Text understands digest separators (lines of exactly thirty hyphens, from the minimal digest standard) and will treat a &quot;Subject&quot; header immediately after them as a section header. Beyond that, headings must either be outdented, underlined on the following line, or in all caps to be recognized as section headers. (Outdenting means that the regular text is indented by a few spaces, but headers start in column 0, or at least in a column farther to the left than the regular text.)</p>
<p>Section headers that begin with numbers (with any number of periods) will be given &quot;&lt;a id&gt;&quot; tags containing that number prepended with &quot;S&quot;. As a special case of the parsing, any section with a header containing &quot;contents&quot; will have lines beginning with numbers turned into links to the appropriate &lt;a id&gt; tags in the same document. You can use this to turn the table of contents of your minimal digest format FAQ into a real table of contents with links in the HTML version.</p>
<p>Text with embedded whitespace more than a single space or a couple of spaces at a sentence boundary or after a colon (and any text with literal tabs) will be wrapped in &quot;&lt;pre&gt;&quot; tags. So will any indented text that doesn't look like English paragraphs. URLs surrounded by &quot;&lt;...&gt;&quot; or &quot;&lt;URL:...&gt;&quot; will be turned into links. Other URLs will not be turned into links, nor is any effort made to turn random body text into links because it happens to look like a link.</p>
<p>Bullet lists and numbered lists will be turned into the appropriate HTML structures. Some attempt is also made to recognize description lists, but App::DocKnot::Spin::Text was written by someone who writes a lot of technical documentation and therefore tends to prefer &quot;&lt;pre&gt;&quot; if unsure whether something is a description list or preformatted text. Description lists are therefore only going to work if the description titles aren't indented relative to the surrounding text.</p>
<p>Regular indented paragraphs or paragraphs quoted with a consistent non-alphanumeric quote character are recognized and turned into HTML block quotes.</p>
<p>It's worthwhile paying attention to the headers at the top of your document so that App::DocKnot::Spin::Text can get a few things right. If you use RCS or CVS, put the RCS &quot;Id&quot; keyword as the first line of your document; it will be stripped out of the resulting output and App::DocKnot::Spin::Text will use it to determine the document revision. This should be followed by regular message headers and news.answers subheaders if the document is an actual FAQ, and App::DocKnot::Spin::Text will use the &quot;From&quot; and &quot;Subject&quot; headers to figure out a title and headings to use. As a special case, an HTML-title header in the subheaders will override any other title that App::DocKnot::Spin::Text thinks it should use for the document.</p>
<p>App::DocKnot::Spin::Text expects your document to have an &quot;&lt;h1&gt;&quot; title, and will add one from the Subject header if it doesn't find one. It will also add subheaders (&quot;class=&quot;subheading&quot;&quot;) giving the author (from the &quot;From&quot; header) and the last modified time and revision (from the RCS &quot;Id&quot; string) if there are no subheadings already. If there's a subheading that contains RCS identifiers, it will be replaced by a nicely formatted heading generated from the RCS &quot;Id&quot; information in the HTML output.</p>
<p>Text marked as &quot;*bold*&quot; using the standard asterisk notation will be surrounded by &quot;&lt;strong&gt;&quot; tags, if the asterisks appear to be marking bold text rather than serving as wildcards or some other function.</p>
<p>App::DocKnot::Spin::Text produces output (at least in the absence of any lurking bugs) which complies with the XHTML 1.0 Transitional standard. The input and output character set is assumed to be UTF-8.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ARGS)</dt> 
<dd>Create a new App::DocKnot::Spin::Text object. A single converter object can be reused to convert multiple files provided that they have the same options. ARGS should be a hash reference with one or more of the following keys, all of which are optional:</dd>
</dl> <dl> 
<dt>output</dt> 
<dd>The path to the root of the output tree when converting a tree of files. This will be used to calculate relative path names for generating inter-page links using the provided &quot;sitemap&quot; argument. If &quot;sitemap&quot; is given, this option should also always be given.</dd> 
<dt>modified</dt> 
<dd>Add a last modified subheader to the document. This will always be done if an RCS &quot;Id&quot; string is present in the input. Otherwise, a last modified subheader based on the last modification date of the input file will be added if the input is a file and this option is set to a true value. The default is false.</dd> 
<dt>sitemap</dt> 
<dd>An App::DocKnot::Spin::Sitemap object. This will be used to create inter-page links. For inter-page links, the &quot;output&quot; argument must also be provided.</dd> 
<dt>style</dt> 
<dd>The URL to the style sheet to use. The appropriate HTML will be added to the &quot;&lt;head&gt;&quot; section of the resulting document.</dd> 
<dt>title</dt> 
<dd>The HTML page title to use. This will also be used as the &quot;&lt;h1&gt;&quot; heading if the document doesn't contain one, but will not override a heading found in the document (only the HTML &quot;&lt;title&gt;&quot; attribute).</dd>
</dl>  <h2>INSTANCE METHODS</h2>
<dl> 
<dt>spin_text_file([INPUT[, OUTPUT]])</dt> 
<dd>Convert a single text file to HTML. INPUT is the path of the input file and OUTPUT is the path of the output file. OUTPUT or both INPUT and OUTPUT may be omitted, in which case standard input or standard output, respectively, will be used. <p>If OUTPUT is omitted, App::DocKnot::Spin::Text will not be able to obtain sitemap information even if a sitemap was provided, and therefore will not add inter-page links.</p> </dd>
</dl> <h2>NOTES</h2>
<p>I wrote this program because every other text to HTML converter that I've seen made specific assumptions about the document format and wanted you to write like it wanted you to write rather than like the way you wanted to write. This program instead wants you to write like I write, which from my perspective is an improvement.</p>
<p>I don't claim that this is the be-all and end-all of text to HTML converters, as I don't believe such a beast exists. I do believe it's pretty close to being the be-all and end-all of text to HTML converters for text that I personally have written, since I've written into it a lot of knowledge of the sorts of text formatting conventions that I use. If you happen to use the same ones, you may be delighted with this module. If you don't, you'll probably be very frustrated with it.</p>
<p>In any case, I took to this project the perspective that whenever there was something this program couldn't handle, I wanted to make it smarter rather than change the input. I've mostly been successful at that, so far.</p> <h2>CAVEATS</h2>
<p>This program attempts to intuit structure from an unstructured markup format. It therefore relies on a whole bunch of fussy heuristics, poorly-understood assumptions, and sheer blind luck. To fully document the boundary cases of this program would take more time and patience than I care to invest; see the source code if you're curious. This is not a predictable or easily documentable program. Instead, it attempts to do what I mean without bugging me about it.</p>
<p>There is therefore, at least currently, no way to control or adjust parameters in this program without editing it. I may someday add that, but I'm leery of it, since the code complexity would start increasing exponentially if I tried to let people tweak everything. I've given up on more than one text to HTML converter because it had more options than <b>ls</b> and expected you to try to figure out which ones should be used for a document yourself.</p>
<p>English month names are used for the last modification dates, and the resulting HTML always declares that the document is in English. This could be made configurable if anyone wishes.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1999-2002, 2004-2005, 2008, 2010, 2013, 2021-2024 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p><b>docknot</b>(1), App::DocKnot::Spin, App::DocKnot::Spin::Sitemap</p>
<p>This module is part of the App-DocKnot distribution. The current version of DocKnot is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/docknot/&gt;.</p>
