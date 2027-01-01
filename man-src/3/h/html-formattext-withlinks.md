---
title: "HTML::FormatText::WithLinks(3)"
name: "html-formattext-withlinks"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formattext-withlinks/"
description: "HTML::FormatText::WithLinks – HTML to text conversion with links as footnotes"
---

<p>HTML::FormatText::WithLinks – HTML to text conversion with links as footnotes</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::FormatText::WithLinks;
    my $f = HTML::FormatText::WithLinks-&gt;new();
    my $html = qq(
    &lt;html&gt;
    &lt;body&gt;
    &lt;p&gt;
        Some html with a &lt;a href="http://example.com/"&gt;link&lt;/a&gt;
    &lt;/p&gt;
    &lt;/body&gt;
    &lt;/html&gt;
    );
    my $text = $f-&gt;parse($html);
    print $text;
    # results in something like
    Some html with a [1]link
    1. http://example.com/
    my $f2 = HTML::FormatText::WithLinks-&gt;new(
        before_link =&gt; '',
        after_link =&gt; ' [%l]',
        footnote =&gt; ''
    );
    $text = $f2-&gt;parse($html);
    print $text;
    # results in something like
    Some html with a link [http://example.com/]
    my $f3 = HTML::FormatText::WithLinks-&gt;new(
        link_num_generator =&gt; sub {
            return "*" x (shift() + 1);
        },
        footnote =&gt; '[%n] %l'
    );
    $text = $f3-&gt;parse($html);
    print $text;
    # results in something like
    Some html with a [*]link
    [*] http://example.com/</code></pre><h2>DESCRIPTION</h2>
<p>HTML::FormatText::WithLinks takes HTML and turns it into plain text but prints all the links in the HTML as footnotes. By default, it attempts to mimic the format of the lynx text based web browser's --dump option.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $f = HTML::FormatText::WithLinks-&gt;new( %options );
</pre>
<p>Returns a new instance. It accepts all the options of HTML::FormatText plus</p>
<dl> 
<dt>base</dt> 
<dd>a base option. This should be set to a URI which will be used to turn any relative URIs on the HTML to absolute ones.</dd> 
<dt>doc_overrides_base</dt> 
<dd>If a base element is found in the document and it has an href attribute then setting doc_overrides_base to true will cause the document's base to be used. This defaults to false.</dd> 
<dt>before_link (default: '[%n]')</dt> 
 
<dt>after_link (default: '')</dt> 
 
<dt>footnote (default: '[%n] %l')</dt> 
<dd>a string to print before a link (i.e. when the &lt;a&gt; is found), after link has ended (i.e. when then &lt;/a&gt; is found) and when printing out footnotes. <p>&quot;%n&quot; will be replaced by the link number, &quot;%l&quot; will be replaced by the link itself.</p> <p>If footnote is set to '', no footnotes will be printed.</p> </dd> 
<dt>link_num_generator (default: sub { return <b>shift()</b> + 1 })</dt> 
<dd>link_num_generator is a sub that returns the value to be printed for a given link number. The internal store starts numbering at 0.</dd> 
<dt>with_emphasis</dt> 
<dd>If set to 1 then italicised text will be surrounded by &quot;/&quot; and bolded text by &quot;_&quot;. You can change these markers by using the &quot;italic_marker&quot; and &quot;bold_marker&quot; options.</dd> 
<dt>unique_links</dt> 
<dd>If set to 1 then will only generate 1 footnote per unique URI as oppose to the default behaviour which is to generate a footnote per URI.</dd> 
<dt>anchor_links</dt> 
<dd>If set to 0 then links pointing to local anchors will be skipped. The default behaviour is to include all links.</dd> 
<dt>skip_linked_urls</dt> 
<dd>If set to 1, then links where the text equals the href value will be skipped. The default behaviour is to include all links.</dd>
</dl> <h3>parse</h3>
<pre>    my $text = $f-&gt;parse($html);
</pre>
<p>Takes some HTML and returns it as text. Returns undef on error.</p>
<p>Will also return undef if you pass it undef. Returns an empty string if passed an empty string.</p> <h3>parse_file</h3>
<pre>    my $text = $f-&gt;parse_file($filename);
</pre>
<p>Takes a filename and returns the contents of the file as plain text. Returns undef on error.</p> <h3>error</h3>
<pre>    $f-&gt;error();
</pre>
<p>Returns the last error that occurred. In practice this is likely to be either a warning that parse_file couldn't find the file or that HTML::TreeBuilder failed.</p> <h2>CAVEATS</h2>
<p>When passing HTML fragments the results may be a little unpredictable. I've tried to work round the most egregious of the issues but any unexpected results are welcome.</p>
<p>Also note that if for some reason there is an a tag in the document that does not have an href attribute then it will be quietly ignored. If this is really a problem for anyone then let me know and I'll see if I can think of a sensible thing to do in this case.</p> <h2>AUTHOR</h2>
<p>Struan Donald. &lt;struan@cpan.org&gt;</p>
<p>&lt;http://www.exo.org.uk/code/&gt;</p>
<p>Ian Malpass &lt;ian@indecorous.com&gt; was responsible for the custom formatting bits and the nudge to release the code.</p>
<p>Simon Dassow &lt;janus@errornet.de&lt;gt&gt; for the anchor_links option plus a few bugfixes and optimisations</p>
<p>Kevin Ryde for the code for pulling the base out the document.</p>
<p>Thomas Sibley &lt;trs@bestpractical.com&gt; patches for skipping links that are their urls and to change the delimiters for bold and italic text..</p> <h2>SOURCE CODE</h2>
<p>The source code for this module is hosted on GitHub &lt;http://github.com/struan/html-formattext-withlinks&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2010 Struan Donald and Ian Malpass. All rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), HTML::Formatter.</p>
