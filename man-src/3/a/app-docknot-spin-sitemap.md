---
title: "App::DocKnot::Spin::Sitemap(3)"
name: "app-docknot-spin-sitemap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-docknot-spin-sitemap/"
description: "App::DocKnot::Spin::Sitemap – Generate page navigation links for spin"
---

<p>App::DocKnot::Spin::Sitemap – Generate page navigation links for spin</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::DocKnot::Spin::Sitemap;
    my $sitemap = App::DocKnot::Spin::Sitemap-&gt;new('/path/to/.sitemap');
    my @links = $sitemap-&gt;links('some/output/page.html');
    my @navbar = $sitemap-&gt;navbar('some/output/page.html');</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.24 or later and the List::SomeUtils and Path::Tiny modules, both of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>App::DocKnot::Spin supports sitemap information stored in a &quot;.sitemap&quot; file at the top of the source directory. If this is present, it is used to add navigation information to every generated page.</p>
<p>App::DocKnot::Spin::Sitemap encapsulates parsing of that file and generating the HTML for inter-page links. It can also generate HTML for the entirety of the sitemap to support the &quot;\sitemap&quot; thread command.</p>
<p>The format of this file is one line per web page, with indentation showing the tree structure. Each line should be formatted as a partial URL (relative to the top of the site) starting with &quot;/&quot;, a colon, and a page description. The partial URL should be for the generated pages, not the source files (so, for example, should use an &quot;.html&quot; extension). The top of the generated site should have the URL of &quot;/&quot; at the top of the sitemap.</p>
<p>If two pages at the same level aren't related and shouldn't have next and previous links to each other, they should be separated by three dashes on a line by themselves at the same indentation level.</p>
<p>Here's an example of a simple <i>.sitemap</i> file:</p>

<pre>    /personal/: Personal Information
      /personal/contact.html: Contact Information
      ---
      /personal/projects.html: Current Projects
    /links/: Links
      /links/lit.html: Other Literature
      /links/music.html: Music
      /links/sf.html: Science Fiction and Fantasy
</pre>
<p>This defines two sub-pages of the top page, &quot;/personal/&quot; and &quot;/links/&quot;. &quot;/personal/&quot; has two pages under it that are not part of the same set and therefore shouldn't have links to each other. &quot;/links/&quot; has three pages under it which are part of a set and should be linked between each other.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(PATH)</dt> 
<dd>Create a new App::DocKnot::Spin::Sitemap object for the <i>.sitemap</i> file specified by PATH.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>links(PAGE)</dt> 
<dd>Generate the &quot;&lt;link&gt;&quot; tags for the provided PAGE, which should be a URL relative to the top of the generated site and starting with &quot;/&quot;. The return value is a list of lines to add to the HTML &quot;&lt;head&gt;&quot; section, or an empty list if the page was not found in the sitemap.</dd> 
<dt>navbar(PAGE)</dt> 
<dd>Generate the navigation bar for the provided PAGE, which should be a URL relative to the top of the generated site and starting with &quot;/&quot;. The return value is a list of HTML lines suitable for injecting into the output page.</dd> 
<dt><b>sitemap()</b></dt> 
<dd>Return the sitemap as a list of lines of formatted HTML, suitable for inclusion in a generated web page. This is used to implement the &quot;\sitemap&quot; thread command.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1999-2000, 2002-2004, 2008, 2021-2022 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p><b>docknot</b>(1), App::DocKnot::Spin</p>
<p>This module is part of the App-DocKnot distribution. The current version of DocKnot is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/docknot/&gt;.</p>
