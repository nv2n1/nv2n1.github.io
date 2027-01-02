---
title: "Pod::Tree::HTML(3)"
name: "pod-tree-html"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-tree-html/"
description: "Pod::Tree::HTML – Generate HTML from a Pod::Tree"
---

<p>Pod::Tree::HTML – Generate HTML from a Pod::Tree</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::Tree::HTML;
  $source   =   Pod::Tree-&gt;new(%options);
  $source   =  "file.pod";
  $source   =   IO::File-&gt;new;
  $source   = \$pod;
  $source   = \@pod;
  $dest     =   HTML::Stream-&gt;new;
  $dest     =   IO::File-&gt;new;
  $dest     =  "file.html";
  $html     =   Pod::Tree::HTML-&gt;new($source, $dest, %options);
              $html-&gt;set_options(%options);
  @values   = $html-&gt;get_options(@keys);
              $html-&gt;translate;
              $html-&gt;translate($template);
              $html-&gt;emit_toc;
              $html-&gt;emit_body;
  $fragment = $html-&gt;escape_2396 ($section);
  $url      = $html-&gt;assemble_url($base, $page, $fragment);</code></pre><h2>REQUIRES</h2>
<p>&quot;HTML::Stream&quot;, &quot;Text::Template&quot;</p> <h2>DESCRIPTION</h2>
<p>&quot;Pod::Tree::HTML&quot; reads a POD and translates it to HTML. The source and destination are fixed when the object is created. Options are provided for controlling details of the translation.</p>
<p>The &quot;translate&quot; method does the actual translation.</p>
<p>For convenience, &quot;Pod::Tree::HTML&quot; can read PODs from a variety of sources, and write HTML to a variety of destinations. The &quot;new&quot; method resolves the <i></i><i>$source</i><i></i> and <i></i><i>$dest</i><i></i> arguments.</p>
<p>&quot;Pod::Tree::HTML&quot; can also use &quot;Text::Template&quot; to fill in an HTML template file.</p> <h3>Source resolution</h3>
<p>&quot;Pod::Tree::HTML&quot; can obtain a POD from any of 5 sources. &quot;new&quot; resolves <i></i><i>$source</i><i></i> by checking these things, in order:</p>
<dl> 
<dt>1.</dt> 
<dd>If <i></i><i>$source</i><i></i> &quot;isa&quot; &quot;POD::Tree&quot;, then the POD is taken from that tree.</dd> 
<dt>2.</dt> 
<dd>If <i></i><i>$source</i><i></i> is not a reference, then it is taken to be the name of a file containing a POD.</dd> 
<dt>3.</dt> 
<dd>If <i></i><i>$source</i><i></i> &quot;isa&quot; &quot;IO::File&quot;, then it is taken to be an &quot;IO::File&quot; object that is already open on a file containing a POD.</dd> 
<dt>4.</dt> 
<dd>If <i></i><i>$source</i><i></i> is a SCALAR reference, then the text of the POD is taken from that scalar.</dd> 
<dt>5.</dt> 
<dd>if <i></i><i>$source</i><i></i> is an ARRAY reference, then the paragraphs of the POD are taken from that array.</dd>
</dl>
<p>If <i></i><i>$source</i><i></i> isn't any of these things, &quot;new&quot; &quot;die&quot;s.</p> <h3>Destination resolution</h3>
<p>&quot;Pod::Tree::HTML&quot; can write HTML to any of 5 destinations. &quot;new&quot; resolves <i></i><i>$dest</i><i></i> by checking these things, in order:</p>
<dl> 
<dt>1.</dt> 
<dd>If <i></i><i>$dest</i><i></i> &quot;isa&quot; &quot;HTML::Stream&quot;, then &quot;Pod::Tree::HTML&quot; writes HTML to that stream.</dd> 
<dt>2.</dt> 
<dd>If <i></i><i>$dest</i><i></i> &quot;isa&quot; &quot;IO::File&quot;, then &quot;Pod::Tree::HTML&quot; writes HTML to that file.</dd> 
<dt>3.</dt> 
<dd>If <i></i><i>$dest</i><i></i> has a &quot;print&quot; method, then &quot;Pod::Tree::HTML&quot; passes HTML to that method.</dd> 
<dt>4.</dt> 
<dd>If <i></i><i>$dest</i><i></i> is a SCALAR reference, then &quot;Pod::Tree::HTML&quot; writes HTML to that scalar.</dd> 
<dt>5.</dt> 
<dd>If <i></i><i>$dest</i><i></i> is a string, then &quot;Pod::Tree::HTML&quot; writes HTML to the file with that name.</dd>
</dl>
<p>If <i></i><i>$dest</i><i></i> isn't any of these things, &quot;new&quot; &quot;die&quot;s.</p> <h2>METHODS</h2>
<dl> 
<dt><i></i><i>$html</i><i></i> = &quot;new&quot; &quot;Pod::Tree::HTML&quot; <i></i><i>$source</i><i></i>, <i></i><i>$dest</i><i></i>, <i></i><i>%options</i><i></i></dt> 
<dd>Creates a new &quot;Pod::Tree::HTML&quot; object. <p><i></i><i>$html</i><i></i> reads a POD from <i></i><i>$source</i><i></i>, and writes HTML to <i></i><i>$dest</i><i></i>. See &quot;Source resolution&quot; and &quot;Destination resolution&quot; for details.</p> <p>Options controlling the translation may be passed in the <i></i><i>%options</i><i></i> hash. See &quot;OPTIONS&quot; for details.</p> </dd> 
<dt><i></i><i>$html</i><i></i>-&gt;&quot;set_options&quot;(<i></i><i>%options</i><i></i>)</dt> 
<dd>Sets options controlling the translation. See &quot;OPTIONS&quot; for details.</dd> 
<dt><i></i><i>@values</i><i></i> = <i></i><i>$html</i><i></i>-&gt;&quot;get_options&quot;(<i></i><i>@keys</i><i></i>)</dt> 
<dd>Returns the current values of the options specified in <i></i><i>@keys</i><i></i>. See &quot;OPTIONS&quot; for details.</dd> 
<dt><i></i><i>$html</i><i></i>-&gt;&quot;translate&quot;</dt> 
 
<dt><i></i><i>$html</i><i></i>-&gt;&quot;translate&quot;(<i></i><i>$template</i><i></i>)</dt> 
<dd>Translates the POD to HTML. This method should only be called once. <p>In the second form, <i></i><i>$template</i><i></i> is the name of a file containing a template. The template will be filled in by the &quot;Text::Template&quot; module. Here is a minimal template, showing example usage of all the variables that are set by &quot;Pod::Tree::HTML&quot;.</p>  <pre>  &lt;html&gt;
   &lt;head&gt;
    &lt;base href=&quot;{$base}&quot;&gt;
    &lt;link href=&quot;{$css}&quot; rel=&quot;stylesheet&quot; type=&quot;text/css&quot;&gt;
    &lt;title&gt;{$title}&lt;/title&gt;
   &lt;/head&gt;
   &lt;body bgcolor=&quot;{$bgcolor}&quot; text=&quot;{$text}&quot;&gt;
    {$toc}
    {$body}
   &lt;/body&gt;
  &lt;/html&gt;
    </pre> <p>The program fragments in the template are evaulted in the &quot;Pod::Tree::HTML&quot; package. Any variables that you set in this package will be available to your template.</p> <p>When a template is used, the destination must not be an &quot;HTML::Stream&quot; object.</p> <p>&quot;translate&quot; doesn't return anything. The first form always returns. The second form &quot;die&quot;s if there is an error creating or filling in the template.</p> </dd> 
<dt><i></i><i>$html</i><i></i>-&gt;&quot;emit_toc&quot;</dt> 
 
<dt><i></i><i>$html</i><i></i>-&gt;&quot;emit_body&quot;</dt> 
<dd>Emits the table of contents and body of the HTML document. <p>These methods are called automatically by &quot;translate&quot;. They are exposed in the API for applications that wish to embed the HTML inside a larger document.</p> </dd>
</dl> <h3>Utility methods</h3>
<p>These methods are provided for implementors who write their own link mapper objects.</p>
<dl> 
<dt><i></i><i>$fragment</i><i></i> = <i></i><i>$html</i><i></i>-&gt;&quot;escape_2396&quot;(<i></i><i>$section</i><i></i>)</dt> 
<dd>Escapes <i></i><i>$section</i><i></i> according to RFC 2396. For example, the section  <pre>    some section
    </pre> <p>is returned as</p>  <pre>    some%20section
    </pre> </dd> 
<dt><i></i><i>$url</i><i></i> = <i></i><i>$html</i><i></i>-&gt;&quot;assemble_url&quot;(<i></i><i>$base</i><i></i>, <i></i><i>$page</i><i></i>, <i></i><i>$fragment</i><i></i>)</dt> 
<dd>Assembles <i></i><i>$base</i><i></i>, <i></i><i>$page</i><i></i>, and <i></i><i>$fragment</i><i></i> into a URL, of the form  <pre>    $base/$page#$fragment
    </pre> <p>Attempts to construct a valid URL, even if some of <i></i><i>$base</i><i></i>, <i></i><i>$page</i><i></i>, and <i></i><i>$fragment</i><i></i> are empty.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;base&quot; =&gt; <i></i><i>$url</i><i></i></dt> 
<dd>Specifies a base URL for relative HTML links.</dd> 
<dt>&quot;bgcolor&quot; =&gt; <i>#rrggbb</i></dt> 
<dd>Set the background color to <i>#rrggbb</i>. Default is white.</dd> 
<dt>&quot;css&quot; =&gt; <i></i><i>$url</i><i></i></dt> 
<dd>Specifies a Cascading Style Sheet for the generated HTML page.</dd> 
<dt>&quot;depth&quot; =&gt; <i></i><i>$depth</i><i></i></dt> 
<dd>Specifies the depth of the generated HTML page in a directory tree. See &quot;LINK MAPPING&quot; for details.</dd> 
<dt>&quot;empty&quot; =&gt; 1</dt> 
<dd>Causes the &quot;translate&quot; method to emit an HTML file, even if the POD is empty. If this option is not provided, then no HTML file is created for empty PODs.</dd> 
<dt>&quot;hr&quot; =&gt; <i></i><i>$level</i><i></i></dt> 
<dd>Controls the profusion of horizontal lines in the output, as follows:  <pre>    $level   horizontal lines
    0          none
    1          between TOC and body
    2          after each =head1
    3          after each =head1 and =head2
    </pre> <p>Default is level 1.</p> </dd> 
<dt>&quot;link_map&quot; =&gt; <i></i><i>$link_map</i><i></i></dt> 
<dd>Sets the link mapper. See &quot;LINK MAPPING&quot; for details.</dd> 
<dt>&quot;text&quot; =&gt; <i>#rrggbb</i></dt> 
<dd>Set the text color to <i>#rrggbb</i>. Default is black.</dd> 
<dt>&quot;title&quot; =&gt; <i>title</i></dt> 
<dd>Set the page title to <i>title</i>. If no &quot;title&quot; option is given, &quot;Pod::Tree::HTML&quot; will attempt construct a title from the second paragrah of the POD. This supports the following style:  <pre>    =head1 NAME
    ls - list contents of directory
    </pre> </dd> 
<dt>&quot;toc&quot; =&gt; [0|1]</dt> 
<dd>Includes or omits the table of contents. Default is to include the TOC.</dd>
</dl> <h2>LINKS and TARGETS</h2>
<p>&quot;Pod::Tree::HTML&quot; automatically generates HTML destination anchors for all =head<i>n</i> command paragraphs, and for text items in =over lists. The text of the paragraph becomes the &quot;name&quot; attribute of the anchor. Markups are ignored and the text is escaped according to RFC 2396.</p>
<p>For example, the paragraph</p>

<pre>    =head1 C&lt;Foo&gt; Bar
</pre>
<p>is translated to</p>

<pre>    &lt;h1&gt;&lt;a name=&quot;Foo%20Bar&quot;&gt;&lt;code&gt;Foo&lt;/code&gt; Bar&lt;/a&gt;&lt;/h1&gt;
</pre>
<p>To link to a heading, simply give the text of the heading in an &quot;L&lt;&gt;&quot; markup. The text must match exactly; markups may vary. Either of these would link to the heading shown above</p>

<pre>    L&lt;/C&lt;Foo&gt; Bar&gt;
    L&lt;/Foo Bar&gt;
</pre>
<p>To generate destination anchors in other places, use the index (&quot;X&lt;&gt;&quot;) markup</p>

<pre>    We can link to X&lt;this text&gt; this text.
</pre>
<p>and link to it as usual</p>

<pre>    L&lt;/this text&gt; uses the index markup.
</pre>
<p>Earlier versions of this module also emitted the content of the X&lt;&gt; markup as visible text. However, perlpod now specifies that X&lt;&gt; markups render as an empty string, so &quot;Pod::Tree::HTML&quot; has been changed to do that.</p> <h2>LINK MAPPING</h2>
<p>The POD specification provides the &quot;L&lt;&gt;&quot; markup to link from one document to another. HTML provides anchors (&quot;&lt;a href=&quot;&quot;&gt;&lt;/a&gt;&quot;) for the same purpose. Obviously, a POD2HTML translator should convert the first to the second.</p>
<p>In general, this is a hard problem. In particular, the POD format is not powerful enough to support the kind of hyper-linking that people want in a complex documentation system.</p>
<p>Rather than try to be all things to all people, &quot;Pod::Tree::HTML&quot; uses a <i>link mapper</i> object to translate the target of a POD link to a URL. The default link mapper does a simple translation, described below. If you don't like the default translation, you can provide your own link mapper with the &quot;&quot;link_map&quot; =&gt; <i></i><i>$link_map</i><i></i>&quot; option.</p> <h3>Default</h3>
<p>The default link mapper obtains the <i>page</i> and <i>section</i> from the target. It translates &quot;::&quot; sequences in the <i>page</i> to &quot;/&quot;, and returns a URL of the form [&quot;../&quot;...][<i>page</i>&quot;.html&quot;][&quot;#&quot;<i>section</i>]</p>
<p>If the &quot;&quot;depth&quot; =&gt; <i></i><i>$depth</i><i></i>&quot; option is given, a corresponding number of &quot;../&quot; sequences are prepended to <i>page</i>.</p>
<p>This is a relative URL, so it will be interpreted relative to the &quot;&quot;base&quot; =&gt; <i></i><i>$url</i><i></i>&quot; option, if any.</p> <h3>Custom</h3>
<p>To use your own link mapper, create a link mapper object and provide it to &quot;Pod::Tree::HTML&quot; with the &quot;link_map&quot; option</p>

<pre>    sub MyMapper::new { bless {}, shift }
    sub MyMapper::url
    {
        my($mapper, $html, $target) = @_;
        ...
    return $url;
    }
    $mapper = MyMapper-&gt;new;
    $html   = Pod::Tree::HTML-&gt;new(link_map =&gt; $mapper);
</pre>
<p>Your object should implement one method</p>
<dl> 
<dt><i></i><i>$url</i><i></i> = <i></i><i>$mapper</i><i></i>-&gt;&quot;url&quot;(<i></i><i>$html</i><i></i>, <i></i><i>$target</i><i></i>)</dt> 
<dd>When <i></i><i>$html</i><i></i>-&gt;&quot;translate&quot;() encounters an &quot;L&lt;&gt;&quot; markup, it calls <i></i><i>$mapper</i><i></i>-&gt;&quot;url&quot;. <i></i><i>$html</i><i></i> is the &quot;Pod::Tree::HTML&quot; object itself. <i></i><i>$target</i><i></i> is a &quot;Pod::Tree::Node&quot; object representing the the target of the link. See &quot;target nodes&quot; in Pod::Tree::Node for information on interpreting <i></i><i>$target</i><i></i>. <p>The &quot;url&quot; method must return a string, which will be emitted as the value of the &quot;href&quot; attribute of an HTML anchor: &quot;&lt;a href=&quot;&quot;<i></i><i>$url</i><i></i>&quot;&quot;&gt;&quot;...&quot;&lt;/a&gt;&quot;</p> <p>&quot;Pod:Tree:HTML&quot; provides the &quot;escape_2396&quot; and &quot;assemble_url&quot; methods for convenience in implementing link mappers.</p> </dd>
</dl>
<p>If the link mapper does not provide a &quot;url&quot; method, &quot;Pod::Tree::HTML&quot; will call &quot;map&quot;</p>
<dl> 
<dt>(<i></i><i>$base</i><i></i>, <i></i><i>$page</i><i></i>, <i></i><i>$section</i><i></i>) = <i></i><i>$mapper</i><i></i>-&gt;&quot;map&quot;(<i></i><i>$base</i><i></i>, <i></i><i>$page</i><i></i>, <i></i><i>$section</i><i></i>, <i></i><i>$depth</i><i></i>);</dt> 
<dd>Where</dd>
</dl> <dl> 
<dt><i></i><i>$base</i><i></i></dt> 
<dd>is the URL given in the &quot;base&quot; option.</dd> 
<dt><i></i><i>$page</i><i></i></dt> 
<dd>is the man page named in the L&lt;&gt; markup.</dd> 
<dt><i></i><i>$section</i><i></i></dt> 
<dd>is the man page section given in the L&lt;&gt; markup.</dd> 
<dt><i></i><i>$depth</i><i></i></dt> 
<dd>is the value of the &quot;depth&quot; option.</dd>
</dl> <p>The &quot;map&quot; method may perform arbitrary mappings on its arguments. &quot;Pod::Tree::HTML&quot; takes the returned values and constructs a URL of the form [<i></i><i>$base</i><i></i>/][<i></i><i>$page</i><i></i>&quot;.html&quot;][&quot;#&quot;<i></i><i>$fragment</i><i></i>]</p> <p>The &quot;map&quot; method is</p>
<ul> <li>deprecated</li> <li>less flexible than the &quot;url&quot; method</li> <li>supported for backwards compatibility with older versions of &quot;Pod::Tree::HTML&quot;</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Pod::Tree::HTML::new: not enough arguments&quot;</dt> 
<dd>(F) &quot;new&quot; called with fewer than 2 arguments.</dd> 
<dt>&quot;Pod::Tree::HTML::new: Can't load POD from $source&quot;</dt> 
<dd>(F) &quot;new&quot; couldn't resolve the <i></i><i>$source</i><i></i> argument. See &quot;Source resolution&quot; for details.</dd> 
<dt>&quot;Pod::Tree::HTML::new: Can't write HTML to $dest&quot;</dt> 
<dd>(F) &quot;new&quot; couldn't resolve the <i></i><i>$dest</i><i></i> argument. See &quot;Destination resolution&quot; for details.</dd> 
<dt>&quot;Pod::Tree::HTML::new: Can't open $dest: $!&quot;</dt> 
<dd>(F) The destination file couldn't be opened.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), &quot;Pod::Tree&quot;, &quot;Pod::Tree::Node&quot;, &quot;Text::Template&quot;</p> <h2>AUTHOR</h2>
<p>Steven McDougall, swmcd@world.std.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2009 by Steven McDougall. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
